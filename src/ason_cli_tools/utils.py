"""Utility functions for ason_cli_tools."""

import json
import logging
import os
import sys
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Union

from .exceptions import FileSystemError, ValidationError


def setup_logging(
    level: str = "INFO",
    log_file: Optional[str] = None,
    format: str = "text",
) -> logging.Logger:
    """
    Set up logging configuration.

    Args:
        level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL).
        log_file: Optional path to log file.
        format: Log format ("text" or "json").

    Returns:
        Configured logger instance.
    """
    logger = logging.getLogger("ason_cli_tools")
    logger.setLevel(getattr(logging, level.upper()))

    # Remove existing handlers
    logger.handlers.clear()

    # Create formatter
    if format == "json":

        class JsonFormatter(logging.Formatter):
            def format(self, record: logging.LogRecord) -> str:
                log_data = {
                    "timestamp": self.formatTime(record),
                    "level": record.levelname,
                    "logger": record.name,
                    "message": record.getMessage(),
                    "module": record.module,
                    "function": record.funcName,
                    "line": record.lineno,
                }
                if record.exc_info:
                    log_data["exception"] = self.formatException(record.exc_info)
                return json.dumps(log_data)

        formatter = JsonFormatter()
    else:
        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )

    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # File handler (if log_file specified)
    if log_file:
        try:
            # Ensure log directory exists
            log_path = Path(log_file)
            log_path.parent.mkdir(parents=True, exist_ok=True)

            file_handler = logging.FileHandler(log_file)
            file_handler.setFormatter(formatter)
            logger.addHandler(file_handler)
        except Exception as e:
            logger.warning(f"Failed to set up file logging: {e}")

    return logger


def read_file(file_path: Union[str, Path]) -> str:
    """
    Read content from a file.

    Args:
        file_path: Path to the file.

    Returns:
        File content as string.

    Raises:
        FileSystemError: If file cannot be read.
    """
    try:
        path = Path(file_path)
        if not path.exists():
            raise FileSystemError(f"File not found: {file_path}")
        return path.read_text(encoding="utf-8")
    except Exception as e:
        raise FileSystemError(f"Failed to read file {file_path}: {e}")


def write_file(file_path: Union[str, Path], content: str) -> None:
    """
    Write content to a file.

    Args:
        file_path: Path to the file.
        content: Content to write.

    Raises:
        FileSystemError: If file cannot be written.
    """
    try:
        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    except Exception as e:
        raise FileSystemError(f"Failed to write file {file_path}: {e}")


def file_exists(file_path: Union[str, Path]) -> bool:
    """
    Check if a file exists.

    Args:
        file_path: Path to the file.

    Returns:
        True if file exists.
    """
    return Path(file_path).exists()


def ensure_directory(directory_path: Union[str, Path]) -> None:
    """
    Ensure a directory exists, create if it doesn't.

    Args:
        directory_path: Path to the directory.

    Raises:
        FileSystemError: If directory cannot be created.
    """
    try:
        path = Path(directory_path)
        path.mkdir(parents=True, exist_ok=True)
    except Exception as e:
        raise FileSystemError(f"Failed to create directory {directory_path}: {e}")


def parse_json(json_string: str) -> Any:
    """
    Parse JSON string.

    Args:
        json_string: JSON string to parse.

    Returns:
        Parsed JSON data.

    Raises:
        ValidationError: If JSON is invalid.
    """
    try:
        return json.loads(json_string)
    except json.JSONDecodeError as e:
        raise ValidationError(f"Invalid JSON: {e}")


def to_json(data: Any, indent: int = 2) -> str:
    """
    Convert data to JSON string.

    Args:
        data: Data to convert.
        indent: JSON indentation level.

    Returns:
        JSON string.

    Raises:
        ValidationError: If data cannot be serialized to JSON.
    """
    try:
        return json.dumps(data, indent=indent, default=str)
    except (TypeError, ValueError) as e:
        raise ValidationError(f"Failed to serialize to JSON: {e}")


def validate_not_empty(value: str, field_name: str = "value") -> None:
    """
    Validate that a string is not empty.

    Args:
        value: String to validate.
        field_name: Name of the field for error message.

    Raises:
        ValidationError: If value is empty.
    """
    if not value or not value.strip():
        raise ValidationError(f"{field_name} cannot be empty")


def validate_positive_number(value: Union[int, float], field_name: str = "number") -> None:
    """
    Validate that a number is positive.

    Args:
        value: Number to validate.
        field_name: Name of the field for error message.

    Raises:
        ValidationError: If value is not positive.
    """
    if value <= 0:
        raise ValidationError(f"{field_name} must be positive, got {value}")


def validate_in_range(
    value: Union[int, float],
    min_val: Union[int, float],
    max_val: Union[int, float],
    field_name: str = "value",
) -> None:
    """
    Validate that a number is within a range.

    Args:
        value: Number to validate.
        min_val: Minimum allowed value.
        max_val: Maximum allowed value.
        field_name: Name of the field for error message.

    Raises:
        ValidationError: If value is out of range.
    """
    if not (min_val <= value <= max_val):
        raise ValidationError(
            f"{field_name} must be between {min_val} and {max_val}, got {value}"
        )


def format_duration(seconds: float) -> str:
    """
    Format duration in seconds to human-readable string.

    Args:
        seconds: Duration in seconds.

    Returns:
        Formatted duration string.
    """
    if seconds < 1:
        return f"{seconds * 1000:.0f}ms"
    elif seconds < 60:
        return f"{seconds:.1f}s"
    elif seconds < 3600:
        minutes = seconds / 60
        return f"{minutes:.1f}m"
    else:
        hours = seconds / 3600
        return f"{hours:.1f}h"


def get_file_size(file_path: Union[str, Path]) -> int:
    """
    Get file size in bytes.

    Args:
        file_path: Path to the file.

    Returns:
        File size in bytes.

    Raises:
        FileSystemError: If file size cannot be determined.
    """
    try:
        return Path(file_path).stat().st_size
    except Exception as e:
        raise FileSystemError(f"Failed to get file size for {file_path}: {e}")


def get_file_extension(file_path: Union[str, Path]) -> str:
    """
    Get file extension (without dot).

    Args:
        file_path: Path to the file.

    Returns:
        File extension (lowercase, without dot).
    """
    return Path(file_path).suffix.lower().lstrip(".")


def sanitize_filename(filename: str) -> str:
    """
    Sanitize a filename by removing invalid characters.

    Args:
        filename: Original filename.

    Returns:
        Sanitized filename.
    """
    # Replace invalid characters with underscore
    invalid_chars = '<>:"/\\|?*'
    for char in invalid_chars:
        filename = filename.replace(char, "_")

    # Remove leading/trailing spaces and dots
    filename = filename.strip(". ")

    return filename


def measure_time(func):
    """
    Decorator to measure function execution time.

    Args:
        func: Function to decorate.

    Returns:
        Wrapped function.
    """
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        duration = end_time - start_time

        logger = logging.getLogger("ason_cli_tools.utils")
        logger.debug(f"Function {func.__name__} took {format_duration(duration)}")

        return result
    return wrapper


def chunk_list(lst: List[Any], chunk_size: int) -> List[List[Any]]:
    """
    Split a list into chunks of specified size.

    Args:
        lst: List to chunk.
        chunk_size: Size of each chunk.

    Returns:
        List of chunks.

    Raises:
        ValidationError: If chunk_size is not positive.
    """
    validate_positive_number(chunk_size, "chunk_size")

    return [lst[i:i + chunk_size] for i in range(0, len(lst), chunk_size)]


def flatten_list(nested_list: List[List[Any]]) -> List[Any]:
    """
    Flatten a nested list.

    Args:
        nested_list: Nested list to flatten.

    Returns:
        Flattened list.
    """
    return [item for sublist in nested_list for item in sublist]


def get_environment_info() -> Dict[str, Any]:
    """
    Get information about the execution environment.

    Returns:
        Dictionary with environment information.
    """
    return {
        "python_version": sys.version,
        "platform": sys.platform,
        "current_directory": os.getcwd(),
        "user": os.getenv("USER") or os.getenv("USERNAME") or "unknown",
        "environment_variables": {k: v for k, v in os.environ.items() if not k.startswith(("SECRET_", "PASSWORD_", "KEY_"))},
    }