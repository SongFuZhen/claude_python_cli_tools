"""Pytest configuration and fixtures for ason_cli_tools tests."""

import sys
from pathlib import Path

# Add src to Python path
src_path = Path(__file__).parent.parent / "src"
sys.path.insert(0, str(src_path))

import pytest


@pytest.fixture
def sample_numbers() -> list:
    """Return sample numbers for testing."""
    return [1, 2, 3, 4, 5]


@pytest.fixture
def sample_email_valid() -> str:
    """Return a valid email address for testing."""
    return "test@example.com"


@pytest.fixture
def sample_email_invalid() -> str:
    """Return an invalid email address for testing."""
    return "invalid-email"


@pytest.fixture
def sample_dict_data() -> dict:
    """Return sample dictionary data for testing."""
    return {"name": "test", "value": 123, "items": [1, 2, 3]}


@pytest.fixture
def sample_list_data() -> list:
    """Return sample list data for testing."""
    return [1, 2, 3, 4, 5]


@pytest.fixture
def temp_file(tmp_path):
    """Create a temporary file for testing."""
    file_path = tmp_path / "test.txt"
    file_path.write_text("test content")
    return file_path


@pytest.fixture
def mock_env_vars(monkeypatch):
    """Mock environment variables for testing."""
    env_vars = {
        "APP_NAME": "test-app",
        "APP_ENV": "testing",
        "LOG_LEVEL": "DEBUG",
        "FEATURE_ADVANCED_OUTPUT": "true",
    }
    for key, value in env_vars.items():
        monkeypatch.setenv(key, value)
    return env_vars