"""Loading a Horizon theme and reading a colour from it."""

import pytest

from design_tokens.tokens import THEMES, colour, load


def test_the_four_horizon_themes_are_known():
    assert THEMES == ("morning", "evening", "high-contrast-white", "high-contrast-black")


@pytest.mark.parametrize("theme", THEMES)
def test_every_theme_loads(theme: str):
    assert "Main" in load(theme)


def test_an_unknown_theme_raises_naming_the_known_ones():
    with pytest.raises(ValueError, match="nope") as error:
        load("nope")
    for theme in THEMES:
        assert theme in str(error.value)


def test_evening_s_highlight_colour_is_lower_cased():
    assert colour(load("evening"), "sapHighlightColor") == "#4db1ff"


def test_morning_s_highlight_colour_differs():
    assert colour(load("morning"), "sapHighlightColor") == "#0064d9"


def test_a_token_is_found_in_a_nested_group():
    tokens = load("evening")
    assert colour(tokens, "sapNegativeTextColor") == "#fa6161"  # Semantic.Text.sapNegativeTextColor
    assert colour(tokens, "sapHoverColor") == "#222b35"  # Interaction.sapHoverColor


def test_an_alias_is_followed_to_its_target():
    # Tab.Standard.sapTab_ForegroundColor is "{Main.sapHighlightColor}"
    assert colour(load("evening"), "sapTab_ForegroundColor") == "#4db1ff"


def test_an_alias_of_an_alias_is_followed_to_the_end():
    # Assistant.sapAssistant_BorderColor -> sapAssistant_Background -> sapAssistant_Color1
    tokens = load("evening")
    assert colour(tokens, "sapAssistant_BorderColor") == colour(tokens, "sapAssistant_Color1")


def test_a_missing_name_raises_key_error_naming_it():
    with pytest.raises(KeyError, match="sapNoSuchColor"):
        colour(load("evening"), "sapNoSuchColor")


def test_a_token_that_is_not_a_colour_raises_value_error_naming_it():
    with pytest.raises(ValueError, match="sapFontSize"):
        colour({"Font": {"sapFontSize": {"$type": "number", "$value": 14}}}, "sapFontSize")


def test_a_name_used_by_two_tokens_raises_value_error_naming_it():
    tokens = {
        "A": {"sapX": {"$type": "color", "$value": {"hex": "#000000"}}},
        "B": {"sapX": {"$type": "color", "$value": {"hex": "#ffffff"}}},
    }
    with pytest.raises(ValueError, match="sapX"):
        colour(tokens, "sapX")


def test_an_alias_cycle_raises_value_error_naming_the_name():
    tokens = {
        "G": {
            "sapA": {"$type": "color", "$value": "{G.sapB}"},
            "sapB": {"$type": "color", "$value": "{G.sapA}"},
        }
    }
    with pytest.raises(ValueError, match="sapA"):
        colour(tokens, "sapA")


def test_an_alias_to_nothing_raises_key_error_naming_the_target():
    tokens = {"G": {"sapA": {"$type": "color", "$value": "{G.sapGone}"}}}
    with pytest.raises(KeyError, match="G.sapGone"):
        colour(tokens, "sapA")


def test_a_translucent_colour_is_refused_naming_it():
    # sapContent_DisabledTextColor is #F5F6F7 at alpha 0.6 in evening; its hex alone would read as opaque.
    with pytest.raises(ValueError, match="sapContent_DisabledTextColor"):
        colour(load("evening"), "sapContent_DisabledTextColor")


def test_an_alias_to_a_translucent_colour_is_refused():
    tokens = {
        "G": {
            "sapA": {"$type": "color", "$value": "{G.sapB}"},
            "sapB": {"$type": "color", "$value": {"hex": "#000000", "alpha": 0.5}},
        }
    }
    with pytest.raises(ValueError, match="sapB"):
        colour(tokens, "sapA")
