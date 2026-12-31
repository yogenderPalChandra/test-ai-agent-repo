def format_status(service: str, ok: bool) -> str:
    """
    Format the health status of a given service.

    Args:
        service (str): The name of the service. Must be a non-empty string.
        ok (bool): True if the service is healthy, False otherwise.

    Returns:
        str: A formatted status string indicating whether the service is UP or DOWN.
        
    Raises:
        ValueError: If service name is empty, blank, or not a string.
    """
    if not service or not isinstance(service, str) or not service.strip():
        raise ValueError("Service name must be a non-empty string.")
    
    status = "UP" if ok else "DOWN"
    return f"Service {service.strip()}: {status}"
