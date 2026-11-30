# Seedream by Ace Data Cloud

![Seedream artwork](../../../_assets/community/seedream.png)

Import `seedream.tool.json` as `acedatacloud_seedream`. Tool version `0.1.1`. SHA-256 `fc1d35ede65237512e8cb97c6af0a9a26d37ca8ab09f5bc77655255859b2c27a`. [ToolForm](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.7/seedream.tool.json) · [Native import steps](README.md)

Give the Tool's application key `/seedream/tasks` access. To look up an existing Seedream task, keep **Allow Billable Calls** off and ask:

> Use Seedream `retrieve_task` with `<my Seedream task ID>`. Show the status and the image link if ready. Use the same ID for any later lookup.

The Tool also offers `generate_image` and `edit_image` with a public HTTPS reference. Both return URL-based results through `/seedream/images`. Enable **Allow Billable Calls** only before an intended new submission. [Exact author source](../../../tools/seedream.py)
