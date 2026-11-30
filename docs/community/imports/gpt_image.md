# GPT Image by Ace Data Cloud

![GPT Image artwork](../../../_assets/community/gpt_image.png)

The independent `gpt_image.tool.json` uses the Tool ID `acedatacloud_gpt_image`. The GitHub v0.1.6 archive contains Tool version `0.1.2`, SHA-256 `adcb3edd0e1ae70a4193baaa5d997de51c91e181f2bbb52c9654613e47803b72`. [Published download](https://github.com/AceDataCloud/OpenWebUIPlugins/releases/download/v0.1.6/gpt_image.tool.json) · [Native import steps](README.md)

Use an existing GPT Image task from your own application. Leave billing off. Use this prompt.

> Use GPT Image `retrieve_task` with `<my GPT Image task ID>`. Return the state and the final image link when complete.

The `0.1.2` source update limits generation and edit to GPT Image model IDs. The shared OpenAI task API identifies the original task and its model. GPT Image uses that information to keep its lookup within this product. The same Tool ID lets administrators update the original install in place. [Current source](../../../tools/gpt_image.py) · [Task response contract](https://platform.acedata.cloud/documents/openai-tasks)
