import pytest

from mcp_server import add_labels, search_issues


def test_tools():
    assert search_issues(1)["duplicates"]
    assert add_labels(1, ["bug"]) == ["bug"]
    with pytest.raises(ValueError):
        add_labels(1, ["admin"])
