# Nano Banana by Ace Data Cloud

![Nano Banana artwork](../../../_assets/community/nano_banana.png)

Import `nano_banana.tool.json` as `acedatacloud_nano_banana`. Tool version `0.1.1`. SHA-256 `c4af9475cb3323f813366969ae05ef53ed644e82288b55175fe8f528c3f9e476`. [ToolForm](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.7/nano_banana.tool.json) · [Native import steps](README.md)

Give the Tool's application key `/nano-banana/tasks` access. To look up an existing Nano Banana task, keep **Allow Billable Calls** off and ask:

> Use Nano Banana `retrieve_task` with `<my Nano Banana task ID>`. Show the status and the image link if ready. Use the same ID for any later lookup.

The Tool also offers `generate_image` and `edit_image` with a public HTTPS reference. Both actions use `/nano-banana/images`. Enable **Allow Billable Calls** only before an intended new submission. [Exact author source](../../../tools/nano_banana.py)
