"""`python -m design_tokens textual [--theme THEME]`."""

import argparse
import sys
from importlib.metadata import version

from design_tokens.textual import render
from design_tokens.tokens import THEMES


def main(argv: list[str] | None = None) -> int:
    """Run the command line.

    Args:
        argv: The arguments after the program name; `sys.argv` when None.

    Returns:
        The exit status.
    """
    parser = argparse.ArgumentParser(prog="design_tokens", description="Render the Horizon design tokens.")
    parser.add_argument("--version", action="version", version=f"design-tokens {version('design-tokens')}")
    commands = parser.add_subparsers(dest="command", required=True)
    textual = commands.add_parser("textual", help="print a Textual Theme as Python source")
    textual.add_argument("--theme", choices=THEMES, default="evening", help="the Horizon theme (default: evening)")
    args = parser.parse_args(argv)
    sys.stdout.write(render(args.theme))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
