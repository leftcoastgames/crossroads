# instructions.md — Agent Rules for crossroads

**mode: archive**

class: docs-only

gates: tests on, map on, comments on, a11y on, credits on

The universal law lives in `AGENTS.md` (the shared standards file this repo
symlinks): boot order, comment law, the gate, the deploy ritual, secret law,
memory duty, working agreements. This file adds this repo's specifics.

## Canon

- The repo's own documents are the canon — see the README for the tour.

## The check verb

The docs gate — the markdown lint and the generated map (the archive
mode keeps everything read-only; the gate verifies, it never writes):

    python3 tools/markdown_lint.py
    python3 tools/docs_map.py --check
    python3 tools/shell_lint.py
    python3 tools/asset_attribution_check.py

CI (`.github/workflows/ci.yml`) runs the same four steps. `tests` is
the lint (naming, links, structure), `a11y` is its alt-text and
heading rules, `map` is the generated `docs/PROJECT_MAP.md`,
`comments` passes vacuously (a docs vault carries no scripts), and
`credits` is the attribution check.

## Repo-specific laws

- Archive lane: read-only + housekeeping. Content changes need a human go.
