# design-tokens

The SAP Horizon design tokens, as one released source for the jan-ru applications: the four Horizon themes exported
from Figma, and a small Python package that renders them for a consumer (first, a dark Textual theme).

Each consumer pins a release and renders what it needs: jan-ru/finance-tools (ADR-140) for its terminal apps, and
jan-ru/my-svelte-app for its CSS.

## Use from another project

The package has no runtime dependencies and is not published to an index; a consumer pins a tag. With uv:

```toml
[tool.uv.sources]
design-tokens = { git = "https://github.com/jan-ru/design-tokens", tag = "v0.1.1" }
```

The token files ship inside the package, in `design_tokens/horizon/`: `morning`, `evening`, `high-contrast-white`
and `high-contrast-black`, each `<theme>.tokens.json`.

## Pinning from Node

The repository is also installable by pnpm from a git tag, as `@jan-ru/design-tokens`:

```bash
pnpm add -D github:jan-ru/design-tokens#v0.1.1
```

Only the token files and their notices are installed; read them from
`node_modules/@jan-ru/design-tokens/design_tokens/horizon/<theme>.tokens.json`.

## Command line

```bash
python -m design_tokens textual --theme evening   # a Textual Theme, as Python source, on stdout
python -m design_tokens great-docs                # a stylesheet for a Great Docs site, light and dark, on stdout
python -m design_tokens --version
```

The themes are `morning`, `evening` (the default), `high-contrast-white` and `high-contrast-black`. The output is
source text: the package never imports Textual, so the consumer's module imports `Theme` and holds what is printed.

A documentation site built with Great Docs 0.18 commits the output of `great-docs`, for example as `horizon.css`, and
names it in its `great-docs.yml`:

```yaml
quarto:
  format:
    html:
      css: horizon.css
```

## Regenerating after a Figma change

1. In Figma, open the Horizon variables, choose **Export modes**, and download `Horizon.zip` (four files: Morning
   Horizon, Evening Horizon, High Contrast White, High Contrast Black).
2. Unzip into a new empty folder and copy the four files over `design_tokens/horizon/` under the names
   `morning.tokens.json`, `evening.tokens.json`, `high-contrast-white.tokens.json`,
   `high-contrast-black.tokens.json`. Never reformat them: they are kept as exported.

Then run the tests and release; consumers pick the change up by moving their pin to the new tag.

## Licences

- The code is MIT ([LICENSE](LICENSE)); the package metadata says `MIT AND CC-BY-4.0` because the wheel carries
  the token files too.
- The token files are SAP's, from the Figma Community file "SAP Fiori for Web UI Kit", licensed under
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); see [NOTICE](NOTICE).
