"""Core business logic for ason_cli_tools."""

import logging
from typing import Any, Dict, List, Optional, Union

# Configure module logger
logger = logging.getLogger(__name__)


def greet(name: str, greeting: str = "Hello") -> str:
    """
    Generate a greeting message.

    Args:
        name: The name to greet.
        greeting: The greeting word (default: "Hello").

    Returns:
        A formatted greeting string.

    Examples:
        >>> greet("Alice")
        'Hello Alice!'
        >>> greet("Bob", "Hi")
        'Hi Bob!'
    """
    message = f"{greeting} {name}!"
    logger.debug(f"Generated greeting: {message}")
    return message


def calculate(operation: str, numbers: List[float]) -> float:
    """
    Perform basic arithmetic calculations.

    Args:
        operation: The operation to perform. Supported values:
                   "add", "subtract", "multiply", "divide", "sum", "average".
        numbers: List of numbers to operate on.

    Returns:
        The calculation result.

    Raises:
        ValueError: If operation is not supported or numbers list is empty.
        ZeroDivisionError: If division by zero is attempted.

    Examples:
        >>> calculate("add", [1, 2, 3])
        6.0
        >>> calculate("average", [10, 20, 30])
        20.0
    """
    if not numbers:
        raise ValueError("Numbers list cannot be empty")

    operation = operation.lower()
    logger.info(f"Performing {operation} on {len(numbers)} numbers")

    if operation in ("add", "sum"):
        result = sum(numbers)
    elif operation == "subtract":
        result = numbers[0] - sum(numbers[1:])
    elif operation == "multiply":
        result = 1.0
        for num in numbers:
            result *= num
    elif operation == "divide":
        if len(numbers) != 2:
            raise ValueError("Division requires exactly two numbers")
        if numbers[1] == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        result = numbers[0] / numbers[1]
    elif operation == "average":
        result = sum(numbers) / len(numbers)
    else:
        raise ValueError(f"Unsupported operation: {operation}")

    logger.debug(f"Calculation result: {result}")
    return result


def validate_email(email: str) -> Dict[str, Any]:
    """
    Validate an email address format.

    Note: This is a basic validation for demonstration purposes.
    For production use, consider a more comprehensive validation library.

    Args:
        email: The email address to validate.

    Returns:
        A dictionary with validation results:
        - valid: boolean indicating if email is valid
        - reason: string describing validation result
        - suggestions: list of suggested fixes if invalid

    Examples:
        >>> validate_email("user@example.com")
        {'valid': True, 'reason': 'Valid email format', 'suggestions': []}
        >>> validate_email("invalid-email")
        {'valid': False, 'reason': 'Missing @ symbol', 'suggestions': ['Add @ symbol']}
    """
    result: Dict[str, Any] = {
        "valid": False,
        "reason": "",
        "suggestions": []
    }

    if not email:
        result["reason"] = "Email is empty"
        result["suggestions"] = ["Provide an email address"]
        return result

    if "@" not in email:
        result["reason"] = "Missing @ symbol"
        result["suggestions"] = ["Add @ symbol to the email address"]
        return result

    parts = email.split("@")
    if len(parts) != 2:
        result["reason"] = "Multiple @ symbols or malformed email"
        result["suggestions"] = ["Ensure exactly one @ symbol in email"]
        return result

    local_part, domain = parts

    if not local_part:
        result["reason"] = "Missing local part (before @)"
        result["suggestions"] = ["Add username before @ symbol"]
        return result

    if not domain:
        result["reason"] = "Missing domain part (after @)"
        result["suggestions"] = ["Add domain after @ symbol"]
        return result

    if "." not in domain:
        result["reason"] = "Domain missing dot (.)"
        result["suggestions"] = ["Add domain extension (e.g., .com, .org)"]
        return result

    result["valid"] = True
    result["reason"] = "Valid email format"
    return result


def format_output(data: Any, format_type: str = "text") -> str:
    """
    Format data for output.

    Args:
        data: The data to format.
        format_type: Output format. Supported: "text", "json", "yaml".

    Returns:
        Formatted string.

    Raises:
        ValueError: If format_type is not supported.
    """
    import json

    format_type = format_type.lower()

    if format_type == "text":
        if isinstance(data, dict):
            lines = []
            for key, value in data.items():
                lines.append(f"{key}: {value}")
            return "\n".join(lines)
        elif isinstance(data, list):
            return "\n".join(str(item) for item in data)
        else:
            return str(data)

    elif format_type == "json":
        return json.dumps(data, indent=2, default=str)

    elif format_type == "yaml":
        try:
            import yaml
            return yaml.dump(data, default_flow_style=False)
        except ImportError:
            logger.warning("PyYAML not installed, falling back to JSON")
            return json.dumps(data, indent=2, default=str)

    else:
        raise ValueError(f"Unsupported format type: {format_type}")


def get_statistics(numbers: List[float]) -> Dict[str, float]:
    """
    Calculate basic statistics for a list of numbers.

    Args:
        numbers: List of numbers to analyze.

    Returns:
        Dictionary containing statistics:
        - count: number of elements
        - sum: sum of all elements
        - mean: average value
        - min: minimum value
        - max: maximum value
        - range: max - min

    Raises:
        ValueError: If numbers list is empty.
    """
    if not numbers:
        raise ValueError("Numbers list cannot be empty")

    stats = {
        "count": len(numbers),
        "sum": sum(numbers),
        "mean": sum(numbers) / len(numbers),
        "min": min(numbers),
        "max": max(numbers),
    }
    stats["range"] = stats["max"] - stats["min"]

    return stats