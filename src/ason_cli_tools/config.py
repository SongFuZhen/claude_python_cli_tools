"""Configuration management for ason_cli_tools."""

import os
from pathlib import Path
from typing import Any, Dict, Optional

from dotenv import load_dotenv


class Config:
    """Configuration manager for the application."""

    def __init__(self, config_file: Optional[str] = None) -> None:
        """
        Initialize configuration.

        Args:
            config_file: Optional path to configuration file.
        """
        self._config: Dict[str, Any] = {}
        self.config_file = config_file
        self.load()

    def load(self) -> None:
        """Load configuration from environment and config file."""
        # Load .env file if it exists
        env_path = Path(".env")
        if env_path.exists():
            load_dotenv(env_path)

        # Load specific config file if provided
        if self.config_file and Path(self.config_file).exists():
            load_dotenv(self.config_file)

        # Load all environment variables with APP_ prefix
        self._config = {}
        for key, value in os.environ.items():
            if key.startswith("APP_"):
                self._config[key] = self._cast_value(value)

        # Set defaults
        self._set_defaults()

    def _cast_value(self, value: str) -> Any:
        """
        Cast string value to appropriate type.

        Args:
            value: String value to cast.

        Returns:
            Casted value (bool, int, float, or str).
        """
        if value.lower() in ("true", "false"):
            return value.lower() == "true"
        try:
            return int(value)
        except ValueError:
            try:
                return float(value)
            except ValueError:
                return value

    def _set_defaults(self) -> None:
        """Set default configuration values."""
        defaults = {
            "APP_NAME": "ason-cli-tools",
            "APP_VERSION": "0.1.0",
            "APP_ENV": "development",
            "LOG_LEVEL": "INFO",
            "LOG_FILE": "logs/app.log",
            "LOG_FORMAT": "text",
            "FEATURE_ADVANCED_OUTPUT": False,
            "FEATURE_COLOR_OUTPUT": True,
            "FEATURE_DEBUG_MODE": False,
            "MAX_WORKERS": 4,
            "CACHE_TTL": 3600,
            "REQUEST_TIMEOUT": 30,
        }

        for key, default_value in defaults.items():
            if key not in self._config:
                self._config[key] = default_value

    def get(self, key: str, default: Any = None) -> Any:
        """
        Get configuration value.

        Args:
            key: Configuration key.
            default: Default value if key not found.

        Returns:
            Configuration value.
        """
        return self._config.get(key, default)

    def set(self, key: str, value: Any) -> None:
        """
        Set configuration value.

        Args:
            key: Configuration key.
            value: Configuration value.
        """
        self._config[key] = value

    def __getitem__(self, key: str) -> Any:
        """
        Get configuration value using bracket notation.

        Args:
            key: Configuration key.

        Returns:
            Configuration value.

        Raises:
            KeyError: If key not found.
        """
        if key not in self._config:
            raise KeyError(f"Configuration key '{key}' not found")
        return self._config[key]

    def __contains__(self, key: str) -> bool:
        """
        Check if configuration key exists.

        Args:
            key: Configuration key.

        Returns:
            True if key exists.
        """
        return key in self._config

    def items(self) -> Dict[str, Any]:
        """
        Get all configuration items.

        Returns:
            Dictionary of all configuration items.
        """
        return dict(self._config)

    def validate(self) -> bool:
        """
        Validate configuration.

        Returns:
            True if configuration is valid.
        """
        required_keys = ["APP_NAME", "APP_ENV", "LOG_LEVEL"]
        for key in required_keys:
            if key not in self._config:
                return False
        return True

    def reload(self) -> None:
        """Reload configuration from sources."""
        self.load()


# Global configuration instance
_config_instance: Optional[Config] = None


def get_config(config_file: Optional[str] = None) -> Config:
    """
    Get configuration instance.

    Args:
        config_file: Optional path to configuration file.

    Returns:
        Configuration instance.
    """
    global _config_instance

    if _config_instance is None:
        _config_instance = Config(config_file)
    elif config_file is not None:
        # If config_file is provided and different from current, reload
        if config_file != _config_instance.config_file:
            _config_instance = Config(config_file)

    return _config_instance


def get_config_value(key: str, default: Any = None) -> Any:
    """
    Get configuration value directly.

    Args:
        key: Configuration key.
        default: Default value if key not found.

    Returns:
        Configuration value.
    """
    config = get_config()
    return config.get(key, default)