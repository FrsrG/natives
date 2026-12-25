## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.**
Proposed scripting interface `AddPedBuddyReference(entity, entity) -> void`.
Previous interface `N_0xcb3636bcc4f7aac1(ee)->void preserved`. The original native ID and legacy route are preserved.

**Evidence from game code (build 1.0.2.1, PE timestamp 1794606036)**

Build 1.0.2.1 PE 1794606036. rage.tools PED/_BuddyAddPed.md and _BuddyRemovePed.md. Both refs resolve via 526E340; first ped component 07BA8D0, slots +6A4 bounded by +6C4. No group join/leave. Requires two distinct caller-owned local mission peds. Offline only. 4BC6FA0 to 4BEF330 then 39A7EC0. Writes only the first free or stale reference at +6A4 on ped one, filled from ped two at 39A7F43. Full list does nothing. Duplicate adds possible. 4BC6FA0 ->4BEF330 ->39A7EC0 free or stale slot +6A4, duplicates possible, full skips. Both distinct resource-owned mission peds. No group change.

**Sources** — Exact-build ViceHook / Native Finder registration, bounded static handler analysis and community reference where identified above.

**Limitations** — Proposed name is descriptive. Offline checks passed on the submitted framework base. Complete gameplay and multiplayer behavior not established by these static findings.
