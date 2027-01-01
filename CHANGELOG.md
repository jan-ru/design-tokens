# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- **Four more shared agent rules** (jan-ru/control-tower#250): on merging, committing over a failing check, checking before stating, and deleting. `AGENTS.md` takes them over from control-tower's `docs/policies/agents.md` (its ADR-0053).

## [0.2.0] — 2026-12-27

### Added

- `python -m design_tokens great-docs` prints a stylesheet that gives a Great Docs 0.18 site the Horizon colours, Morning
  in light mode and Evening in dark mode, with the tokens jan-ru/businessglossary uses.
- **The shared agent rules** (jan-ru/control-tower#197): `AGENTS.md` starts with the block generated from control-tower's `docs/policies/agents.md` (its ADR-0045), and `CLAUDE.md` is a link to it, so every agent reads the same rules. Regenerate the block with control-tower's `github-config agents <checkout>`, never by hand.

### Changed

- CI fails when a line of `design_tokens` is not covered by the tests. The command-line tests run `main` in-process,
  so coverage sees them (it was 72 %, now 100 %).

## [0.1.1] — 2026-12-17

### Added

- A `package.json`, so pnpm can pin the repository by git tag as `@jan-ru/design-tokens`; it ships only the four token
  files, `NOTICE` and `LICENSE`.

## [0.1.0] — 2026-12-17

### Added

- The four SAP Horizon token files (Morning, Evening, High Contrast White, High Contrast Black), as exported from
  Figma, shipped as package data in `design_tokens/horizon/`, with a `NOTICE` for their CC BY 4.0 licence.
- `design_tokens.tokens`: `load` a theme and read a `colour` by token name, following aliases.
- `design_tokens.textual`: `render` a theme as the source of a Textual `Theme`, and the command line
  `python -m design_tokens textual --theme <theme>`.
- CI (`test` on Python 3.14 and 3.15, `features`, `secrets`), release assets (`metrics.json` and `sbom.cdx.json`),
  Dependabot, a gitleaks configuration and the feature registry with its specs.
