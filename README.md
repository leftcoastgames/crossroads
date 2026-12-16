# crossroads

The crossroads vault — an Obsidian vault of personal worldbuilding notes
(`lorebook/`, `pages/`, `scans/`, `thumbnails/`) plus the Python tooling
that maintains it (the `scripts/` dir: `auto_link_vault.py`, `extract_lorebook.py`,
`reset_keys.py`, `strip_links.py`).

The vault content is original writing and art by Corey Dunaway. `scans/` is
reserved for the owner's own drawings — nothing scanned from third parties
ships here.

## Layout

- `pages/`, `lorebook/` — the vault prose
- `scans/`, `thumbnails/` — original art (empty today, mine when they land)
- `scripts/` + the root `.py` tools — vault maintenance
- `.obsidian/` — vault config (UI state git-ignored)

## License

- **Vault content**: CC-BY-SA-4.0 — see [`LICENSE`](LICENSE)
- **Tooling code**: GPL-3.0-or-later (see `standards/licenses/` for the
  text; this repo's code is small and ships under the same copyleft family)
