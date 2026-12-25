## OBJECT static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.**
Proposed scripting interface `HasDoorBreachableFlag(uint64) -> bool`.
Previous interface `N_0xfb6559caaf4bb56b(any) -> bool`. The native ID is unchanged.

**Evidence from game code (build 1.0.2.1, PE timestamp 1794606036)**

Build 1.0.2.1, 0x3CD3A20 -> 3CE1590 tests (+34 & 0x200040) == 0x40. Scripts use in locked-door passability. Breachable label provisional. Missing door returns false. Door ID is a 64-bit key: 0686700 checks empty map and 068686A compares the full QWORD. Preserve signed Lua integer bit patterns.

**Sources** — ViceHook natives-1794606036.json and rage.tools OBJECT/_IsBreachableDoor.md blob 2ce38a60260ba435158da4e4b601ded2749914e6.

**Limitations** — Read-only. The catalogue lists CAM. This review groups the call under OBJECT by behavior. The proposed name is descriptive. Offline checks passed. Gameplay and multiplayer visibility remain untested.
