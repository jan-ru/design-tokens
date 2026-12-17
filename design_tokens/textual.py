"""Render a Horizon theme as the source text of a Textual `Theme`.

The package never imports Textual: it prints text, and the consumer's module imports `Theme` and holds the result.
"""

from design_tokens.tokens import colour, load

# Textual colour -> Horizon token, in the order they are written.
MAPPING = {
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

_DARK = frozenset({"evening", "high-contrast-black"})


def render(theme: str) -> str:
    """The theme as Python source: one `Theme(...)` assignment, ending in a newline.

    Args:
        theme: One of `design_tokens.tokens.THEMES`.

    Returns:
        `HORIZON_<THEME> = Theme(name="horizon-<theme>", ...)` with the `MAPPING` colours and `dark=`.

    Raises:
        ValueError: The theme is not a known one.
    """
    tokens = load(theme)
    lines = [
        f"HORIZON_{theme.upper().replace('-', '_')} = Theme(",
        f'    name="horizon-{theme}",',
        *(f'    {textual}="{colour(tokens, token)}",' for textual, token in MAPPING.items()),
        f"    dark={theme in _DARK},",
        ")",
    ]
    return "\n".join(lines) + "\n"
