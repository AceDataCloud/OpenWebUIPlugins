# Kling by Ace Data Cloud

![Kling artwork](../../../_assets/community/kling.png)

Import `kling.tool.json` as `acedatacloud_kling`. Tool version `0.1.1`. SHA-256 `950a633c9285728ae7f745fb4d90c553007021703543fe87f60b9a75406567ad`. [ToolForm](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.8/kling.tool.json) · [Native import steps](README.md)

Give the Tool's application key `/kling/tasks` access. To look up an existing Kling task, keep **Allow Billable Calls** off and ask:

> Use Kling `retrieve_task` with `<my Kling task ID>`. Show the status and the video link if ready. Use the same ID for any later lookup.

Text-to-video uses `generate_video` and `/kling/videos`. Enable **Allow Billable Calls** only before an intended new submission. [Exact author source](../../../tools/kling.py)
