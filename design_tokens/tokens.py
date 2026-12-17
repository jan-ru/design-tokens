"""Load a Horizon theme's token file and read a colour from it."""

import json
from collections.abc import Iterator
from importlib import resources

THEMES = ("morning", "evening", "high-contrast-white", "high-contrast-black")


def load(theme: str) -> dict:
    """Read a theme's token file.

    Args:
        theme: One of `THEMES`.

    Returns:
        The parsed W3C design-tokens document.

    Raises:
        ValueError: The theme is not one of `THEMES`.
    """
    if theme not in THEMES:
        raise ValueError(f"unknown theme {theme!r}; the known themes are {', '.join(THEMES)}")
    text = resources.files("design_tokens").joinpath("horizon", f"{theme}.tokens.json").read_text(encoding="utf-8")
    return json.loads(text)


def _tokens(node: dict, path: tuple[str, ...] = ()) -> Iterator[tuple[tuple[str, ...], dict]]:
    """Every token (a group member with a `$type`) under `node`, with its path of keys."""
    for key, child in node.items():
        if not isinstance(child, dict):
            continue
        if "$type" in child:
            yield (*path, key), child
        else:
            yield from _tokens(child, (*path, key))


def _at(tokens: dict, path: str) -> dict:
    """The token an alias path such as `Main.sapHighlightColor` names."""
    node = tokens
    for key in path.split("."):
        if not isinstance(node, dict) or key not in node:
            raise KeyError(f"alias target {path!r} does not exist")
        node = node[key]
    return node


def _hex(tokens: dict, token: dict, name: str, seen: tuple[str, ...]) -> str:
    """The hex of a colour token, following an alias (`"{Group.name}"`) to its target."""
    if token.get("$type") != "color":
        raise ValueError(f"token {name!r} is not a colour (its type is {token.get('$type')!r})")
    value = token["$value"]
    if isinstance(value, str):
        target = value.removeprefix("{").removesuffix("}")
        if target in seen:
            raise ValueError(f"alias cycle at {name!r}: {' -> '.join((*seen, target))}")
        return _hex(tokens, _at(tokens, target), target, (*seen, target))
    if value.get("alpha", 1) != 1:
        raise ValueError(f"colour {name!r} is translucent (alpha {value['alpha']}); a hex value cannot carry that")
    return value["hex"].lower()


def colour(tokens: dict, name: str) -> str:
    """The colour of the token whose key is `name`, wherever it sits in the groups.

    Args:
        tokens: A document from `load`.
        name: A token's key, for example `sapHighlightColor`.

    Returns:
        The colour as lower-case `#rrggbb`; an alias is followed to its target.

    Raises:
        KeyError: No token has that key, or an alias names a token that does not exist.
        ValueError: The token is not a colour, is translucent, two tokens share the key, or aliases form a cycle.
    """
    found = [(path, token) for path, token in _tokens(tokens) if path[-1] == name]
    if not found:
        raise KeyError(f"no token named {name!r}")
    if len(found) > 1:
        paths = ", ".join(".".join(path) for path, _ in found)
        raise ValueError(f"the name {name!r} is ambiguous: {paths}")
    path, token = found[0]
    return _hex(tokens, token, name, (".".join(path),))
