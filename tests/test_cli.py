"""`python -m design_tokens`."""

import subprocess
import sys
from importlib.metadata import version

from design_tokens.textual import render
from design_tokens.tokens import THEMES


def run(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run([sys.executable, "-m", "design_tokens", *args], capture_output=True, text=True, check=False)


def test_textual_prints_the_evening_theme_by_default():
    result = run("textual")
    assert (result.returncode, result.stdout, result.stderr) == (0, render("evening"), "")


def test_textual_theme_prints_the_named_theme():
    for theme in THEMES:
        result = run("textual", "--theme", theme)
        assert (result.returncode, result.stdout) == (0, render(theme))


def test_an_unknown_theme_exits_2_with_argparse_s_message():
    result = run("textual", "--theme", "nope")
    assert result.returncode == 2
    assert result.stdout == ""
    assert "invalid choice: 'nope'" in result.stderr


def test_version_prints_the_package_name_and_installed_version():
    result = run("--version")
    assert (result.returncode, result.stdout) == (0, f"design-tokens {version('design-tokens')}\n")


def test_no_command_exits_2():
    assert run().returncode == 2


def test_a_command_still_runs_when_the_package_metadata_is_not_installed():
    code = (
        "import importlib.metadata as m, sys\n"
        "def missing(name): raise m.PackageNotFoundError(name)\n"
        "m.version = missing\n"
        "from design_tokens.__main__ import main\n"
        "sys.exit(main(['textual']))\n"
    )
    result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=False)
    assert (result.returncode, result.stdout) == (0, render("evening"))
