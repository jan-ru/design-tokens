"""`python -m design_tokens`.

`main` runs in the test process, so coverage sees the command line; one test runs the module the way a user does.
"""

import runpy
import subprocess
import sys
from importlib.metadata import PackageNotFoundError, version

import pytest

from design_tokens import __main__ as cli
from design_tokens import great_docs
from design_tokens.textual import render
from design_tokens.tokens import THEMES


def run(capsys: pytest.CaptureFixture[str], *args: str) -> tuple[int, str, str]:
    """Run the command line in-process: its exit status, stdout and stderr."""
    try:
        code = cli.main(list(args))
    except SystemExit as exc:
        code = exc.code if isinstance(exc.code, int) else 1
    out, err = capsys.readouterr()
    return code, out, err


def test_textual_prints_the_evening_theme_by_default(capsys):
    assert run(capsys, "textual") == (0, render("evening"), "")


def test_textual_theme_prints_the_named_theme(capsys):
    for theme in THEMES:
        assert run(capsys, "textual", "--theme", theme) == (0, render(theme), "")


def test_great_docs_prints_the_stylesheet(capsys):
    assert run(capsys, "great-docs") == (0, great_docs.render(), "")


def test_an_unknown_theme_exits_2_with_argparse_s_message(capsys):
    code, out, err = run(capsys, "textual", "--theme", "nope")
    assert (code, out) == (2, "")
    assert "invalid choice: 'nope'" in err


def test_version_prints_the_package_name_and_installed_version(capsys):
    assert run(capsys, "--version") == (0, f"design-tokens {version('design-tokens')}\n", "")


def test_no_command_exits_2(capsys):
    code, out, err = run(capsys)
    assert (code, out) == (2, "")
    assert "required" in err


def test_a_command_still_runs_when_the_package_metadata_is_not_installed(capsys, monkeypatch):
    def missing(name: str) -> str:
        raise PackageNotFoundError(name)

    monkeypatch.setattr(cli, "version", missing)
    assert run(capsys, "textual") == (0, render("evening"), "")


def test_running_the_module_exits_with_main_s_status(capsys, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["design_tokens", "textual", "--theme", "morning"])
    monkeypatch.delitem(sys.modules, "design_tokens.__main__")  # runpy executes it afresh, as `python -m` does
    with pytest.raises(SystemExit) as exc:
        runpy.run_module("design_tokens", run_name="__main__")
    assert exc.value.code == 0
    assert capsys.readouterr().out == render("morning")


def test_python_dash_m_design_tokens_runs_the_command_line():
    result = subprocess.run(
        [sys.executable, "-m", "design_tokens", "textual"], capture_output=True, text=True, check=False
    )
    assert (result.returncode, result.stdout, result.stderr) == (0, render("evening"), "")
