# Veo by Ace Data Cloud

![Veo artwork](../../../_assets/community/veo.png)

Import `veo.tool.json` as `acedatacloud_veo`. Tool version `0.1.1`. SHA-256 `7cd9a026115bc77050308f8e469cbbf620f7d5ec275145c2b6dbd53479306751`. [ToolForm](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.7/veo.tool.json) · [Native import steps](README.md)

Give the Tool's application key `/veo/tasks` access. To look up an existing Veo task, keep **Allow Billable Calls** off and ask:

> Use Veo `retrieve_task` with `<my Veo task ID>`. Show the status and the video link if ready. Use the same ID for any later lookup.

The Tool also offers `generate_video` for text and `extend_video` for a Veo video ID. Those actions use `/veo/videos` and `/veo/extend`. Enable **Allow Billable Calls** only before an intended new submission. [Exact author source](../../../tools/veo.py)
