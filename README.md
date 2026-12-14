# VI:MP natives

The catalog of GTA VI natives (names, hashes, arguments, return types) and of VI:MP's scripting API, as JSON anyone
can read: what [vimp.app/natives](https://vimp.app/natives) shows. For anyone writing VI:MP scripts, even without
touching the mod: a reference like FiveM's natives reference.

## What is here

| File | What it is |
|---|---|
| [`catalog/natives-named.json`](catalog/natives-named.json) | Every named native, VI:MP's scripting functions (`cfx`), its built-in events, and a count per namespace. |
| [`catalog/natives-unnamed.json`](catalog/natives-unnamed.json) | The natives the game has no name for yet, as `N_0x<hash>`. |
| [`catalog/NATIVES.md`](catalog/NATIVES.md) | The guide: how scripts call natives, and what each confidence badge means. |
| [`catalog/natives_vimp_names.json`](catalog/natives_vimp_names.json) | Names VI:MP found itself for natives the NativeDB leaves unnamed, each with how it was found. |
| [`tools/check.py`](tools/check.py) | Checks a catalog before it is published. |

To read them from code or a page, use the raw files (GitHub allows other sites to fetch them):

```
https://raw.githubusercontent.com/VI-MP/natives/main/catalog/natives-named.json
https://raw.githubusercontent.com/VI-MP/natives/main/catalog/natives-unnamed.json
```

`natives-named.json` is `{meta, namespaces, cfx, events, natives}`; each native is
`{"n": FiveM-style name, "g": game name, "id": "0x<hash>", "ns": namespace, "r": return type, "p": [argument types]}`,
and the unnamed ones are the same without `g`. `meta` has the game build, the counts and the attribution.

## Where it comes from

The main repo, [VI-MP/VI-MP](https://github.com/VI-MP/VI-MP), still generates the catalog
(`tools/gen_docs_catalog.py`), because `vimp.asi` is built from the same data (`client/natives_fivem.inc`). The
[Sync](.github/workflows/sync.yml) workflow copies it here every hour from the main repo's `develop` branch, and
only when the new files pass `tools/check.py`. So:

- a new native name, a fix or a new script function goes into the main repo (`tools/natives_vimp_names.json`,
  `tools/vimp_api_docs.json`), then `tools/gen_docs_catalog.py` is run there;
- it reaches this repo within the hour (or at once: Actions > Sync > Run workflow), and vimp.app/natives with the
  site's next deploy.

Do not edit `catalog/` here by hand: the next sync would undo it.

## Licence

The GTA VI NativeDB is ScriptHook VI's ([modpapi/scripthook-vi](https://github.com/modpapi/scripthook-vi)),
CC BY 4.0, via [ViceHook](https://github.com/VI-MP/hook); `meta.attribution` in `natives-named.json` says so, and
must stay. VI:MP's scripting layer, its names and its docs are GPL-3.0-or-later, like the main repo.
