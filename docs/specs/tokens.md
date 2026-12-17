# Tokens: the Horizon files and reading a colour from them

- **Code:** [`design_tokens/tokens.py`](../../design_tokens/tokens.py),
  [`design_tokens/horizon/`](../../design_tokens/horizon), [`NOTICE`](../../NOTICE)
- **Related:** [textual theme](textual-theme.md)

## Goal

The four SAP Horizon themes, exactly as Figma exports them, shipped inside the package, and one function that reads
a colour from them by its token name.

## Decisions

- **The files are never reformatted.** They are copied from Figma's "Export modes" byte for byte, so a re-export
  shows in a diff as what Figma changed. They are SAP's, under CC BY 4.0 (`NOTICE`); the code is MIT.
- **A token is found by its key, not its path.** `sapHighlightColor` is enough wherever the group puts it. A key used
  by two tokens is refused rather than guessed (`sapFontFamily` is one).
- **A translucent colour is an error, not an opaque one.** The hex in the export drops alpha, so `colour` refuses
  any token whose alpha is not 1.
- **The licence says both.** The package metadata is `MIT AND CC-BY-4.0`: the wheel carries the token data.
- **An alias is followed by its full path.** `"{Main.sapHighlightColor}"` names a token from the document's root.

## Behaviour

`uv run pytest`. Each statement ends in the tests that prove it, written `path::test` from the repository root.

- Each of the four themes (`morning`, `evening`, `high-contrast-white`, `high-contrast-black`) loads, and the built wheel holds all four files byte for byte as in the source: `tests/test_package.py::test_each_horizon_theme_ships_as_package_data_and_parses`, `tests/test_package.py::test_the_built_wheel_holds_the_four_token_files_byte_for_byte`, `tests/test_tokens.py::test_every_theme_loads`
- An unknown theme is refused with the known ones named: `tests/test_tokens.py::test_an_unknown_theme_raises_naming_the_known_ones`
- A colour is read as lower-case `#rrggbb`, and differs per theme: `tests/test_tokens.py::test_evening_s_highlight_colour_is_lower_cased`, `tests/test_tokens.py::test_morning_s_highlight_colour_differs`
- A token is found in a nested group: `tests/test_tokens.py::test_a_token_is_found_in_a_nested_group`
- An alias, or a chain of aliases, is followed to its target: `tests/test_tokens.py::test_an_alias_is_followed_to_its_target`, `tests/test_tokens.py::test_an_alias_of_an_alias_is_followed_to_the_end`
- A missing name or alias target is a `KeyError` naming it: `tests/test_tokens.py::test_a_missing_name_raises_key_error_naming_it`, `tests/test_tokens.py::test_an_alias_to_nothing_raises_key_error_naming_the_target`
- A translucent colour (alpha other than 1), also behind an alias, is refused, because its hex would read as opaque: `tests/test_tokens.py::test_a_translucent_colour_is_refused_naming_it`, `tests/test_tokens.py::test_an_alias_to_a_translucent_colour_is_refused`
- A token that is not a colour, a name two tokens share and an alias cycle are each a `ValueError` naming it: `tests/test_tokens.py::test_a_token_that_is_not_a_colour_raises_value_error_naming_it`, `tests/test_tokens.py::test_a_name_used_by_two_tokens_raises_value_error_naming_it`, `tests/test_tokens.py::test_an_alias_cycle_raises_value_error_naming_the_name`
- The repository is installable by pnpm from a git tag as `@jan-ru/design-tokens`; the manifest is private, takes its version and licence from `pyproject.toml`, has exactly the keys `name`, `version`, `description`, `private`, `license`, `repository` and `files` (so it installs and runs nothing), and ships only the four token files, `NOTICE` and `LICENSE`: `tests/test_npm_manifest.py::test_the_manifest_version_equals_the_python_version`, `tests/test_npm_manifest.py::test_the_manifest_licence_equals_the_python_licence`, `tests/test_npm_manifest.py::test_the_manifest_is_private_and_named_for_the_scope`, `tests/test_npm_manifest.py::test_the_manifest_has_exactly_the_allowed_keys_so_it_installs_and_runs_nothing`, `tests/test_npm_manifest.py::test_every_files_entry_matches_a_tracked_file`, `tests/test_npm_manifest.py::test_files_cover_the_four_token_files_and_the_notices_and_nothing_else_under_design_tokens`, `tests/test_npm_manifest.py::test_npm_pack_lists_the_token_files_the_notices_the_manifest_and_the_readme`

## Out of scope

- Reading a token that is not a colour (spacing, shadows, fonts); the CSS consumer does that itself.
