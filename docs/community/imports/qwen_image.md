# Qwen Image by Ace Data Cloud

![Qwen Image artwork](../../../_assets/community/qwen_image.png)

Import `qwen_image.tool.json` as `acedatacloud_qwen_image`. Tool version `0.1.1`. SHA-256 `bf17ad595d260da6aa29df6c66587a3a24914d035ef37b14fe86b0a9ef7943d4`. [ToolForm](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.8/qwen_image.tool.json) · [Native import steps](README.md)

Give the Tool's application key `/qwen-image/tasks` access. To look up an existing Qwen Image task, keep **Allow Billable Calls** off and ask:

> Use Qwen Image `retrieve_task` with `<my Qwen Image task ID>`. Show the status and the image link if ready. Use the same ID for any later lookup.

Text-to-image uses `generate_image` and `/qwen-image/images`. Enable **Allow Billable Calls** only before an intended new submission. [Exact author source](../../../tools/qwen_image.py)
