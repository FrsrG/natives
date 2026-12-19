#!/usr/bin/env python3
"""Lists the GTA VI natives a resource calls, for the /vimp skill.

Reads every .lua, .js, .ts and .cs file under a resource folder and matches what it calls against the VI:MP
catalog (vimp.app/natives): PascalCase names (GetEntityCoords), N_0x<hash> names and Citizen.InvokeNative(0x...).
Prints JSON: each native with its id, name, how sure the catalog is of the name, whether it already has a note, and
where the resource calls it; then the VI:MP scripting functions it uses, and the calls that look like natives but are
not in the GTA VI catalog (often GTA V names from a FiveM script). Python 3 standard library only.

Usage:
    python3 scan.py <resource-folder> [--catalog <VI-MP/natives clone>]

Without --catalog it uses the clone it sits in when there is one, else it downloads the catalog from GitHub.
"""
import json
import pathlib
import re
import sys
import urllib.request

RAW = "https://raw.githubusercontent.com/VI-MP/natives/main/"
EXTS = {".lua", ".js", ".mjs", ".ts", ".cs"}
# html/, ui/, web/ and nui/ hold NUI pages: browser code, not game scripts.
SKIP_DIRS = {"node_modules", ".git", "dist", "build", "bin", "obj", "html", "ui", "web", "nui"}
# A global call: not a method (obj:Name( or obj.Name(), except the API. and Citizen. prefixes natives can have.
CALL = re.compile(r"(?:(?<![.:\w])|(?<=API\.)|(?<=Citizen\.))([A-Z][A-Za-z0-9_]{2,})\s*\(")
COMMENT = re.compile(r"^\s*(--|//|\*|/\*)")
UNNAMED = re.compile(r"\bN_(0x[0-9A-Fa-f]{16})\b")
INVOKE = re.compile(r"InvokeNative\s*\(\s*(0x[0-9A-Fa-f]{1,16})")
DEFINED = re.compile(r"(?:function\s+(?:[\w.:]+[.:])?([A-Za-z_]\w*)\s*\(|\b([A-Za-z_]\w*)\s*=\s*function\b|"
                     r"\bfunction\s+([A-Za-z_]\w*)\s*\(|\b(?:const|let|var)\s+([A-Za-z_]\w*)\s*=)")
# Lua/JS/C# words that start with a capital and are never natives.
NOT_NATIVES = {"Citizen", "Wait", "CreateThread", "SetTimeout", "Promise", "Object", "Array", "String", "Number",
               "Math", "JSON", "Date", "Error", "Map", "Set", "Vector3", "Config", "Locale", "Debug", "Console"}


def load_text(local: pathlib.Path | None, rel: str) -> str | None:
    if local is not None and (local / rel).is_file():
        return (local / rel).read_text(encoding="utf-8")
    try:
        with urllib.request.urlopen(RAW + rel, timeout=60) as r:
            return r.read().decode("utf-8")
    except Exception as e:  # notes/index.json does not exist before the first note
        print(f"note: could not read {rel}: {e}", file=sys.stderr)
        return None


def main() -> None:
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        raise SystemExit(__doc__)
    folder = pathlib.Path(args[0]).resolve()
    if not folder.is_dir():
        raise SystemExit(f"scan: {folder} is not a folder")
    local = None
    if "--catalog" in args:
        local = pathlib.Path(args[args.index("--catalog") + 1]).resolve()
    else:
        here = pathlib.Path(__file__).resolve().parents[3]
        if (here / "catalog" / "natives-named.json").is_file():
            local = here

    named = json.loads(load_text(local, "catalog/natives-named.json") or "{}")
    unnamed = json.loads(load_text(local, "catalog/natives-unnamed.json") or "[]")
    if not named.get("natives"):
        raise SystemExit("scan: could not read the catalog")
    notes = json.loads(load_text(local, "notes/index.json") or "{}")

    by_name, by_id = {}, {}
    for n in named["natives"]:
        rec = {"id": n["id"].upper().replace("0X", "0x"), "name": n["n"], "game_name": n.get("g"),
               "catalog": n.get("c", "guide"), "namespace": n.get("ns"), "args": n.get("p"), "returns": n.get("r")}
        by_name[n["n"]] = rec
        by_id[rec["id"]] = rec
    for n in unnamed:
        rec = {"id": n["id"].upper().replace("0X", "0x"), "name": n["n"], "game_name": None, "catalog": "unnamed",
               "namespace": n.get("ns"), "args": n.get("p"), "returns": n.get("r")}
        by_id[rec["id"]] = rec
    cfx = {c.get("n") or c.get("name") for c in named.get("cfx", []) if isinstance(c, dict)}

    files = [p for p in folder.rglob("*") if p.suffix.lower() in EXTS and p.is_file()
             and not any(part in SKIP_DIRS for part in p.relative_to(folder).parts)]
    texts = {p: p.read_text(encoding="utf-8", errors="replace") for p in files}
    defined = set()
    for t in texts.values():
        for m in DEFINED.finditer(t):
            defined.update(g for g in m.groups() if g)

    found, api, unknown = {}, {}, {}

    def add(table, key, rec, p, line):
        e = table.setdefault(key, dict(rec, calls=[]))
        if len(e["calls"]) < 8:
            e["calls"].append(f"{p.relative_to(folder).as_posix()}:{line}")

    for p, t in texts.items():
        for i, line in enumerate(t.splitlines(), 1):
            if COMMENT.match(line):
                continue
            for m in UNNAMED.finditer(line):
                hid = "0x" + m.group(1)[2:].upper()
                add(found, hid, by_id.get(hid, {"id": hid, "name": "N_" + hid, "catalog": "not-in-catalog"}), p, i)
            for m in INVOKE.finditer(line):
                hid = "0x" + m.group(1)[2:].upper().rjust(16, "0")
                add(found, hid, by_id.get(hid, {"id": hid, "name": None, "catalog": "not-in-catalog"}), p, i)
            for m in CALL.finditer(line):
                name = m.group(1)
                if name in by_name:
                    add(found, by_name[name]["id"], by_name[name], p, i)
                elif name in cfx:
                    add(api, name, {"name": name}, p, i)
                elif name not in defined and name not in NOT_NATIVES and not name.isupper():
                    add(unknown, name, {"name": name}, p, i)

    for hid, e in found.items():
        e["has_note"] = hid in notes
    out = {
        "resource": folder.name,
        "files_scanned": len(files),
        "natives": sorted(found.values(), key=lambda e: (e.get("namespace") or "", e.get("name") or e["id"])),
        "vimp_api": sorted(api.values(), key=lambda e: e["name"]),
        "not_in_gta_vi_catalog": sorted(unknown.values(), key=lambda e: e["name"]),
    }
    json.dump(out, sys.stdout, indent=1, ensure_ascii=False)
    print()


if __name__ == "__main__":
    main()
