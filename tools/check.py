#!/usr/bin/env python3
"""Checks the catalog before it is published: every file parses and has what vimp.app/natives reads.

A half-written or broken catalog must never replace a good one, so the sync workflow runs this on the new files
and commits nothing when it fails. Python 3 standard library only.

Usage:
    python3 tools/check.py [catalog-dir]     # default: catalog/
"""
import json
import pathlib
import sys

# Far below today's counts (2054 named, 4775 unnamed): only an empty or cut-off file falls under them.
MIN_NAMED = 1000
MIN_UNNAMED = 1000


def fail(msg: str) -> None:
    raise SystemExit(f"check: {msg}")


def load(path: pathlib.Path):
    if not path.is_file():
        fail(f"{path} is missing")
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as e:
        fail(f"{path} is not valid JSON: {e}")


def main() -> None:
    root = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent / "catalog"

    named = load(root / "natives-named.json")
    if not isinstance(named, dict):
        fail("natives-named.json is not an object")
    for key in ("meta", "namespaces", "cfx", "events", "natives"):
        if key not in named:
            fail(f"natives-named.json has no '{key}'")
    natives = named["natives"]
    if not isinstance(natives, list) or len(natives) < MIN_NAMED:
        fail(f"natives-named.json has {len(natives) if isinstance(natives, list) else 'no'} natives (at least {MIN_NAMED})")
    for n in natives:
        if not isinstance(n, dict) or not n.get("n") or not n.get("id"):
            fail(f"natives-named.json: a native without name or id: {str(n)[:120]}")
    if "attribution" not in named["meta"]:
        fail("natives-named.json lost the NativeDB attribution (meta.attribution, CC BY 4.0)")

    unnamed = load(root / "natives-unnamed.json")
    if not isinstance(unnamed, list) or len(unnamed) < MIN_UNNAMED:
        fail(f"natives-unnamed.json has {len(unnamed) if isinstance(unnamed, list) else 'no'} natives (at least {MIN_UNNAMED})")
    for n in unnamed:
        if not isinstance(n, dict) or not n.get("n") or not n.get("id"):
            fail(f"natives-unnamed.json: a native without name or id: {str(n)[:120]}")

    names = load(root / "natives_vimp_names.json")
    if not isinstance(names, dict) or not isinstance(names.get("natives"), dict):
        fail("natives_vimp_names.json has no 'natives' object")

    guide = root / "NATIVES.md"
    if not guide.is_file() or guide.stat().st_size < 1000:
        fail("NATIVES.md is missing or nearly empty")

    print(f"check: ok: {len(natives)} named, {len(unnamed)} unnamed, {len(named['cfx'])} API functions, "
          f"{len(named['events'])} events, {len(names['natives'])} VI:MP names (game build {named['meta'].get('game_build', '?')})")


if __name__ == "__main__":
    main()
