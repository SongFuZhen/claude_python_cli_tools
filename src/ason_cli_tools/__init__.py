"""
ason_cli_tools - A Python command-line tool project template.
"""

__version__ = "0.1.0"
__author__ = "Your Name"
__email__ = "your.email@example.com"

# Import main components to make them available at package level
from .cli import cli
from .core import greet, calculate

__all__ = ["cli", "greet", "calculate"]