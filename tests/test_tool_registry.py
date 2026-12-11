import pytest
from src.task2_tool_registry import (
    MAX_ITERATIONS, FINAL_ANSWER_MARKER, TOOL_REGISTRY,
    execute_tool, tool_descriptions,
)


def test_all_four_tools_are_registered():
    assert set(TOOL_REGISTRY) == {"get_sales", "search_kb", "calculate", "draft_email"}


def test_get_sales_returns_total():
    result = execute_tool("get_sales", {"month": "last_month"})
    assert result["total"] == 4650.0


def test_search_kb_finds_refund():
    assert "Refund" in execute_tool("search_kb", {"query": "refund"})["result"]


def test_calculate_safe_arithmetic():
    assert execute_tool("calculate", {"expression": "(2 + 3) * 4"})["result"] == 20


def test_calculate_rejects_code():
    with pytest.raises(ValueError, match="unsupported expression"):
        execute_tool("calculate", {"expression": "__import__('os').system('whoami')"})


def test_draft_email_does_not_send():
    result = execute_tool("draft_email", {"to": "a@example.com", "subject": "Hi", "body": "Hello"})
    assert result["status"] == "draft_created"
    assert result["sent"] is False


def test_unknown_tool_error():
    with pytest.raises(ValueError, match="unknown tool"):
        execute_tool("delete_everything", {})


def test_missing_argument_error():
    with pytest.raises(ValueError, match="missing required argument"):
        execute_tool("get_sales", {})


def test_schema_and_stopping_constants():
    schemas = tool_descriptions()
    assert len(schemas) == 4
    assert MAX_ITERATIONS == 15
    assert FINAL_ANSWER_MARKER == "Final Answer"


def test_every_tool_has_approval_metadata():
    assert all(isinstance(entry["requires_approval"], bool) for entry in TOOL_REGISTRY.values())
    assert TOOL_REGISTRY["draft_email"]["requires_approval"] is True
