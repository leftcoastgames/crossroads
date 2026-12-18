# Contributing to crossroads

The fleet contributor guide lives in the standards repo and applies here
unchanged:
[standards/templates/CONTRIBUTING.md](https://github.com/leftcoastgames/standards/blob/main/templates/CONTRIBUTING.md).

Short version: crossroads sits in **archive mode** — read-only plus
housekeeping; content changes need the human's go. Ride a feature
branch, use conventional commits, no secrets.

Repo specifics:

- **Class**: docs-only — no build, no tests; the gate is the leak scan
  and the conformance check (CI).
- **Content**: plain markdown under `pages/`, `lorebook/`, `scans/`,
  `thumbnails/`; the Python tools in `scripts/` maintain it.
- **Licensing**: content CC-BY-SA-4.0, tooling GPL-3.0-or-later.