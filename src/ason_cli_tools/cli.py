"""Command-line interface for ason_cli_tools."""

import json
import sys
from typing import Any, Dict, List, Optional

import click

from . import __version__
from .core import (
    calculate,
    format_output,
    get_statistics,
    greet,
    validate_email,
)
from .config import get_config
from .utils import setup_logging


# Configure logging
logger = setup_logging()

# Create main CLI group
@click.group(
    context_settings={"help_option_names": ["-h", "--help"]},
    invoke_without_command=True,
)
@click.version_option(__version__, "-V", "--version", message="%(prog)s v%(version)s")
@click.option(
    "--verbose",
    "-v",
    is_flag=True,
    help="Enable verbose output.",
)
@click.option(
    "--output-format",
    "-o",
    type=click.Choice(["text", "json", "yaml"]),
    default="text",
    help="Output format.",
)
@click.option(
    "--config-file",
    "-c",
    type=click.Path(exists=True, dir_okay=False),
    help="Path to configuration file.",
)
@click.pass_context
def cli(
    ctx: click.Context,
    verbose: bool,
    output_format: str,
    config_file: Optional[str],
) -> None:
    """
    ason-cli-tools - A Python command-line tool project template.

    This tool provides various utilities and examples of CLI functionality.
    """
    # Ensure context object exists
    if ctx.obj is None:
        ctx.obj = {}

    # Store options in context
    ctx.obj["verbose"] = verbose
    ctx.obj["output_format"] = output_format

    # Load configuration
    try:
        config = get_config(config_file)
        ctx.obj["config"] = config
    except Exception as e:
        logger.error(f"Failed to load configuration: {e}")
        if verbose:
            raise
        click.echo(f"Warning: Configuration error: {e}", err=True)

    # Set up logging level based on verbose flag
    if verbose:
        logger.setLevel("DEBUG")
        logger.debug("Verbose mode enabled")
    else:
        logger.setLevel("INFO")

    # If no command is invoked, show help
    if ctx.invoked_subcommand is None:
        click.echo(ctx.get_help())
        ctx.exit(0)


@cli.command()
@click.pass_context
def version(ctx: click.Context) -> None:
    """Show version information."""
    info = {
        "name": "ason-cli-tools",
        "version": __version__,
        "python_version": sys.version,
        "platform": sys.platform,
    }

    output = format_output(info, ctx.obj.get("output_format", "text"))
    click.echo(output)


@cli.command()
@click.argument("name")
@click.option(
    "--greeting",
    "-g",
    default="Hello",
    help="Greeting word to use.",
)
@click.pass_context
def hello(ctx: click.Context, name: str, greeting: str) -> None:
    """Greet someone by name."""
    try:
        message = greet(name, greeting)
        if ctx.obj.get("output_format") == "json":
            output = json.dumps({"greeting": message})
        else:
            output = message
        click.echo(output)
    except Exception as e:
        logger.error(f"Error in hello command: {e}")
        click.echo(f"Error: {e}", err=True)
        ctx.exit(1)


@cli.command()
@click.argument("operation")
@click.argument("numbers", nargs=-1, type=float)
@click.pass_context
def calc(ctx: click.Context, operation: str, numbers: List[float]) -> None:
    """Perform calculations on numbers.

    OPERATION: add, subtract, multiply, divide, sum, average
    NUMBERS: One or more numbers to operate on
    """
    try:
        result = calculate(operation, list(numbers))
        output_data = {
            "operation": operation,
            "numbers": list(numbers),
            "result": result,
        }
        output = format_output(
            output_data,
            ctx.obj.get("output_format", "text"),
        )
        click.echo(output)
    except ValueError as e:
        logger.error(f"Validation error in calc command: {e}")
        click.echo(f"Error: {e}", err=True)
        ctx.exit(2)
    except ZeroDivisionError as e:
        logger.error(f"Division error in calc command: {e}")
        click.echo(f"Error: {e}", err=True)
        ctx.exit(3)
    except Exception as e:
        logger.error(f"Unexpected error in calc command: {e}")
        click.echo(f"Error: {e}", err=True)
        ctx.exit(1)


@cli.command()
@click.argument("email")
@click.pass_context
def validate(ctx: click.Context, email: str) -> None:
    """Validate an email address."""
    try:
        result = validate_email(email)
        output = format_output(
            result,
            ctx.obj.get("output_format", "text"),
        )
        click.echo(output)
        if not result["valid"]:
            ctx.exit(1)
    except Exception as e:
        logger.error(f"Error in validate command: {e}")
        click.echo(f"Error: {e}", err=True)
        ctx.exit(1)


@cli.command()
@click.argument("numbers", nargs=-1, type=float)
@click.pass_context
def stats(ctx: click.Context, numbers: List[float]) -> None:
    """Calculate statistics for numbers."""
    try:
        result = get_statistics(list(numbers))
        output = format_output(
            result,
            ctx.obj.get("output_format", "text"),
        )
        click.echo(output)
    except ValueError as e:
        logger.error(f"Validation error in stats command: {e}")
        click.echo(f"Error: {e}", err=True)
        ctx.exit(2)
    except Exception as e:
        logger.error(f"Unexpected error in stats command: {e}")
        click.echo(f"Error: {e}", err=True)
        ctx.exit(1)


@cli.command()
@click.argument("data")
@click.option(
    "--format",
    "-f",
    "output_format",
    type=click.Choice(["text", "json", "yaml"]),
    default="text",
    help="Output format.",
)
@click.pass_context
def format(ctx: click.Context, data: str, output_format: str) -> None:
    """Format data in different output formats.

    DATA: JSON string or plain text to format
    """
    try:
        # Try to parse as JSON first
        try:
            parsed_data = json.loads(data)
        except json.JSONDecodeError:
            # If not JSON, treat as plain text
            parsed_data = data

        output = format_output(parsed_data, output_format)
        click.echo(output)
    except Exception as e:
        logger.error(f"Error in format command: {e}")
        click.echo(f"Error: {e}", err=True)
        ctx.exit(1)


@cli.command()
@click.pass_context
def config(ctx: click.Context) -> None:
    """Show current configuration."""
    try:
        config = ctx.obj.get("config", {})
        if not config:
            config = get_config()

        output = format_output(
            dict(config.items()),
            ctx.obj.get("output_format", "text"),
        )
        click.echo(output)
    except Exception as e:
        logger.error(f"Error in config command: {e}")
        click.echo(f"Error: {e}", err=True)
        ctx.exit(1)


@cli.command()
@click.option(
    "--count",
    "-c",
    default=1,
    type=int,
    help="Number of times to repeat.",
)
@click.option(
    "--message",
    "-m",
    default="Hello World",
    help="Message to repeat.",
)
@click.pass_context
def repeat(ctx: click.Context, count: int, message: str) -> None:
    """Repeat a message multiple times."""
    try:
        if count < 1:
            raise ValueError("Count must be at least 1")

        results = []
        for i in range(count):
            results.append(f"{i + 1}: {message}")

        output = format_output(
            results,
            ctx.obj.get("output_format", "text"),
        )
        click.echo(output)
    except ValueError as e:
        logger.error(f"Validation error in repeat command: {e}")
        click.echo(f"Error: {e}", err=True)
        ctx.exit(2)
    except Exception as e:
        logger.error(f"Unexpected error in repeat command: {e}")
        click.echo(f"Error: {e}", err=True)
        ctx.exit(1)


# Error handler for the CLI
def handle_error(ctx: click.Context, error: Exception) -> None:
    """Handle errors in CLI commands."""
    logger.error(f"CLI error: {error}", exc_info=True)
    if ctx.obj.get("verbose", False):
        click.echo(f"Error details: {error}", err=True)
    else:
        click.echo(f"Error: {error}", err=True)
    ctx.exit(1)


# Register error handler
cli.add_command(version)
cli.add_command(hello)
cli.add_command(calc)
cli.add_command(validate)
cli.add_command(stats)
cli.add_command(format)
cli.add_command(config)
cli.add_command(repeat)