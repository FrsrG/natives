# Notes

What people found out about GTA VI natives while writing their own scripts: what a native really does, what its
arguments mean, what it returns, what goes wrong, and whether other players see the result. vimp.app/natives shows
each note under its native.

- One file per native, named by its id from [`catalog/`](../catalog): `0x<16 hex digits, upper case>.md`.
- Plain English, no fixed format: write what you know. Many natives have no known purpose yet; a note can be short,
  and the next person adds to it as more is found.
- Each contribution starts with a line saying where it comes from, then the text:

  ```markdown
  ## esx_identity · @someone · 2026-12-17

  Clears the screen filter set by ... Tested in game on build 1.0.2.1: ...
  ```

  Add your own section below the others; do not rewrite someone else's. If you found that a section is wrong, say so
  in yours and why.
- Say how you know: tested in game (which game build), read in the game's code, or guessed from how a script uses it.
- No whole scripts: a few lines of code that show how to call the native are enough.

After adding or changing a note, run `python3 tools/notes.py` and commit `notes/index.json` with it. The pull
request check runs `python3 tools/notes.py --check`.

The easiest way to write one is the `/vimp` skill for Claude Code: see the [README](../README.md#contribute-what-you-found).
