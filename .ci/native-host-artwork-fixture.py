"""Verify current native import and task readback in a disposable Open WebUI host."""

import asyncio
import hashlib
import json
from pathlib import Path
import secrets
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from unittest.mock import patch

URL = "http://127.0.0.1:8080"
FIXTURE = Path("/proof")
VERSION = "0.13.5"
TASK = "owned-task-fixture"
TOOLS = {
    "acemusic": ("acedatacloud_acemusic", "/acemusic/tasks", "generate_music"),
    "suno": ("acedatacloud_suno", "/suno/tasks", "generate_music"),
    "gpt_image": ("acedatacloud_gpt_image", "/openai/tasks", "generate_image"),
}


def request(path, body=None, token=None, timeout=30):
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = "Bearer " + token
    req = Request(URL + path, headers=headers,
                  data=json.dumps(body).encode() if body is not None else None)
    try:
        with urlopen(req, timeout=timeout) as response:
            payload = response.read()
            return response.status, json.loads(payload) if payload else None
    except HTTPError as error:
        return error.code, None


def wait():
    reason = "no reply"
    for _ in range(90):
        try:
            status, data = request("/api/version", timeout=5)
            if status == 200 and isinstance(data, dict):
                assert data["version"] == VERSION, data["version"]
                return
            reason = str(status)
        except (OSError, URLError, ValueError) as error:
            reason = type(error).__name__
        time.sleep(2)
    raise RuntimeError(f"Native host did not become ready ({reason})")


def user_form(name):
    return {"name": name, "email": name.lower()+"@example.test", "password": secrets.token_urlsafe(24)}


def create_fixture_users():
    status, owner = request("/api/v1/auths/signup", user_form("FixtureAdmin"))
    assert status in (200, 201), ("initial administrator signup", status)
    # Open WebUI automatically disables public signup after creating the first administrator.
    ordinary_form = {**user_form("FixtureUser"), "role": "user"}
    status, ordinary = request("/api/v1/auths/add", ordinary_form, owner["token"])
    assert status in (200, 201), ("administrator provisioning an ordinary user", status)
    return owner, ordinary


def import_forms(owner, ordinary):
    rows = []
    for key, (tool_id, _, _) in TOOLS.items():
        data = (FIXTURE / (key+".tool.json")).read_bytes()
        form = json.loads(data)[0]
        assert form["id"] == tool_id and not form["access_grants"]
        old_status, _ = request("/api/v1/tools/create", form, ordinary["token"])
        assert old_status in (401, 403), old_status
        created_status, created = request("/api/v1/tools/create", form, owner["token"])
        assert created_status in (200, 201), (tool_id, created_status)
        assert created["id"] == tool_id
        assert created["meta"]["manifest"]["author"] == "Ace Data Cloud"
        assert not created.get("access_grants")
        info_status, info = request(f"/api/v1/tools/id/{tool_id}", token=owner["token"])
        assert info_status == 200 and info["content"] == form["content"]
        personal_path = f"/api/v1/tools/id/{tool_id}/valves/user/spec"
        denied, _ = request(personal_path, token=ordinary["token"])
        assert denied in (401, 403), denied
        status, schema = request(personal_path, token=owner["token"])
        assert status == 200
        assert schema["properties"]["API_KEY"]["input"]["type"] == "password"
        assert schema["properties"]["API_KEY"]["default"] == ""
        assert schema["properties"]["ALLOW_BILLABLE_CALLS"]["default"] is False
        rows.append({"product":key,"id":tool_id,"import_http":created_status,"unprivileged_import_http":old_status,
                     "ungranted_user_valves_http":denied,"empty_password_valve":True,"billable_default":False,
                     "form_sha256":hashlib.sha256(data).hexdigest(),
                     "stored_source_sha256":hashlib.sha256(form["content"].encode()).hexdigest()})
    return rows


async def invoke(rows):
    import httpx
    from open_webui.utils.plugin import load_tool_module_by_id
    from open_webui.utils.tools import get_tool_specs

    for row in rows:
        instance, frontmatter, _ = await load_tool_module_by_id(row["id"])
        specs = get_tool_specs(instance)
        assert frontmatter["author"] == "Ace Data Cloud"
        read=[spec for spec in specs if spec["name"]=="retrieve_task"]
        assert len(read) == 1
        assert "__user__" not in read[0]["parameters"].get("properties", {})
        _, endpoint, generation_tool = TOOLS[row["product"]]
        requests = []
        model = {"acemusic": "acemusic-v1.1", "suno": "chirp-v6", "gpt_image": "gpt-image-2.6-flare:official"}[row["product"]]
        returned_id = TASK
        class LocalTransport:
            def __init__(self, **_): pass
            async def __aenter__(self): return self
            async def __aexit__(self, *_): return False
            async def post(self, url, *, json, headers):
                requests.append((url, json))
                assert url == "https://api.acedata.cloud" + endpoint
                assert json == {"action":"retrieve","id":TASK}
                assert headers["Authorization"] == "Bearer fixture-only"
                return httpx.Response(200, json={
                    "id":returned_id,"task_id":TASK,"type":"images" if row["product"] == "gpt_image" else "audios","finished_at":1,"user_id":"private-fixture-owner",
                    "request":{"model":model,"prompt":"private-fixture-prompt"},
                    "response":{"success":True,"state":"succeeded","data":[{"state":"succeeded","file_url":"https://example.test/fixture"}]},
                })
        with patch.object(httpx, "AsyncClient", LocalTransport):
            try:
                await instance.retrieve_task(TASK, __user__={"valves":instance.UserValves()})
                raise AssertionError("The missing credential did not fail")
            except ValueError as error:
                assert "User Valves" in str(error)
            assert not requests
            user={"valves":instance.UserValves(API_KEY="fixture-only",ALLOW_BILLABLE_CALLS=False)}
            try:
                await getattr(instance, generation_tool)("A synthetic prompt", __user__=user)
                raise AssertionError("The disabled billable call did not fail")
            except ValueError as error:
                assert "Allow Billable Calls" in str(error)
            assert not requests
            result=await instance.retrieve_task(TASK, __user__=user)
            assert len(requests)==1 and result["task_id"]==TASK and result["status"]=="succeeded"
            text=json.dumps(result)
            assert "private-fixture-owner" not in text and "private-fixture-prompt" not in text
            if row["product"] == "gpt_image":
                billable = {"valves": instance.UserValves(API_KEY="fixture-only", ALLOW_BILLABLE_CALLS=True)}
                try:
                    await instance.generate_image("Fixture prompt", model="dall-e-3", __user__=billable)
                    raise AssertionError("Cross-product generation did not fail")
                except ValueError as error:
                    assert "GPT Image model" in str(error)
                assert len(requests) == 1
                model = "nano-banana-2"
                try:
                    await instance.retrieve_task(TASK, __user__=user)
                    raise AssertionError("Cross-product readback did not fail")
                except ValueError as error:
                    assert "GPT Image task not found" in str(error)
                model = "gpt-image-1"
                returned_id = "other-task"
                try:
                    await instance.retrieve_task(TASK, __user__=user)
                    raise AssertionError("Mismatched ID readback did not fail")
                except ValueError as error:
                    assert "GPT Image task not found" in str(error)
                assert len(requests) == 3
                row.update(non_gpt_generation_blocked_before_http=True,
                           non_gpt_result_rejected=True, mismatched_id_rejected=True)
        row.update(no_key_blocked_before_http=True,billable_blocked_before_http=True,
                   same_task_id_fixture=True,native_tool_properties=sorted(read[0]["parameters"]["properties"]),
                   simulated_read_calls=len(requests),actual_ace_api_calls=0)


wait()
owner, ordinary = create_fixture_users()
assert owner["role"]=="admin" and ordinary["role"]=="user",(owner["role"],ordinary["role"])
rows=import_forms(owner,ordinary)
asyncio.run(invoke(rows))
evidence={"host_version":VERSION,"native_imports":len(rows),"isolated_outbound_network":True,"tools":rows}
(FIXTURE/"host-proof.json").write_text(json.dumps(evidence,indent=2)+"\n")
print(json.dumps(evidence))
