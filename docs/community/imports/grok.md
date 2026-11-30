# Grok by Ace Data Cloud

![Grok artwork](../../../_assets/community/grok.png)

Import `grok.tool.json` as `acedatacloud_grok`. Tool version `0.1.1`. SHA-256 `18f6ddc39bacfb9d9a10f04dbb9d7193fd9fdcbc30fa162f84bd6e2a8e6cd080`. [ToolForm](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.8/grok.tool.json) · [Native import steps](README.md)

Give the Tool's application key `/grok/tasks` access. To look up an existing Grok task, keep **Allow Billable Calls** off and ask:

> Use Grok `retrieve_task` with `<my Grok task ID>`. Show the status and the video link if ready. Use the same ID for any later lookup.

Video generation uses `generate_video` and `/grok/videos`. The separate `ask_grok` action returns a chat response directly from `/grok/chat/completions`. Enable **Allow Billable Calls** only before an intended new submission. [Exact author source](../../../tools/grok.py)
