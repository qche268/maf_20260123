from __future__ import annotations

import importlib

MODULES = [
    "src._shared.env",
    "src.01_hello_chat_agent.main",
    "src.02_streaming_chat.main",
    "src.03_system_and_developer_messages.main",
    "src.04_structured_output_json.main",
    "src.05_tool_calling_function_tools.main",
    "src.06_custom_tool_router.main",
    "src.07_multi_turn_threaded_conversation.main",
    "src.08_memory_and_state_minimal.main",
    "src.09_middleware_filters_logging.main",
    "src.10_error_handling_retries_timeouts.main",
    "src.11_parallel_agents_fanout_fanin.main",
    "src.12_multi_agent_handoff_roles.main",
    "src.13_planning_decomposition.main",
    "src.14_rag_file_search_hosted.main",
    "src.15_code_interpreter_hosted.main",
    "src.16_image_input_if_supported.main",
    "src.17_evals_smoke_tests.main",
    "src.18_cli_wrapper_typer.cli",
    "src.19_devui_local_gallery.main",
    "src.20_orchestrations_builders.main",
    "src.21_declarative_specs_yaml.main",
    "src.22_ag_ui_bridge_optional.main",
    "src.23_a2a_remote_agent_client_optional.main",
]


def test_module_imports() -> None:
    for module in MODULES:
        importlib.import_module(module)
