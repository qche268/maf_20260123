# 19_devui_local_gallery

Run Agent Framework DevUI locally in two modes.

## Launch

```bash
# A) discovery mode: discover entities under src/
uv run python -m src.19_devui_local_gallery.main --mode discovery --port 8080

# B) explicit in-memory registration mode
uv run python -m src.19_devui_local_gallery.main --mode explicit --port 8080
```

Open `http://localhost:8080`.

## OpenAI-compatible local endpoint

DevUI exposes an OpenAI-compatible endpoint. Example with official OpenAI Python SDK:

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8080/v1", api_key="devui-local")
resp = client.chat.completions.create(
    model="01_hello_chat_agent",
    messages=[{"role": "user", "content": "Run hello demo"}],
)
print(resp.choices[0].message.content)
```

## Running gallery entities in UI

Use the UI to run `01_hello_chat_agent` and `13_planning_decomposition`.
