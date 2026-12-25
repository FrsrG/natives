## VEHICLE static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `OverrideVehiclePetrolTankHealth(entity,float)->void`.
Previous binding: `N_0x3d3efdbc5ef45ae0(entity,float)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** _UNNAMED 0x4A8C410 4AA5A70 vehicle fire +244. Observed 10000. Petrol interpretation inferred.
**Sources:** ViceHook 0x4A8C410 / rage.tools VEHICLE/_OverrideVehiclePetrolTankHealth.md / static review.

**Limitations:** Descriptive label. Runtime untested. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
