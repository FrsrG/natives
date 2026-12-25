## OBJECT static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.**
Proposed scripting interface `IsPropADoor(entity) -> bool`.
Previous interface `N_0xb462b7d1ccf5fd3e(entity) -> bool`. The native ID is unchanged.

**Evidence from game code (build 1.0.2.1, PE timestamp 1794606036)**

Build 1.0.2.1, 0x3CD4860 -> 5DAD5C0 checks the 16-byte object reference via 133BBD0 then 4F51B50 requires object type and a live door component slot 5 (+50 table), false if object missing. Tests door component, not lock or open state.

**Sources** — ViceHook natives-1794606036.json and rage.tools OBJECT/_IsPropADoor.md blob 53e793104245dd944473376db0e18b10ab3dff53.

**Limitations** — Read-only. The catalogue leaves the namespace unassigned. The OBJECT grouping is provisional. The proposed name is descriptive. Offline checks passed. Gameplay and multiplayer visibility remain untested.
