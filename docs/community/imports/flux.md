# Flux by Ace Data Cloud

![Flux artwork](../../../_assets/community/flux.png)

Import `flux.tool.json` as `acedatacloud_flux`. Tool version `0.1.1`. SHA-256 `4d230e69457839166b337a49633d2c52a9a43d4ea589d604afb0994086fd3c93`. [ToolForm](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.8/flux.tool.json) · [Native import steps](README.md)

Give the Tool's application key `/flux/tasks` access. To look up an existing Flux task, keep **Allow Billable Calls** off and ask:

> Use Flux `retrieve_task` with `<my Flux task ID>`. Show the status and the image link if ready. Use the same ID for any later lookup.

The Tool offers `generate_image` and `edit_image` using `/flux/images`. Edits take a public HTTPS reference. Enable **Allow Billable Calls** only before an intended new submission. [Exact author source](../../../tools/flux.py)
