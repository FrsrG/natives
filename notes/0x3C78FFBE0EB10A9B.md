## VEHICLE static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.**
Proposed scripting interface `IsVehicleAttachmentByteA0Nonzero(entity) -> bool`.
Previous interface `N_0x3c78ffbe0eb10a9b(entity) -> bool`. The original native ID and legacy route are preserved.

**Evidence from game code (build 1.0.2.1, PE timestamp 1794606036)**

Build 1.0.2.1 PE 1794606036. 4A89EC0 -> 4AA7AA0 validates CVehicle via D35050, then 4DC3FC0 returns byte +A0 from attachment component 4DC3FE0 or zero on absence. The existing bool ABI tests the whole low byte. Independent 4AA87D0 -> 526C780 and 4E72CF0 use that same component to compare parent +40 against a vehicle when +190 is set. 52EFD70 also checks parent +40 separately. Reference VEHICLE/_IsVehicleCapsized.md provided the lead but actual boat capsize checks 4EFD1D0 +30 instead. No capsize, parent presence or specific attachment state asserted. Offline only.

**Sources** — Exact-build ViceHook / Native Finder registration, bounded static handler analysis and community reference where identified above.

**Limitations** — Proposed name is descriptive. Offline checks passed on the submitted framework base. Complete gameplay and multiplayer behavior not established by these static findings.
