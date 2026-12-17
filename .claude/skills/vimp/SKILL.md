---
name: vimp
description: Reads a VI:MP or FiveM resource, works out what each GTA VI native it calls does, and opens a pull request to VI-MP/natives with notes for vimp.app/natives. Use when someone runs /vimp <resource> or asks to share what their script found out about natives.
argument-hint: <resource name or folder>
---

# /vimp: share what a resource found out about GTA VI natives

The person running this wrote, or is working on, a resource (a script folder with an `fxmanifest.lua`). They have
learnt things about GTA VI natives along the way: what a native really does, what its arguments mean, what breaks.
This skill turns that into notes on [vimp.app/natives](https://vimp.app/natives), through a pull request to
[VI-MP/natives](https://github.com/VI-MP/natives), so everyone gets it without the script being shared. The VI:MP
team also reads the notes to see which natives change something other players must see, and so need network sync.

Everything you write into the repository and the pull request is in **English**, whatever language the person
speaks to you in. Talk to the person in their language.

## 1. Find the resource

`$ARGUMENTS` is a resource name (`esx_identity`) or a path. A path is used as given. A name is a folder with that
name holding an `fxmanifest.lua` (or `__resource.lua`): look under the current directory, including bracketed
category folders such as `resources/[core]/esx_identity`. If there are several, ask which one. If there is none,
ask for the path. Never upload or paste the resource anywhere.

## 2. List the natives it calls

Run the scanner that sits next to this file:

```
python3 <this skill's folder>/scan.py "<resource folder>"
```

It needs only Python 3. It prints JSON with:

- `natives`: each GTA VI native the resource calls, with its `id` (the native's key everywhere in the catalog), its
  `name`, how sure the catalog is of that name (`catalog`: verified, corroborated, guide, vimp or unnamed), its
  argument and return types, `has_note` (someone already wrote about it) and up to 8 `calls` as `file:line`.
- `vimp_api`: VI:MP / FiveM scripting functions (events, threads, exports). These are not natives: skip them.
- `not_in_gta_vi_catalog`: global calls that look like natives but are not GTA VI natives. Most are the
  resource's own helpers or framework functions. In a FiveM script they are often GTA V natives that do not exist
  in GTA VI under that name: mention those in the pull request (step 6), never write a note for them.

If the scanner cannot run, read the scripts yourself and look the names up on vimp.app/natives.

## 3. Work out what each native does

Read the code around every call, the comments, the config, the README and any notes the person has. For each
native, decide what this resource shows about it that the catalog does not already say. That can be:

- what it does, especially for an unnamed (`N_0x...`) or `guide` native;
- what each argument really is (units, valid values, which entity), and what it returns;
- what has to happen before or after it (load a model first, call it every frame, wait for a fade);
- what goes wrong (crashes, does nothing in freeroam, differs from GTA V or RDR2);
- whether the effect is **local to this player or visible to others** (a ped's appearance, a vehicle's state, an
  object it creates, a sound, the weather). Say it when the code or the person tells you; that is what the VI:MP
  team needs for network sync.

Ask the person once, in one message, what you cannot tell from the code: which natives they tested in game and on
which game build, and anything they found that is not written down. Their answer is the best part of the note.

Rules:

- **Never guess.** Write only what the code, the person or a test shows, and say which one. If nobody knows what a
  native does, do not write a note for it: an empty or invented note is worse than none.
- Skip a native when the resource shows nothing new about it (a plain `PlayerPedId()` adds nothing). The exception:
  a native that changes something other players should see (appearance, a vehicle, an object, the world) always
  gets a note saying so, even when nothing else is new, so the page keeps it and not only the pull request.
- Put the network part in the note too, in plain words: "Changes the ped's face; other players must see it, so it
  needs sync" or "Local only: reads state".
- No whole scripts. Two to six lines showing the call are fine. Never copy secrets, server addresses, tokens or
  personal data from the resource.
- When `has_note` is true, read the current note first
  (`https://raw.githubusercontent.com/VI-MP/natives/main/notes/<id>.md`) and add only what it does not say. If
  something there is wrong, say so in your section and why; do not edit someone else's section.

## 4. Show the person before anything leaves their computer

List the notes you will write, one short paragraph per native, and the list for step 6. Ask whether to open the
pull request. Change what they ask. Do nothing further without their yes.

## 5. Write the notes

You need `git` and the GitHub CLI (`gh`, signed in). If `gh` is missing or not signed in, tell the person how to
install it and sign in (`gh auth login`), or give them the files and the steps of this section to do by hand.

1. Fork and clone: `gh repo fork VI-MP/natives --clone --remote` in a temporary folder (or use their existing clone
   after `git pull`). Make a branch `notes/<resource>`.
2. Commit with the person's GitHub noreply email, never a personal one:
   `git config user.email "<id>+<login>@users.noreply.github.com"` (`gh api user --jq '"\(.id)+\(.login)@users.noreply.github.com"'`).
3. For each native write or extend `notes/<id>.md` (the id exactly as the catalog gives it, `0x` and 16 upper-case
   hex digits). Each contribution is a section:

   ```markdown
   ## <resource> · @<github login> · <YYYY-MM-DD>

   <what was found, in plain English. Say how it is known: tested in game (game build), read in the game's code,
   or seen from how the resource uses it.>
   ```

   There is no other required format: write what fits the native. Append the section at the end of an existing
   note.
4. Run `python3 tools/notes.py` (it rebuilds `notes/index.json`) and `python3 tools/notes.py --check`. Fix what it
   reports.
5. Commit with a Conventional Commit, for example `docs(notes): add findings from esx_identity (3 natives)`.

## 6. Open the pull request

Push the branch to the fork and open a pull request into `VI-MP/natives` `main`
(`gh pr create --repo VI-MP/natives`). The description, in English:

```markdown
Notes from `<resource>` (<one line on what the resource does>).

| Native | Id | Finding | Known from |
|---|---|---|---|
| GetEntitySpeed | 0x5ACC207E04945AEF | Returns m/s, not km/h | tested in game, build 1.0.2.1 |

## Network relevance
Natives whose effect other players should see, so VI:MP has to sync it (or "None found").
- SetPedHeadBlendData (0x...): changes the face; only the local player sees it today.

## Not in the GTA VI catalog
GTA V names the resource calls that GTA VI does not have under that name (or "None").
```

Give the person the pull request link. Tell them a maintainer reviews it, and that the note shows on
vimp.app/natives after it is merged and the site's next deploy.
