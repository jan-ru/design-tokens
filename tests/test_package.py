"""The shipped token files."""

import json
from importlib import resources

import pytest

from design_tokens.tokens import THEMES


@pytest.mark.parametrize("theme", THEMES)
def test_each_horizon_theme_ships_as_package_data_and_parses(theme: str):
    text = resources.files("design_tokens").joinpath("horizon", f"{theme}.tokens.json").read_text(encoding="utf-8")
    assert "Main" in json.loads(text)
