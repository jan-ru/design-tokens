# Workspace: the package configuration, the Python pin, CI and the release workflow

- **Date:** 2026-12-17
- **Status:** in use. Python 3.14 is the floor and what `.python-version` says; CI tests 3.14 and 3.15
- **Decision records:** outside this repository: jan-ru/control-tower ADR-0016 (the feature registry), ADR-0009
  (Scorecard), ADR-0011 (secrets); jan-ru/.github ADR-0002 (the shared actions). The design is jan-ru/finance-tools
  `docs/designs/specs/2213-design-tokens.md`, PR #2214
- **Code:** [`pyproject.toml`](../../pyproject.toml), [`.python-version`](../../.python-version),
  [`uv.lock`](../../uv.lock), [`features.toml`](../../features.toml), [`.gitleaks.toml`](../../.gitleaks.toml),
  [`main.yml`](../../.github/workflows/main.yml), [`release-assets.yml`](../../.github/workflows/release-assets.yml),
  [`report.yml`](../../.github/workflows/report.yml), [`dependabot.yml`](../../.github/dependabot.yml)
- **Related:** [tokens](tokens.md), [textual theme](textual-theme.md), [release metrics](release-metrics.md)

## Goal

One uv-managed package with no runtime dependencies that installs on Python 3.14 and later, whose every pull request
is linted, type-checked, tested and scanned for secrets, and whose every published release gets its metrics and SBOM
attached.

## Decisions

- **No runtime dependencies** (`dependencies = []`): the package reads its own JSON and prints text. The dev group
  holds deptry 0.25.1 (pinned), jsonschema, pytest, pytest-cov, PyYAML (to read the workflows in tests), ruff and ty.
- **uv and a committed lockfile.** CI and the release jobs install with `--locked` (`--frozen` for the SBOM).
- **Python 3.14 or later**: `requires-python = ">=3.14"`, ruff's `target-version = "py314"`, classifiers for 3.14 and
  3.15, and a CI matrix of both.
- **Job names are the ruleset's contract.** The `main` ruleset (jan-ru/control-tower `github-config`) requires
  `test (3.14)`, `test (3.15)`, `features` and `secrets`; renaming a job unblocks nothing and blocks every PR.
- **Least privilege.** CI's token is read-only; the release workflow grants nothing by default and each job asks for
  what it needs.
- **Shared actions pinned by full commit**: gitleaks and Scorecard from jan-ru/.github, the feature check from
  jan-ru/control-tower.
- **Consumers pin a tag**; nothing is published to an index.

## CI (`main.yml`)

On pushes to `main` and on every pull request: **`test`** (3.14 and 3.15: `uv sync --locked`, `ruff check`,
`ruff format --check`, `ty check`, `deptry .`, `pytest` with every line of `design_tokens` covered), **`features`** (control-tower's released action) and
**`secrets`** (pull requests only: gitleaks over the pull request's commits).

## Releases (`release-assets.yml`)

On a published release, or by hand with a `tag` input: **`scorecard`** and **`metrics`**
([release metrics](release-metrics.md)), and **`sbom`**, a CycloneDX 1.5 file written by
`uv export --frozen --format cyclonedx1.5 --no-dev` from the tag's `uv.lock`.

## Daily report (`report.yml`)

Every day at 05:17 UTC, or by hand, jan-ru/control-tower's shared workflow makes this repository's report on itself: a page
as the run's summary, and a file that goes to the app at `https://report.jrmuller.nl`, behind a login (control-tower
ADR-0050 to ADR-0052). It may read this repository, and uses no secret.

## Dependabot

Weekly, on Mondays, for GitHub Actions and for uv.

## Behaviour

`uv run pytest`. Each statement ends in the tests that prove it, written `path::test` from the repository root.

- The package needs Python 3.14 or later: `tests/test_workflows.py::test_the_package_needs_python_3_14_or_later`
- CI has exactly the jobs the `main` ruleset requires: `tests/test_workflows.py::test_ci_has_the_jobs_the_main_ruleset_requires`
- CI runs ruff, ruff format, ty, deptry and pytest on Python 3.14 and 3.15 with the locked dependencies, and fails when a line of `design_tokens` is not covered: `tests/test_workflows.py::test_ci_runs_ruff_ruff_format_ty_deptry_and_pytest_on_python_3_14_and_3_15_with_the_locked_dependencies`
- CI fails when a tracked file belongs to no feature or a spec cites a test that does not exist: `tests/test_workflows.py::test_ci_checks_that_every_file_belongs_to_a_feature_and_every_citation_exists`
- Every pull request's commits are scanned for secrets: `tests/test_workflows.py::test_every_pull_request_s_commits_are_scanned_for_secrets`
- A published release gets its `metrics.json` and `sbom.cdx.json` attached, and no PDF: `tests/test_workflows.py::test_a_published_release_gets_its_metrics_and_sbom_attached`, `tests/test_workflows.py::test_a_release_has_no_pdf_job`
- The metrics job measures `design_tokens`: `tests/test_workflows.py::test_the_metrics_job_measures_the_design_tokens_package`
- The daily report comes from control-tower's shared workflow, pinned to a commit, daily and by hand, which may only read and ask for a signed token: `tests/test_workflows.py::test_the_daily_report_is_control_tower_s_shared_workflow_which_may_only_read`
