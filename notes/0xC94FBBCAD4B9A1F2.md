## VEHICLE static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `ClearAmbientVehicleBehaviourFlag(entity,int)->void`.
Previous binding: `N_0xc94fbbcad4b9a1f2(entity,int)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** _UNNAMED 0x4A7F8C0 Clears +4 and mirror +302C then updates +3078. Index 0..31.
**Sources:** ViceHook 0x4A7F8C0 / rage.tools VEHICLE/_ClearAllowVehicleFlag.md / static review.

**Limitations:** Descriptive label. Runtime untested. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
