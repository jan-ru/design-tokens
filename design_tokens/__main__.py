"""`python -m design_tokens textual [--theme THEME]`."""

import argparse
import sys
from importlib.metadata import version

from design_tokens.textual import render
from design_tokens.tokens import THEMES


class _Version(argparse.Action):
    """`--version`, reading the installed metadata only when asked for."""

    def __call__(self, parser, namespace, values, option_string=None):
        sys.stdout.write(f"design-tokens {version('design-tokens')}\n")
        parser.exit()


def main(argv: list[str] | None = None) -> int:
    """Run the command line.

    Args:
        argv: The arguments after the program name; `sys.argv` when None.

    Returns:
        The exit status.
    """
    parser = argparse.ArgumentParser(prog="design_tokens", description="Render the Horizon design tokens.")
    parser.add_argument("--version", action=_Version, nargs=0, help="show the installed version and exit")
    commands = parser.add_subparsers(dest="command", required=True)
    textual = commands.add_parser("textual", help="print a Textual Theme as Python source")
    textual.add_argument("--theme", choices=THEMES, default="evening", help="the Horizon theme (default: evening)")
    args = parser.parse_args(argv)
    sys.stdout.write(render(args.theme))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
