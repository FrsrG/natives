## VEHICLE static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `SetDetailedStoredVehicleState(int,bool)->bool`.
Previous binding: `N_0xbedbdbfd91a69e2e(int,bool)->bool`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** _UNNAMED 0x4A8EE90 4AA2C60 to 24EF720 or 24EF6E0 rejects enable at 50. Success does not guarantee id found.
**Sources:** ViceHook 0x4A8EE90 / rage.tools VEHICLE/_SetDetailedStoredVehicleState.md / static review.

**Limitations:** Descriptive label. Runtime untested. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
