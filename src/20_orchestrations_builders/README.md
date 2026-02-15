# 20_orchestrations_builders

Demonstrates builder-style orchestrations with OpenAI-backed agents.

## Run

```bash
uv run python -m src.20_orchestrations_builders.main --builder sequential
uv run python -m src.20_orchestrations_builders.main --builder concurrent
uv run python -m src.20_orchestrations_builders.main --builder handoff
uv run python -m src.20_orchestrations_builders.main --builder groupchat
uv run python -m src.20_orchestrations_builders.main --builder magentic
```

If a specific builder is unavailable in your installed prerelease, update package version and rerun.
