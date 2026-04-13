"""Custom exceptions for ason_cli_tools."""


class CliToolError(Exception):
    """Base exception for all CLI tool errors."""

    def __init__(self, message: str, code: int = 1):
        """
        Initialize exception.

        Args:
            message: Error message.
            code: Exit code (default: 1).
        """
        super().__init__(message)
        self.message = message
        self.code = code

    def __str__(self) -> str:
        """Return string representation of exception."""
        return f"{self.__class__.__name__}: {self.message} (code: {self.code})"


class ConfigError(CliToolError):
    """Configuration related errors."""

    def __init__(self, message: str, code: int = 2):
        """
        Initialize configuration error.

        Args:
            message: Error message.
            code: Exit code (default: 2).
        """
        super().__init__(message, code)


class ValidationError(CliToolError):
    """Input validation errors."""

    def __init__(self, message: str, code: int = 3):
        """
        Initialize validation error.

        Args:
            message: Error message.
            code: Exit code (default: 3).
        """
        super().__init__(message, code)


class BusinessError(CliToolError):
    """Business logic errors."""

    def __init__(self, message: str, code: int = 4):
        """
        Initialize business error.

        Args:
            message: Error message.
            code: Exit code (default: 4).
        """
        super().__init__(message, code)


class ExternalServiceError(CliToolError):
    """External service errors."""

    def __init__(self, message: str, code: int = 5):
        """
        Initialize external service error.

        Args:
            message: Error message.
            code: Exit code (default: 5).
        """
        super().__init__(message, code)


class FileSystemError(CliToolError):
    """File system operation errors."""

    def __init__(self, message: str, code: int = 6):
        """
        Initialize file system error.

        Args:
            message: Error message.
            code: Exit code (default: 6).
        """
        super().__init__(message, code)


class NetworkError(CliToolError):
    """Network operation errors."""

    def __init__(self, message: str, code: int = 7):
        """
        Initialize network error.

        Args:
            message: Error message.
            code: Exit code (default: 7).
        """
        super().__init__(message, code)


class PermissionError(CliToolError):
    """Permission related errors."""

    def __init__(self, message: str, code: int = 8):
        """
        Initialize permission error.

        Args:
            message: Error message.
            code: Exit code (default: 8).
        """
        super().__init__(message, code)


class TimeoutError(CliToolError):
    """Operation timeout errors."""

    def __init__(self, message: str, code: int = 9):
        """
        Initialize timeout error.

        Args:
            message: Error message.
            code: Exit code (default: 9).
        """
        super().__init__(message, code)


class ResourceNotFoundError(CliToolError):
    """Resource not found errors."""

    def __init__(self, message: str, code: int = 10):
        """
        Initialize resource not found error.

        Args:
            message: Error message.
            code: Exit code (default: 10).
        """
        super().__init__(message, code)