## VEHICLE static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `IsVehicleKeyLocked(entity)->bool`.
Previous binding: `N_0x4ed3fb8c7eaa94af(entity)->bool`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** TASK 0x4A96D60 5E8B2C0 reads component 12 flags 12 or 13. Paired with vehicle lock flag setters. Original namespace disputed.
**Sources:** ViceHook 0x4A96D60 / rage.tools VEHICLE/_VehicleIsKeyLocked.md / static review.

**Limitations:** Descriptive label. Runtime untested. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
