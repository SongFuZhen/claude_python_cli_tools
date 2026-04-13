"""Tests for CLI module."""

import json
import sys
from pathlib import Path
from unittest.mock import patch

import pytest
from click.testing import CliRunner

from ason_cli_tools.cli import cli


class TestCLIBasic:
    """Basic tests for CLI."""

    @pytest.fixture
    def runner(self):
        """Create CLI runner fixture."""
        return CliRunner()

    def test_cli_no_args(self, runner):
        """Test CLI with no arguments shows help."""
        result = runner.invoke(cli)
        assert result.exit_code == 0
        assert "ason-cli-tools" in result.output
        assert "A Python command-line tool project template" in result.output

    def test_cli_help(self, runner):
        """Test --help option."""
        result = runner.invoke(cli, ["--help"])
        assert result.exit_code == 0
        assert "Usage:" in result.output
        assert "Options:" in result.output
        assert "Commands:" in result.output

    def test_cli_version(self, runner):
        """Test --version option."""
        result = runner.invoke(cli, ["--version"])
        assert result.exit_code == 0
        assert "ason-cli-tools v0.1.0" in result.output

    def test_cli_verbose(self, runner):
        """Test --verbose option."""
        result = runner.invoke(cli, ["--verbose", "version"])
        assert result.exit_code == 0


class TestVersionCommand:
    """Tests for version command."""

    @pytest.fixture
    def runner(self):
        return CliRunner()

    def test_version_command(self, runner):
        """Test version command."""
        result = runner.invoke(cli, ["version"])
        assert result.exit_code == 0
        assert "ason-cli-tools" in result.output
        assert "0.1.0" in result.output

    def test_version_json_output(self, runner):
        """Test version command with JSON output."""
        result = runner.invoke(cli, ["--output-format", "json", "version"])
        assert result.exit_code == 0

        # Parse JSON output
        data = json.loads(result.output)
        assert data["name"] == "ason-cli-tools"
        assert data["version"] == "0.1.0"
        assert "python_version" in data
        assert "platform" in data


class TestHelloCommand:
    """Tests for hello command."""

    @pytest.fixture
    def runner(self):
        return CliRunner()

    def test_hello_basic(self, runner):
        """Test hello command with name only."""
        result = runner.invoke(cli, ["hello", "Alice"])
        assert result.exit_code == 0
        assert "Hello Alice!" in result.output

    def test_hello_with_greeting(self, runner):
        """Test hello command with custom greeting."""
        result = runner.invoke(cli, ["hello", "Bob", "--greeting", "Hi"])
        assert result.exit_code == 0
        assert "Hi Bob!" in result.output

    def test_hello_short_option(self, runner):
        """Test hello command with short greeting option."""
        result = runner.invoke(cli, ["hello", "Charlie", "-g", "Welcome"])
        assert result.exit_code == 0
        assert "Welcome Charlie!" in result.output

    def test_hello_json_output(self, runner):
        """Test hello command with JSON output."""
        result = runner.invoke(
            cli,
            ["--output-format", "json", "hello", "David", "--greeting", "Greetings"]
        )
        assert result.exit_code == 0

        # When output format is JSON, hello command returns JSON
        data = json.loads(result.output)
        assert data["greeting"] == "Greetings David!"


class TestCalcCommand:
    """Tests for calc command."""

    @pytest.fixture
    def runner(self):
        return CliRunner()

    def test_calc_add(self, runner):
        """Test calc command with addition."""
        result = runner.invoke(cli, ["calc", "add", "1", "2", "3"])
        assert result.exit_code == 0
        assert "6" in result.output  # 1+2+3=6

    def test_calc_subtract(self, runner):
        """Test calc command with subtraction."""
        result = runner.invoke(cli, ["calc", "subtract", "10", "3", "2"])
        assert result.exit_code == 0
        assert "5" in result.output  # 10-3-2=5

    def test_calc_multiply(self, runner):
        """Test calc command with multiplication."""
        result = runner.invoke(cli, ["calc", "multiply", "2", "3", "4"])
        assert result.exit_code == 0
        assert "24" in result.output  # 2*3*4=24

    def test_calc_divide(self, runner):
        """Test calc command with division."""
        result = runner.invoke(cli, ["calc", "divide", "10", "2"])
        assert result.exit_code == 0
        assert "5" in result.output  # 10/2=5

    def test_calc_average(self, runner):
        """Test calc command with average."""
        result = runner.invoke(cli, ["calc", "average", "10", "20", "30"])
        assert result.exit_code == 0
        assert "20" in result.output  # (10+20+30)/3=20

    def test_calc_invalid_operation(self, runner):
        """Test calc command with invalid operation."""
        result = runner.invoke(cli, ["calc", "invalid", "1", "2"])
        assert result.exit_code == 2  # Validation error code
        assert "Error:" in result.output

    def test_calc_division_by_zero(self, runner):
        """Test calc command with division by zero."""
        result = runner.invoke(cli, ["calc", "divide", "10", "0"])
        assert result.exit_code == 3  # Division error code
        assert "Error:" in result.output

    def test_calc_json_output(self, runner):
        """Test calc command with JSON output."""
        result = runner.invoke(
            cli,
            ["--output-format", "json", "calc", "add", "1", "2", "3"]
        )
        assert result.exit_code == 0

        data = json.loads(result.output)
        assert data["operation"] == "add"
        assert data["numbers"] == [1.0, 2.0, 3.0]
        assert data["result"] == 6.0


class TestValidateCommand:
    """Tests for validate command."""

    @pytest.fixture
    def runner(self):
        return CliRunner()

    def test_validate_valid_email(self, runner):
        """Test validate command with valid email."""
        result = runner.invoke(cli, ["validate", "test@example.com"])
        assert result.exit_code == 0
        assert "Valid email format" in result.output

    def test_validate_invalid_email(self, runner):
        """Test validate command with invalid email."""
        result = runner.invoke(cli, ["validate", "invalid-email"])
        assert result.exit_code == 1  # Invalid email exits with code 1
        assert "Error:" in result.output or "Missing @" in result.output

    def test_validate_json_output(self, runner):
        """Test validate command with JSON output."""
        result = runner.invoke(
            cli,
            ["--output-format", "json", "validate", "test@example.com"]
        )
        assert result.exit_code == 0

        data = json.loads(result.output)
        assert data["valid"] is True
        assert "reason" in data
        assert "suggestions" in data


class TestStatsCommand:
    """Tests for stats command."""

    @pytest.fixture
    def runner(self):
        return CliRunner()

    def test_stats_basic(self, runner):
        """Test stats command with basic numbers."""
        result = runner.invoke(cli, ["stats", "1", "2", "3", "4", "5"])
        assert result.exit_code == 0
        assert "count" in result.output
        assert "mean" in result.output
        assert "min" in result.output
        assert "max" in result.output

    def test_stats_single_number(self, runner):
        """Test stats command with single number."""
        result = runner.invoke(cli, ["stats", "42"])
        assert result.exit_code == 0
        assert "42" in result.output

    def test_stats_empty(self, runner):
        """Test stats command with no numbers."""
        result = runner.invoke(cli, ["stats"])
        assert result.exit_code == 2  # Validation error code
        assert "Error:" in result.output

    def test_stats_json_output(self, runner):
        """Test stats command with JSON output."""
        result = runner.invoke(
            cli,
            ["--output-format", "json", "stats", "10", "20", "30"]
        )
        assert result.exit_code == 0

        data = json.loads(result.output)
        assert "count" in data
        assert "sum" in data
        assert "mean" in data
        assert "min" in data
        assert "max" in data
        assert "range" in data


class TestFormatCommand:
    """Tests for format command."""

    @pytest.fixture
    def runner(self):
        return CliRunner()

    def test_format_text(self, runner):
        """Test format command with text output."""
        result = runner.invoke(
            cli,
            ["format", '{"name": "test", "value": 123}', "--format", "text"]
        )
        assert result.exit_code == 0
        assert "name: test" in result.output
        assert "value: 123" in result.output

    def test_format_json(self, runner):
        """Test format command with JSON output."""
        result = runner.invoke(
            cli,
            ["format", '{"name": "test", "value": 123}', "--format", "json"]
        )
        assert result.exit_code == 0

        # Output should be pretty JSON
        data = json.loads(result.output)
        assert data["name"] == "test"
        assert data["value"] == 123

    def test_format_yaml(self, runner):
        """Test format command with YAML output."""
        result = runner.invoke(
            cli,
            ["format", '{"name": "test", "value": 123}', "--format", "yaml"]
        )
        assert result.exit_code == 0
        # YAML output varies based on PyYAML availability, but should contain data
        assert "test" in result.output
        assert "123" in result.output

    def test_format_plain_text(self, runner):
        """Test format command with plain text (non-JSON) input."""
        result = runner.invoke(
            cli,
            ["format", "plain text input", "--format", "text"]
        )
        assert result.exit_code == 0
        assert "plain text input" in result.output


class TestConfigCommand:
    """Tests for config command."""

    @pytest.fixture
    def runner(self):
        return CliRunner()

    def test_config_basic(self, runner):
        """Test config command."""
        result = runner.invoke(cli, ["config"])
        assert result.exit_code == 0
        # Should show configuration
        assert "APP_NAME" in result.output or "ason-cli-tools" in result.output

    def test_config_with_config_file(self, runner, tmp_path):
        """Test config command with config file."""
        # Create a test config file
        config_file = tmp_path / ".env.test"
        config_file.write_text("APP_NAME=test-from-file\nAPP_ENV=testing\n")

        result = runner.invoke(cli, ["--config-file", str(config_file), "config"])
        assert result.exit_code == 0
        assert "test-from-file" in result.output

    def test_config_json_output(self, runner):
        """Test config command with JSON output."""
        result = runner.invoke(cli, ["--output-format", "json", "config"])
        assert result.exit_code == 0

        # Should be valid JSON
        data = json.loads(result.output)
        assert isinstance(data, dict)
        assert "APP_NAME" in data or "LOG_LEVEL" in data


class TestRepeatCommand:
    """Tests for repeat command."""

    @pytest.fixture
    def runner(self):
        return CliRunner()

    def test_repeat_basic(self, runner):
        """Test repeat command."""
        result = runner.invoke(cli, ["repeat", "--count", "3", "--message", "test"])
        assert result.exit_code == 0
        assert "1: test" in result.output
        assert "2: test" in result.output
        assert "3: test" in result.output

    def test_repeat_short_options(self, runner):
        """Test repeat command with short options."""
        result = runner.invoke(cli, ["repeat", "-c", "2", "-m", "hello"])
        assert result.exit_code == 0
        assert "1: hello" in result.output
        assert "2: hello" in result.output

    def test_repeat_defaults(self, runner):
        """Test repeat command with defaults."""
        result = runner.invoke(cli, ["repeat"])
        assert result.exit_code == 0
        assert "1: Hello World" in result.output

    def test_repeat_invalid_count(self, runner):
        """Test repeat command with invalid count."""
        result = runner.invoke(cli, ["repeat", "--count", "0"])
        assert result.exit_code == 2  # Validation error code
        assert "Error:" in result.output

    def test_repeat_json_output(self, runner):
        """Test repeat command with JSON output."""
        result = runner.invoke(
            cli,
            ["--output-format", "json", "repeat", "-c", "2", "-m", "test"]
        )
        assert result.exit_code == 0

        data = json.loads(result.output)
        assert isinstance(data, list)
        assert len(data) == 2
        assert "1: test" in data[0]
        assert "2: test" in data[1]


class TestErrorHandling:
    """Tests for error handling."""

    @pytest.fixture
    def runner(self):
        return CliRunner()

    def test_invalid_command(self, runner):
        """Test invalid command."""
        result = runner.invoke(cli, ["invalid-command"])
        assert result.exit_code != 0
        assert "Error:" in result.output or "No such command" in result.output

    def test_command_error_with_verbose(self, runner):
        """Test command error with verbose flag."""
        # calc with invalid operation should show error
        result = runner.invoke(cli, ["--verbose", "calc", "invalid", "1", "2"])
        assert result.exit_code != 0
        assert "Error:" in result.output