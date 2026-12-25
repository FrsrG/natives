## VEHICLE static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `SetVehicleNeedsKeys(entity,bool)->void`.
Previous binding: `N_0xe0ef4ffb6a7c23c7(entity,bool)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** VEHICLE 0x4A93EA0 Component 12 bit 13 notify D. Shared with theft predicate. Inferred.
**Sources:** ViceHook 0x4A93EA0 / rage.tools VEHICLE/_SetVehicleNeedsKeys.md / static review.

**Limitations:** Descriptive label. Runtime untested. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
