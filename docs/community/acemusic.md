# ACE Music by Ace Data Cloud

Community post draft. The publisher handle, accepted tags or category, and public post URL are pending confirmation.

Generate songs or lyrics, import MP3 references, cover or blend tracks you own, and retrieve results by the original task ID. Ace Data Cloud publishes this integration for its ACE Music API.

## Release and import

Tool ID `acedatacloud_acemusic`, version `0.1.1`. The author bundle is `v0.1.5`, from commit `03f54cd623bde259caa6d7c71420582034652fdb`. [Release manifest](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.5/manifest.json)

| File | SHA-256 |
| --- | --- |
| [Native ToolForm JSON](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.5/acemusic.tool.json) | `20c44624bce8954aa936d142bd89af562800bc61048a0b472c78c7904aae8f7f` |
| [Python source](https://github.com/AceDataCloud/OpenWebUIPlugins/blob/03f54cd623bde259caa6d7c71420582034652fdb/tools/acemusic.py) | `1f92d9fc07f7bdbe594b2ac32ba58d8bf48193413963537b680089002e923eb6` |

1. In an administrator's Open WebUI instance, open **Workspace → Tools → Import JSON** and select `acemusic.tool.json`. Review the embedded Python source before saving. The release includes the full Tool and starts with no access grants.
2. Grant **Read** access to the intended users or group. Users enter their own Ace Data Cloud application key in the Tool's masked **API Key** field. Restricted keys need `/acemusic/tasks` for lookup. Generation, MP3 import, cover and mashup use `/acemusic/audios`, and lyric generation uses `/acemusic/lyrics`.
3. Leave **Allow Billable Calls** off for a lookup. To verify an existing result with an authorized key, ask the selected Tool to call `retrieve_task` once with the task ID you already own. Keep the key in User Valves. [English setup](../../README.md) · [中文教程](../../readme/README_zh_Hans.md)

## Share and record the result

1. Have the authorized Ace Data Cloud publisher manually check the Community library for **ACE Music**, **AceMusic**, and **Ace Data Cloud**. Update the existing Ace-owned entry if it matches.
2. In **Workspace → Tools**, use **Share** on ACE Music to open the prefilled Community post. Choose **Tool** and review the exact title, source, and description before publishing. If offered, use the [Ace Data Cloud mark](../../_assets/acedata-mark.png). Suggested search terms are `acemusic`, `music`, `lyrics`, and `audio`. Choose a Music or Audio category only if the form offers one. [Community guide](https://docs.openwebui.com/features/extensibility/community)
3. After publishing, record the public URL, publisher handle, visible version, and source commit. Verify the visible search result and **Get → Import** in a separate instance. Check **Read** access and the masked key field with a regular user before attempting a lookup.
