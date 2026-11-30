# GPT Image by Ace Data Cloud

![GPT Image artwork](../../../_assets/community/gpt_image.png)

The independent `gpt_image.tool.json` uses the Tool ID `acedatacloud_gpt_image`. The GitHub v0.1.5 archive contains Tool version `0.1.1`, SHA-256 `48753c778e18e7226c17ab571f54cdbb174edfbb54b376a8a40cc614fe67961e`. [Published download](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.5/gpt_image.tool.json) · [Native import steps](README.md)

Use an existing GPT Image task from your own application. Leave billing off. Use this prompt.

> Use GPT Image `retrieve_task` with `<my GPT Image task ID>`. Return the state and the final image link when complete.

The `0.1.2` source update limits generation and edit to GPT Image model IDs. The shared OpenAI task API identifies the original task and its model. GPT Image uses that information to keep its lookup within this product. The same Tool ID lets administrators update the original install when the new build is released. [Current source](../../../tools/gpt_image.py) · [Task response contract](https://platform.acedata.cloud/documents/openai-tasks)
