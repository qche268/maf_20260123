# maf-openai-examples

Comprehensive, uv-managed Python 3.12 gallery of **Microsoft Agent Framework** examples that use **only OpenAI provider clients** from `agent_framework.openai`.

## Setup (uv + Python 3.12)

```bash
uv python install 3.12
uv venv
uv sync
cp .env.example .env
```

Run an example:

```bash
uv run python -m src.01_hello_chat_agent.main
# or
uv run maf-examples run 01_hello_chat_agent
```

## Environment configuration

This project reads `.env` (via `python-dotenv`) and supports standard env vars:

- `OPENAI_API_KEY` (required)
- `OPENAI_CHAT_MODEL_ID`
- `OPENAI_RESPONSES_MODEL_ID`
- `OPENAI_ASSISTANTS_MODEL_ID`
- `OPENAI_BASE_URL` (optional, for OpenAI-compatible gateways/proxies)
- `OPENAI_CHAT_BASE_URL` (optional override for chat client)
- `OPENAI_RESPONSES_BASE_URL` (optional override for responses client)
- `OPENAI_ASSISTANTS_BASE_URL` (optional override for assistants client)

Backward-compatible model fallbacks are implemented:

- `OPENAI_MODEL`
- `MODEL_ID`

## Example matrix

| Example | Client type | AF package |
|---|---|---|
| 01_hello_chat_agent | OpenAIChatClient | core |
| 02_streaming_chat | OpenAIChatClient | core |
| 03_system_and_developer_messages | OpenAIChatClient | core |
| 04_structured_output_json | OpenAIChatClient | core |
| 05_tool_calling_function_tools | OpenAIResponsesClient | core |
| 06_custom_tool_router | OpenAIResponsesClient | core |
| 07_multi_turn_threaded_conversation | OpenAIChatClient | core |
| 08_memory_and_state_minimal | OpenAIChatClient | core |
| 09_middleware_filters_logging | OpenAIChatClient | core |
| 10_error_handling_retries_timeouts | OpenAIChatClient | core |
| 11_parallel_agents_fanout_fanin | OpenAIChatClient | core |
| 12_multi_agent_handoff_roles | OpenAIChatClient | core |
| 13_planning_decomposition | OpenAIChatClient | core |
| 14_rag_file_search_hosted | OpenAIResponsesClient (stub-capability) | core |
| 15_code_interpreter_hosted | OpenAIResponsesClient (stub-capability) | core |
| 16_image_input_if_supported | OpenAIResponsesClient (stub-capability) | core |
| 17_evals_smoke_tests | OpenAIChatClient | core |
| 18_cli_wrapper_typer | N/A | CLI wrapper |
| 19_devui_local_gallery | OpenAI-compatible local endpoint via DevUI | devui |
| 20_orchestrations_builders | OpenAIChatClient | orchestrations |
| 21_declarative_specs_yaml | OpenAIChatClient | declarative |
| 22_ag_ui_bridge_optional | N/A (stub) | ag-ui optional |
| 23_a2a_remote_agent_client_optional | N/A (stub) | a2a optional |

## Run all examples

Each folder includes `README.md`, `__init__.py`, and `main.py`.

```bash
uv run python -m src.02_streaming_chat.main
uv run python -m src.20_orchestrations_builders.main --builder groupchat
uv run python -m src.21_declarative_specs_yaml.main
```

## DevUI quickstart

```bash
# Discovery mode
uv run python -m src.19_devui_local_gallery.main --mode discovery --port 8080

# Explicit in-memory registration mode
uv run python -m src.19_devui_local_gallery.main --mode explicit --port 8080
```

Open `http://localhost:8080`.

Call local OpenAI-compatible endpoint using OpenAI SDK:

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8080/v1", api_key="devui-local")
resp = client.chat.completions.create(
    model="01_hello_chat_agent",
    messages=[{"role": "user", "content": "hello"}],
)
print(resp.choices[0].message.content)
```

## Troubleshooting

- If imports fail, ensure prerelease AF packages are available and run `uv sync` again.
- If a capability is not exposed in your installed package version, the example prints a safe "Not supported" message.
- Use `uv run pytest` to validate imports.
- `pip-system-certs` is included to improve TLS trust-chain behavior in enterprise/system-certificate environments.
- Use `uv run ruff check .` and `uv run ruff format .` for lint/format.
