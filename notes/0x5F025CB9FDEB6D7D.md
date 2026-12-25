## VEHICLE static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `GetVehicleInteriorDirtLevel(entity)->float`.
Previous binding: `N_0x5f025cb9fdeb6d7d(entity)->float`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** _UNNAMED 0x4A83710 Layer 2 reads +AC.
**Sources:** ViceHook 0x4A83710 / rage.tools VEHICLE/_GetInteriorDirtLevel.md / static review.

**Limitations:** Descriptive label. Runtime untested. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
