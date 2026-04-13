"""Tests for core module."""

import pytest

from ason_cli_tools.core import (
    calculate,
    format_output,
    get_statistics,
    greet,
    validate_email,
)


class TestGreet:
    """Tests for greet function."""

    def test_greet_default(self):
        """Test greet with default greeting."""
        result = greet("Alice")
        assert result == "Hello Alice!"

    def test_greet_custom(self):
        """Test greet with custom greeting."""
        result = greet("Bob", "Hi")
        assert result == "Hi Bob!"

    def test_greet_empty_name(self):
        """Test greet with empty name."""
        result = greet("", "Hello")
        assert result == "Hello !"

    def test_greet_special_characters(self):
        """Test greet with special characters in name."""
        result = greet("Name-O'Reilly", "Welcome")
        assert result == "Welcome Name-O'Reilly!"


class TestCalculate:
    """Tests for calculate function."""

    def test_calculate_add(self, sample_numbers):
        """Test addition calculation."""
        result = calculate("add", sample_numbers)
        assert result == 15.0

    def test_calculate_sum(self, sample_numbers):
        """Test sum calculation (alias for add)."""
        result = calculate("sum", sample_numbers)
        assert result == 15.0

    def test_calculate_subtract(self):
        """Test subtraction calculation."""
        result = calculate("subtract", [10, 3, 2])
        assert result == 5.0

    def test_calculate_multiply(self):
        """Test multiplication calculation."""
        result = calculate("multiply", [2, 3, 4])
        assert result == 24.0

    def test_calculate_divide(self):
        """Test division calculation."""
        result = calculate("divide", [10, 2])
        assert result == 5.0

    def test_calculate_average(self, sample_numbers):
        """Test average calculation."""
        result = calculate("average", sample_numbers)
        assert result == 3.0

    def test_calculate_empty_list(self):
        """Test calculation with empty list raises ValueError."""
        with pytest.raises(ValueError, match="Numbers list cannot be empty"):
            calculate("add", [])

    def test_calculate_divide_by_zero(self):
        """Test division by zero raises ZeroDivisionError."""
        with pytest.raises(ZeroDivisionError, match="Cannot divide by zero"):
            calculate("divide", [10, 0])

    def test_calculate_divide_wrong_args(self):
        """Test division with wrong number of arguments raises ValueError."""
        with pytest.raises(ValueError, match="Division requires exactly two numbers"):
            calculate("divide", [10, 2, 3])

    def test_calculate_unsupported_operation(self):
        """Test unsupported operation raises ValueError."""
        with pytest.raises(ValueError, match="Unsupported operation"):
            calculate("invalid", [1, 2, 3])


class TestValidateEmail:
    """Tests for validate_email function."""

    def test_validate_email_valid(self, sample_email_valid):
        """Test valid email address."""
        result = validate_email(sample_email_valid)
        assert result["valid"] is True
        assert result["reason"] == "Valid email format"
        assert result["suggestions"] == []

    def test_validate_email_invalid_no_at(self, sample_email_invalid):
        """Test invalid email without @ symbol."""
        result = validate_email(sample_email_invalid)
        assert result["valid"] is False
        assert "Missing @" in result["reason"]
        assert len(result["suggestions"]) > 0

    def test_validate_email_empty(self):
        """Test empty email address."""
        result = validate_email("")
        assert result["valid"] is False
        assert "Email is empty" in result["reason"]

    def test_validate_email_missing_local(self):
        """Test email missing local part."""
        result = validate_email("@example.com")
        assert result["valid"] is False
        assert "Missing local part" in result["reason"]

    def test_validate_email_missing_domain(self):
        """Test email missing domain part."""
        result = validate_email("user@")
        assert result["valid"] is False
        assert "Missing domain part" in result["reason"]

    def test_validate_email_no_dot_in_domain(self):
        """Test email without dot in domain."""
        result = validate_email("user@example")
        assert result["valid"] is False
        assert "Domain missing dot" in result["reason"]

    def test_validate_email_multiple_at(self):
        """Test email with multiple @ symbols."""
        result = validate_email("user@@example.com")
        assert result["valid"] is False
        assert "Multiple @" in result["reason"]


class TestFormatOutput:
    """Tests for format_output function."""

    def test_format_output_text_dict(self, sample_dict_data):
        """Test text format with dictionary."""
        result = format_output(sample_dict_data, "text")
        assert "name: test" in result
        assert "value: 123" in result
        assert "items: [1, 2, 3]" in result

    def test_format_output_text_list(self, sample_list_data):
        """Test text format with list."""
        result = format_output(sample_list_data, "text")
        assert "1" in result
        assert "2" in result
        assert "3" in result

    def test_format_output_text_string(self):
        """Test text format with string."""
        result = format_output("test string", "text")
        assert result == "test string"

    def test_format_output_json(self, sample_dict_data):
        """Test JSON format."""
        result = format_output(sample_dict_data, "json")
        assert '"name": "test"' in result
        assert '"value": 123' in result
        assert '"items": [1, 2, 3]' in result
        # Should be valid JSON
        import json
        parsed = json.loads(result)
        assert parsed == sample_dict_data

    def test_format_output_yaml(self, sample_dict_data):
        """Test YAML format (if PyYAML available)."""
        try:
            import yaml
            result = format_output(sample_dict_data, "yaml")
            # Should be valid YAML
            parsed = yaml.safe_load(result)
            assert parsed == sample_dict_data
        except ImportError:
            # PyYAML not installed, should fall back to JSON
            result = format_output(sample_dict_data, "yaml")
            assert '"name": "test"' in result  # JSON indicators

    def test_format_output_unsupported_format(self):
        """Test unsupported format raises ValueError."""
        with pytest.raises(ValueError, match="Unsupported format type"):
            format_output({"test": "data"}, "invalid")


class TestGetStatistics:
    """Tests for get_statistics function."""

    def test_get_statistics_basic(self, sample_numbers):
        """Test basic statistics calculation."""
        result = get_statistics(sample_numbers)
        assert result["count"] == 5
        assert result["sum"] == 15
        assert result["mean"] == 3
        assert result["min"] == 1
        assert result["max"] == 5
        assert result["range"] == 4

    def test_get_statistics_single_number(self):
        """Test statistics with single number."""
        result = get_statistics([42])
        assert result["count"] == 1
        assert result["sum"] == 42
        assert result["mean"] == 42
        assert result["min"] == 42
        assert result["max"] == 42
        assert result["range"] == 0

    def test_get_statistics_negative_numbers(self):
        """Test statistics with negative numbers."""
        result = get_statistics([-5, -3, -1])
        assert result["count"] == 3
        assert result["sum"] == -9
        assert result["mean"] == -3
        assert result["min"] == -5
        assert result["max"] == -1
        assert result["range"] == 4

    def test_get_statistics_mixed_numbers(self):
        """Test statistics with mixed positive and negative numbers."""
        result = get_statistics([-2, 0, 2])
        assert result["count"] == 3
        assert result["sum"] == 0
        assert result["mean"] == 0
        assert result["min"] == -2
        assert result["max"] == 2
        assert result["range"] == 4

    def test_get_statistics_empty_list(self):
        """Test statistics with empty list raises ValueError."""
        with pytest.raises(ValueError, match="Numbers list cannot be empty"):
            get_statistics([])