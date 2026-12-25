## VEHICLE static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `IsVehicleTreatedAsMission(entity)->bool`.
Previous binding: `N_0x12aa8dacc19c47dc(entity)->bool`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** _UNNAMED 0x44C0D80 14A94FDB1, archetype flags or population type 7 or 8 including replay.
**Sources:** ViceHook 0x44C0D80 / rage.tools VEHICLE/_IsVehicleTreatedAsMission.md / static review.

**Limitations:** Descriptive label. Runtime untested. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
