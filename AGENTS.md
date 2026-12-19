# AGENTS.md

Rules for AI coding agents in VI-MP/natives.

- Everything in this repository is in English. Commits follow Conventional Commits (`docs(notes): ...`,
  `chore(catalog): ...`) and use a GitHub noreply email.
- Never edit `catalog/` by hand: the Sync workflow copies it from VI-MP/VI-MP every hour (see README).
- Notes about natives go in `notes/<id>.md` (see `notes/README.md`). To turn what a resource found out into notes and
  a pull request, follow `.claude/skills/vimp/SKILL.md`, the `/vimp` skill. Never guess what a native does: write only
  what a test, the game's code or a script shows, and say which.
- After changing `notes/`, run `python3 tools/notes.py` and commit `notes/index.json`. Pull requests run
  `python3 tools/check.py` and `python3 tools/notes.py --check`.
