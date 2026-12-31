import pytest
from health_helper import format_status


@pytest.mark.parametrize(
    "service_name, is_ok, expected_output",
    [
        ("Database", True, "Service Database: UP"),
        ("Redis", False, "Service Redis: DOWN"),
        ("  API Gateway  ", True, "Service API Gateway: UP"),
        ("Auth-Service", False, "Service Auth-Service: DOWN"),
        ("Service-123_v2.0", True, "Service Service-123_v2.0: UP"),
        ("🚀 Payment-Service", False, "Service 🚀 Payment-Service: DOWN"),
    ],
)
def test_format_status_success(service_name, is_ok, expected_output):
    """Test successful formatting for healthy and unhealthy services."""
    assert format_status(service_name, is_ok) == expected_output


@pytest.mark.parametrize(
    "invalid_service",
    [
        "",
        "   ",
        "\t\n",
        "\r\n   \t",
    ],
)
def test_format_status_value_error(invalid_service):
    """Test that empty or whitespace-only service names raise a ValueError."""
    with pytest.raises(ValueError) as exc_info:
        format_status(invalid_service, True)
    assert "Service name cannot be empty or whitespace-only." in str(exc_info.value)


@pytest.mark.parametrize(
    "invalid_type_service",
    [
        None,
        123,
        3.14,
        ["database"],
        {"name": "database"},
        True,
        b"database",
    ],
)
def test_format_status_type_error(invalid_type_service):
    """Test that non-string service names raise a TypeError."""
    with pytest.raises(TypeError) as exc_info:
        format_status(invalid_type_service, True)
    assert "Service name must be a string." in str(exc_info.value)
