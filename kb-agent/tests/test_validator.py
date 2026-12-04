import pytest

from agent.errors import DecisionError
from agent.validator import validate_decision


def test_valid_decisions():
    validate_decision({"action": "search_knowledge", "arguments": {"query": "оцінка"}})
    validate_decision({"action": "search_knowledge", "arguments": {"query": "оцінка", "tag": None}})
    validate_decision({"action": "read_note", "arguments": {"path": "Дати візитів"}})


@pytest.mark.parametrize("decision", [
    {"action": "delete_note", "arguments": {"path": "x"}},
    {"action": "write_note", "arguments": {"path": "x"}},
    {"action": "search_knowledge", "arguments": {}},
    {"action": "search_knowledge", "arguments": {"query": "a", "limit": "5"}},
    {"action": "read_note", "arguments": {"path": 7}},
    {"action": "finish"},
])
def test_invalid_decisions(decision):
    with pytest.raises(DecisionError):
        validate_decision(decision)
