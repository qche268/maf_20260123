# 21_declarative_specs_yaml

Loads declarative YAML specs and executes a workflow using OpenAI provider.

Included specs:
- `agent.yaml`: declarative agent config
- `workflow.yaml`: declarative workflow using the agent

## Run

```bash
uv run python -m src.21_declarative_specs_yaml.main
```

## Schema assumptions

This example assumes `agent-framework-declarative` supports `kind`, `name`, and workflow `steps` shape shown in included files. If your installed package version differs, adapt YAML fields accordingly.
