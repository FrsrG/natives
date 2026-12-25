## VEHICLE static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `ClearParkedVehicleDensityMultiplier()->void`.
Previous binding: `N_0xeddcdddd92a5c845()->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** _UNNAMED 0x4A7FB90 Restores D24 to one.
**Sources:** ViceHook 0x4A7FB90 / rage.tools VEHICLE/_ClearParkedVehicleDensityMultiplier.md / static review.

**Limitations:** Descriptive label. Runtime untested. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
