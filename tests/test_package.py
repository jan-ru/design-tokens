"""The shipped token files."""

import json
import shutil
import subprocess
import tomllib
import zipfile
from importlib import resources
from pathlib import Path

import pytest

from design_tokens.tokens import THEMES

ROOT = Path(__file__).resolve().parent.parent


@pytest.mark.parametrize("theme", THEMES)
def test_each_horizon_theme_ships_as_package_data_and_parses(theme: str):
    text = resources.files("design_tokens").joinpath("horizon", f"{theme}.tokens.json").read_text(encoding="utf-8")
    assert "Main" in json.loads(text)


@pytest.mark.skipif(shutil.which("uv") is None, reason="uv is not on PATH, so the wheel cannot be built")
def test_the_built_wheel_holds_the_four_token_files_byte_for_byte(tmp_path: Path):
    subprocess.run(["uv", "build", "--wheel", "--out-dir", str(tmp_path)], cwd=ROOT, check=True, capture_output=True)
    (wheel,) = tmp_path.glob("design_tokens-*.whl")
    with zipfile.ZipFile(wheel) as archive:
        members = {name for name in archive.namelist() if name.endswith(".tokens.json")}
        assert members == {f"design_tokens/horizon/{theme}.tokens.json" for theme in THEMES}
        for name in members:
            assert archive.read(name) == (ROOT / name).read_bytes()


def test_the_licence_covers_the_code_and_the_token_data():
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    assert project["license"] == "MIT AND CC-BY-4.0"
