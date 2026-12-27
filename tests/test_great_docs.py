"""Rendering the Horizon colours as a stylesheet for a Great Docs site."""

import re

from design_tokens.great_docs import MAPPING, render
from design_tokens.tokens import colour, load

VARIABLES = """\
:root, html.quarto-light, body.quarto-light {
  --hz-fg: #131e29;
  --hz-bg: #f5f6f7;
  --hz-muted: #556b82;
  --hz-line: #d9d9d9;
  --hz-field-line: #556b81;
  --hz-accent: #0064d9;
  --hz-focus: #0032a5;
  --hz-chip: #eff1f2;
}
html.quarto-dark, body.quarto-dark {
  --hz-fg: #f5f6f7;
  --hz-bg: #12171c;
  --hz-muted: #8396a8;
  --hz-line: #323c48;
  --hz-field-line: #a9b4be;
  --hz-accent: #008fff;
  --hz-focus: #9ad3ff;
  --hz-chip: #242e38;
}
"""


def _contrast(one: str, other: str) -> float:
    """The WCAG contrast ratio of two `#rrggbb` colours."""

    def luminance(value: str) -> float:
        parts = [int(value[i : i + 2], 16) / 255 for i in (1, 3, 5)]
        red, green, blue = (p / 12.92 if p <= 0.04045 else ((p + 0.055) / 1.055) ** 2.4 for p in parts)
        return 0.2126 * red + 0.7152 * green + 0.0722 * blue

    dark, light = sorted((luminance(one), luminance(other)))
    return (light + 0.05) / (dark + 0.05)


def test_the_mapping_is_the_glossary_s_names_to_horizon_tokens_in_order():
    assert list(MAPPING.items()) == [
        ("fg", "sapTextColor"),
        ("bg", "sapBackgroundColor"),
        ("muted", "sapContent_LabelColor"),
        ("line", "sapGroup_ContentBorderColor"),
        ("field-line", "sapField_BorderColor"),
        ("accent", "sapLinkColor"),
        ("focus", "sapContent_FocusColor"),
        ("chip", "sapNeutralBackground"),
    ]


def test_morning_gives_the_light_colours_and_evening_the_dark_ones():
    assert VARIABLES in render()


def test_the_rules_hold_no_colour_of_their_own():
    rules = render().split(VARIABLES)[1]
    assert not re.search(r"#[0-9a-fA-F]{3,8}\s*[;,)]|\brgba?\(", rules)


def test_every_variable_used_is_defined():
    css = render()
    assert set(re.findall(r"var\(--hz-([a-z-]+)\)", css)) == set(MAPPING)


def test_the_stylesheet_says_it_is_generated_and_credits_sap():
    first = render().splitlines()[0]
    assert "do not edit" in first
    assert "CC BY 4.0" in first


def test_the_braces_balance_and_it_ends_in_one_newline():
    css = render()
    assert css.count("{") == css.count("}")
    assert css.endswith("}\n")
    assert css == render()


def test_text_links_and_labels_reach_4_5_to_1_on_the_page():
    for theme in ("morning", "evening"):
        tokens = load(theme)
        page = colour(tokens, MAPPING["bg"])
        for name in ("fg", "muted", "accent"):
            assert _contrast(colour(tokens, MAPPING[name]), page) >= 4.5, (theme, name)
        assert _contrast(colour(tokens, MAPPING["fg"]), colour(tokens, MAPPING["chip"])) >= 4.5, theme
