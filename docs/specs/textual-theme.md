# Textual theme: render a Horizon theme as `Theme` source, and the command line

- **Code:** [`design_tokens/textual.py`](../../design_tokens/textual.py),
  [`design_tokens/__main__.py`](../../design_tokens/__main__.py)
- **Related:** [tokens](tokens.md)

## Goal

A consumer's terminal app gets a Textual `Theme` whose colours are Horizon's, without this package depending on
Textual.

## Decisions

- **The output is source text.** `render` prints one `HORIZON_<THEME> = Theme(...)` assignment; the consumer's module
  imports `Theme` and holds the text, so this package has no dependencies and no Textual version to follow.
- **The mapping is fixed**, Textual colour to Horizon token (`MAPPING`): primary `sapHighlightColor`, secondary
  `sapContent_LabelColor`, accent `sapBrandColor`, background `sapBackgroundColor`, surface
  `sapGroup_ContentBackground`, panel `sapHoverColor`, foreground `sapNeutralTextColor`, error
  `sapNegativeTextColor`, success `sapPositiveTextColor`, warning `sapCriticalColor`.
- **`dark=True`** for `evening` and `high-contrast-black`.

## Behaviour

`uv run pytest`. Each statement ends in the tests that prove it, written `path::test` from the repository root.

- The mapping from Textual colours to Horizon tokens is the one above, in order: `tests/test_textual.py::test_the_mapping_is_textual_colour_to_horizon_token_in_order`
- Evening renders exactly the ten expected colours: `tests/test_textual.py::test_evening_renders_exactly_these_values`
- Every theme renders source that parses and ends in one newline, identically each time: `tests/test_textual.py::test_every_theme_renders_python_source_that_parses_and_ends_in_one_newline`, `tests/test_textual.py::test_rendering_twice_is_identical`
- The constant, the `name` and `dark` follow the theme: `tests/test_textual.py::test_the_constant_the_name_and_the_dark_flag_follow_the_theme`
- The source imports nothing: `tests/test_textual.py::test_the_rendered_source_does_not_import_textual`
- An unknown theme is refused: `tests/test_textual.py::test_an_unknown_theme_raises_value_error`
- `python -m design_tokens textual` prints the evening theme, and `--theme` names another: `tests/test_cli.py::test_textual_prints_the_evening_theme_by_default`, `tests/test_cli.py::test_textual_theme_prints_the_named_theme`, `tests/test_cli.py::test_python_dash_m_design_tokens_runs_the_command_line`
- Running the module exits with `main`'s status: `tests/test_cli.py::test_running_the_module_exits_with_main_s_status`
- An unknown theme exits 2 with argparse's message, and no command exits 2: `tests/test_cli.py::test_an_unknown_theme_exits_2_with_argparse_s_message`, `tests/test_cli.py::test_no_command_exits_2`
- `--version` prints `design-tokens <version>`, and no other command needs the package metadata: `tests/test_cli.py::test_a_command_still_runs_when_the_package_metadata_is_not_installed`, `tests/test_cli.py::test_version_prints_the_package_name_and_installed_version`
