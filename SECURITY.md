# Security policy

`design-tokens` is a one-person project: the SAP Horizon design tokens and a small package that renders
them for a consumer. Fixes go to `main`, and reach users in the next release.

## Reporting a vulnerability

Please **do not open a public issue** for a security problem.

Report it privately through GitHub instead: go to the repository's
[Security tab](https://github.com/jan-ru/design-tokens/security) and choose
**Report a vulnerability**
([GitHub docs](https://docs.github.com/en/code-security/security-advisories/guidance-on-reporting-and-writing-information-about-vulnerabilities/privately-reporting-a-security-vulnerability)).

Include what you found, where (file, commit or dependency), and how to reproduce it if you can.
This is a spare-time project, so replies are best effort; expect an acknowledgement within about
a week.

## In scope

- Code in this repository (`design_tokens/`, `scripts/`, `tests/`, CI workflows).
- Dependencies pinned in `pyproject.toml` / `uv.lock`, where the problem affects how this
  repository uses them. Problems in a dependency itself belong with that project.
