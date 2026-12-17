"""Rendering a Horizon theme as Textual `Theme` source text."""

import ast

import pytest

from design_tokens.textual import MAPPING, render
from design_tokens.tokens import THEMES

EVENING = """\
HORIZON_EVENING = Theme(
    name="horizon-evening",
    primary="#4db1ff",
    secondary="#8396a8",
    accent="#0070f2",
    background="#12171c",
    surface="#1d232a",
    panel="#222b35",
    foreground="#f5f6f7",
    error="#fa6161",
    success="#97dd40",
    warning="#ffdf72",
    dark=True,
)
"""


def test_the_mapping_is_textual_colour_to_horizon_token_in_order():
    assert MAPPING == {
        "primary": "sapHighlightColor",
        "secondary": "sapContent_LabelColor",
        "accent": "sapBrandColor",
        "background": "sapBackgroundColor",
        "surface": "sapGroup_ContentBackground",
        "panel": "sapHoverColor",
        "foreground": "sapNeutralTextColor",
        "error": "sapNegativeTextColor",
        "success": "sapPositiveTextColor",
        "warning": "sapCriticalColor",
    }


def test_evening_renders_exactly_these_values():
    assert render("evening") == EVENING


@pytest.mark.parametrize("theme", THEMES)
def test_every_theme_renders_python_source_that_parses_and_ends_in_one_newline(theme: str):
    source = render(theme)
    assert source.endswith(")\n")
    assert not source.endswith("\n\n")
    ast.parse(source)


@pytest.mark.parametrize("theme", THEMES)
def test_rendering_twice_is_identical(theme: str):
    assert render(theme) == render(theme)


@pytest.mark.parametrize(
    ("theme", "constant", "dark"),
    [
        ("morning", "HORIZON_MORNING", False),
        ("evening", "HORIZON_EVENING", True),
        ("high-contrast-white", "HORIZON_HIGH_CONTRAST_WHITE", False),
        ("high-contrast-black", "HORIZON_HIGH_CONTRAST_BLACK", True),
    ],
)
def test_the_constant_the_name_and_the_dark_flag_follow_the_theme(theme: str, constant: str, dark: bool):
    source = render(theme)
    assert source.startswith(f"{constant} = Theme(\n")
    assert f'    name="horizon-{theme}",\n' in source
    assert f"    dark={dark},\n" in source


def test_the_rendered_source_does_not_import_textual():
    assert "import" not in render("evening")


def test_an_unknown_theme_raises_value_error():
    with pytest.raises(ValueError, match="nope"):
        render("nope")
