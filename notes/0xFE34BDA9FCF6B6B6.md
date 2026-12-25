## VEHICLE static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `GetPhysicalHookOfTowTruck(entity,int)->entity`.
Previous binding: `N_0xfe34bda9fcf6b6b6(entity,int)->entity`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** _UNNAMED 0x4A85500 4AAE6D0 to 20611A0 bounded stride 290 +78. Minus one selects first present.
**Sources:** ViceHook 0x4A85500 / rage.tools VEHICLE/_GetPhysicalHookOfTowTruck.md / static review.

**Limitations:** Descriptive label. Runtime untested. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
