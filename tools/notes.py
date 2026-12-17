#!/usr/bin/env python3
"""Builds notes/index.json from the notes in notes/, and checks them.

A note is what someone found out about one native, in plain English: notes/0x<16 hex digits, upper case>.md, named by
the native's id in catalog/. vimp.app/natives reads notes/index.json ({"0x...": "markdown"}), so a pull request that
adds or changes a note runs this and commits the index with it. Python 3 standard library only.

Usage:
    python3 tools/notes.py            # rebuilds notes/index.json
    python3 tools/notes.py --check    # fails when a note is broken or notes/index.json is out of date (CI)
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
NOTES = ROOT / "notes"
INDEX = NOTES / "index.json"
NAME = re.compile(r"^0x[0-9A-F]{16}\.md$")
MAX_BYTES = 20_000  # a note explains a native; whole scripts do not belong in it


def fail(msg: str) -> None:
    raise SystemExit(f"notes: {msg}")


def catalog_ids() -> set[str]:
    named = json.loads((ROOT / "catalog" / "natives-named.json").read_text(encoding="utf-8"))
    unnamed = json.loads((ROOT / "catalog" / "natives-unnamed.json").read_text(encoding="utf-8"))
    return {n["id"].upper().replace("0X", "0x") for n in named["natives"] + unnamed}


def build() -> str:
    ids = catalog_ids()
    notes = {}
    for p in sorted(NOTES.iterdir()):
        if p.name in ("README.md", "index.json") or p.is_dir():
            continue
        if not NAME.match(p.name):
            fail(f"{p.name}: a note is named 0x<16 hex digits, upper case>.md, by the native's id")
        hid = p.name[:-3]
        if hid not in ids:
            fail(f"{p.name}: {hid} is not in catalog/ (check the id on vimp.app/natives)")
        raw = p.read_bytes()
        if len(raw) > MAX_BYTES:
            fail(f"{p.name}: {len(raw)} bytes; a note is at most {MAX_BYTES}")
        try:
            text = raw.decode("utf-8").strip()
        except UnicodeDecodeError:
            fail(f"{p.name}: not UTF-8")
        if len(text) < 20:
            fail(f"{p.name}: empty, or too short to say anything")
        notes[hid] = text + "\n"
    return json.dumps(notes, indent=1, ensure_ascii=False, sort_keys=True) + "\n"


def main() -> None:
    out = build()
    if "--check" in sys.argv[1:]:
        old = INDEX.read_text(encoding="utf-8") if INDEX.is_file() else ""
        if old != out:
            fail("notes/index.json is out of date: run python3 tools/notes.py and commit it")
        print(f"notes: ok: {len(json.loads(out))} notes")
        return
    INDEX.write_text(out, encoding="utf-8", newline="\n")
    print(f"notes: wrote notes/index.json ({len(json.loads(out))} notes)")


if __name__ == "__main__":
    main()
