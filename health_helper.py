def format_status(service: str, ok: bool) -> str:
    """
    Format the health status of a given service.

    Args:
        service (str): The name of the service.
        ok (bool): True if the service is healthy, False otherwise.

    Returns:
        str: A formatted status string indicating whether the service is UP or DOWN.
        
    Raises:
        TypeError: If service is not a string.
        ValueError: If service name is empty or whitespace-only.
    """
    if not isinstance(service, str):
        raise TypeError("Service name must be a string.")
    
    cleaned_service = service.strip()
    if not cleaned_service:
        raise ValueError("Service name cannot be empty or whitespace-only.")

    status = "UP" if ok else "DOWN"
    return f"Service {cleaned_service}: {status}"
