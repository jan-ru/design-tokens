"""The npm manifest that lets pnpm pin the repository by git tag."""

import json
import shutil
import subprocess
import tomllib
from pathlib import Path

import pytest

from design_tokens.tokens import THEMES

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
PYPROJECT = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
TOKEN_FILES = {f"design_tokens/horizon/{theme}.tokens.json" for theme in THEMES}


def tracked_files() -> set[str]:
    out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return set(out.split("\n")) - {""}


def covered_by_files() -> set[str]:
    """The tracked files each `files` entry selects: a directory entry ends in `/`."""
    tracked = tracked_files()
    covered: set[str] = set()
    for entry in MANIFEST["files"]:
        covered |= {f for f in tracked if f.startswith(entry)} if entry.endswith("/") else tracked & {entry}
    return covered


def test_the_manifest_version_equals_the_python_version():
    assert MANIFEST["version"] == PYPROJECT["project"]["version"]


def test_the_manifest_licence_equals_the_python_licence():
    assert MANIFEST["license"] == PYPROJECT["project"]["license"]


def test_the_manifest_is_private_and_declares_nothing_to_install_or_run():
    assert MANIFEST["private"] is True
    assert MANIFEST["name"] == "@jan-ru/design-tokens"
    assert not {"dependencies", "scripts", "exports", "main"} & MANIFEST.keys()


def test_files_cover_the_four_token_files_and_the_notices_and_nothing_else_under_design_tokens():
    assert covered_by_files() == TOKEN_FILES | {"NOTICE", "LICENSE"}


@pytest.mark.skipif(shutil.which("npm") is None, reason="npm is not on PATH, so the tarball cannot be listed")
def test_npm_pack_lists_the_token_files_the_notices_the_manifest_and_the_readme():
    out = subprocess.run(
        ["npm", "pack", "--dry-run", "--json"], cwd=ROOT, capture_output=True, text=True, check=True
    ).stdout
    packed = {f["path"] for f in json.loads(out)[0]["files"]}
    assert packed == TOKEN_FILES | {"NOTICE", "LICENSE", "package.json", "README.md"}
