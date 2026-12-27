# Great Docs stylesheet: the Horizon colours for a documentation site

- **Code:** [`design_tokens/great_docs.py`](../../design_tokens/great_docs.py)
- **Related:** [tokens](tokens.md), [Textual theme](textual-theme.md) (the command line)

## Goal

The documentation sites built with Great Docs look like jan-ru/businessglossary: the same Horizon colours and font, in
light and dark mode. Their layout stays Great Docs' own.

## Decisions

- **One stylesheet for both modes.** Great Docs switches with the classes `quarto-light` and `quarto-dark`, so Morning
  Horizon fills the first and Evening Horizon the second; there is no theme to choose.
- **The names and tokens are the glossary's** (`MAPPING`): fg `sapTextColor`, bg `sapBackgroundColor`, muted
  `sapContent_LabelColor`, line `sapGroup_ContentBorderColor`, field-line `sapField_BorderColor`, accent
  `sapLinkColor`, focus `sapContent_FocusColor`, chip `sapNeutralBackground`.
- **Great Docs' variables first.** The stylesheet sets its `--gd-*` variables, and has a rule of its own only where
  Great Docs 0.18 fixes a colour. A Great Docs upgrade can rename either, so look at a page in both modes after one.
- **Syntax highlighting, callouts and labels keep Great Docs' colours.** They carry meaning the eight tokens do not.
- **The consumer commits the output**, so its docs build needs nothing from this repository.

## Behaviour

`uv run pytest`. Each statement ends in the tests that prove it, written `path::test` from the repository root.

- The mapping is the one above, in order: `tests/test_great_docs.py::test_the_mapping_is_the_glossary_s_names_to_horizon_tokens_in_order`
- Light mode gets Morning Horizon's colours and dark mode Evening Horizon's: `tests/test_great_docs.py::test_morning_gives_the_light_colours_and_evening_the_dark_ones`
- Every colour comes from a token: `tests/test_great_docs.py::test_the_rules_hold_no_colour_of_their_own`, `tests/test_great_docs.py::test_every_variable_used_is_defined`
- Text, links and labels reach a contrast of 4.5 to 1 on the page, and code on its background: `tests/test_great_docs.py::test_text_links_and_labels_reach_4_5_to_1_on_the_page`
- The first line says that the file is generated and credits SAP: `tests/test_great_docs.py::test_the_stylesheet_says_it_is_generated_and_credits_sap`
- The output is well-formed, ends in one newline and is the same each time: `tests/test_great_docs.py::test_the_braces_balance_and_it_ends_in_one_newline`
- `python -m design_tokens great-docs` prints it: `tests/test_cli.py::test_great_docs_prints_the_stylesheet`
