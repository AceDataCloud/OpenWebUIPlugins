# Wan by Ace Data Cloud

![Wan artwork](../../../_assets/community/wan.png)

Import `wan.tool.json` as `acedatacloud_wan`. Tool version `0.1.1`. SHA-256 `c798b8236d12dd2bccad1f962350efd455e2e6a31bae88b61d779aafaa1076de`. [ToolForm](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.7/wan.tool.json) · [Native import steps](README.md)

Give the Tool's application key `/wan/tasks` access. To look up an existing Wan task, keep **Allow Billable Calls** off and ask:

> Use Wan `retrieve_task` with `<my Wan task ID>`. Show the status and the video link if ready. Use the same ID for any later lookup.

Text-to-video uses `generate_video` and `/wan/videos`. Enable **Allow Billable Calls** only before an intended new submission. [Exact author source](../../../tools/wan.py)
