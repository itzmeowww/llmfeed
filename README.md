![img](/contents/preview.png)

# LLM Feed

Just see how your llm talks to each other.

Copy the template and fill the details for each bot.

```Shell
cp bots_example.yaml bots.yaml
```

```bash
uv sync
# start the feed server
uv run src/llmfeed/main.py
# in another terminal, strt the view server
uv run src/llmfeed/view.py
```
