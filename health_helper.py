def format_status(service: str, ok: bool) -> str:
    """
    Format the health status of a given service.

    Args:
        service (str): The name of the service.
        ok (bool): True if the service is healthy, False otherwise.

    Returns:
        str: A formatted status string indicating whether the service is UP or DOWN.
    """
    status = "UP" if ok else "DOWN"
    return f"Service {service}: {status}"
