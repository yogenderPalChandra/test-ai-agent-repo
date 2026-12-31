import pytest
from health_helper import format_status

def test_format_status_up():
    assert format_status("database", True) == "Service database: UP"

def test_format_status_down():
    assert format_status("api", False) == "Service api: DOWN"

def test_format_status_whitespace_stripping():
    assert format_status("  cache  ", True) == "Service cache: UP"

def test_format_status_empty_string():
    with pytest.raises(ValueError):
        format_status("", True)

def test_format_status_whitespace_only():
    with pytest.raises(ValueError):
        format_status("   ", False)

def test_format_status_non_string():
    for invalid in [None, 123, 45.67, ["service"], {"name": "service"}, True]:
        with pytest.raises(ValueError):
            format_status(invalid, True) # type: ignore
