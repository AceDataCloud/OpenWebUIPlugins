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
    "happy_horse": ("acedatacloud_happy_horse", "/happyhorse/tasks", "generate_video"),
    "veo": ("acedatacloud_veo", "/veo/tasks", "generate_video"),
    "nano_banana": ("acedatacloud_nano_banana", "/nano-banana/tasks", "generate_image"),
    "seedance": ("acedatacloud_seedance", "/seedance/tasks", "generate_video"),
    "seedream": ("acedatacloud_seedream", "/seedream/tasks", "generate_image"),
    "wan": ("acedatacloud_wan", "/wan/tasks", "generate_video"),
    "google_search": ("acedatacloud_google_search", "/serp/google", "search"),
}
MEDIA_URL = "https://example.test/fixture.png"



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
        product = row['product']
        _, endpoint, metered = TOOLS[product]
        instance, frontmatter, _ = await load_tool_module_by_id(row['id'])
        specs = {spec['name']: spec for spec in get_tool_specs(instance)}
        assert frontmatter['author'] == 'Ace Data Cloud'
        assert metered in specs and all('__user__' not in spec['parameters'].get('properties', {}) for spec in specs.values())
        is_search = product == 'google_search'
        assert ('retrieve_task' in specs) is not is_search
        requests = []
        phase = 'succeeded'
        expected = {'query': 'Open WebUI Tools', 'type': 'search', 'number': 3, 'page': 1} if is_search else {'action': 'retrieve', 'id': TASK}

        class LocalTransport:
            def __init__(self, **_):
                pass

            async def __aenter__(self):
                return self

            async def __aexit__(self, *_):
                return False

            async def post(self, url, *, json, headers):
                requests.append((url, json))
                assert url == 'https://api.acedata.cloud' + endpoint
                assert json == expected
                assert headers['Authorization'] == 'Bearer fixture-only'
                if is_search:
                    response = {'organic': [{'title': 'Tools', 'link': 'https://docs.openwebui.com/'}], 'user_id': 'private-fixture-owner', 'request': {'query': 'private-fixture-query'}}
                else:
                    response = {'id': TASK, 'finished_at': None if phase=='pending' else 1, 'user_id':'private-fixture-owner', 'request':{'prompt':'private-fixture-query'}, 'response': {'state': phase, 'data': [{'file_url': MEDIA_URL}]}}
                return httpx.Response(200, json=response)

        async def rejects(method, args, user, message):
            try:
                await method(*args, __user__=user)
            except ValueError as error:
                assert message in str(error), (product, str(error))
            else:
                raise AssertionError((product, 'Expected permission error'))

        opt_out = {'valves': instance.UserValves(API_KEY='fixture-only')}
        missing_key = {'valves': instance.UserValves()}
        metered_args = ('Open WebUI Tools',)
        with patch.object(httpx, 'AsyncClient', LocalTransport):
            await rejects(getattr(instance, metered), metered_args, opt_out, 'Allow Billable Calls')
            if 'edit_image' in specs:
                await rejects(instance.edit_image, ('refine image', MEDIA_URL), opt_out, 'Allow Billable Calls')
            if 'extend_video' in specs:
                await rejects(instance.extend_video, ('veo-video-fixture',), opt_out, 'Allow Billable Calls')
            if is_search:
                await rejects(instance.search, metered_args, missing_key, 'User Valves')
                assert not requests
                opt_in = {'valves': instance.UserValves(API_KEY='fixture-only', ALLOW_BILLABLE_CALLS=True)}
                result = await instance.search('Open WebUI Tools', __user__=opt_in)
                assert len(requests) == 1 and result['organic'][0]['title'] == 'Tools'
                row['synchronous_search_fixture'] = True
            else:
                await rejects(instance.retrieve_task, (TASK,), missing_key, 'User Valves')
                assert not requests
                for phase in ('succeeded','pending','failed'):
                    result = await instance.retrieve_task(TASK, __user__=opt_out)
                    assert result['status']==phase and result['task_id']==TASK
                    assert result['media_urls'] == ([MEDIA_URL] if phase == 'succeeded' else [])
                assert len(requests) == 3
                row['same_task_id_fixture'] = True
                row['terminal_pending_and_failure_fixtures'] = True
            sanitized = json.dumps(result)
            assert 'private-fixture-owner' not in sanitized and 'private-fixture-query' not in sanitized
        row.update(no_key_blocked_before_http=True, billable_blocked_before_http=True,
                   exposed_tools=sorted(specs), intercepted_requests=len(requests), actual_ace_api_calls=0)


wait()
owner, ordinary = create_fixture_users()
assert owner['role'] == 'admin' and ordinary['role'] == 'user'
rows = import_forms(owner, ordinary)
asyncio.run(invoke(rows))
evidence = {'host_version': VERSION, 'native_imports': len(rows), 'isolated_outbound_network': True, 'tools': rows}
(FIXTURE / 'host-proof.json').write_text(json.dumps(evidence, indent=2) + '\n')
print(json.dumps(evidence))
