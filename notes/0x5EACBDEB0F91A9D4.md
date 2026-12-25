## VEHICLE static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `SetVehicleRopeGadgetFlag(entity,int,bool)->void`.
Previous binding: `N_0x5eacbdeb0f91a9d4(entity,int,bool)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** _UNNAMED 0x4A813E0 4AB6360 to 24FFDB0 type 3 +B0 byte bit 0..7.
**Sources:** ViceHook 0x4A813E0 / rage.tools VEHICLE/_EnableVehicleGadgetFlag.md / static review.

**Limitations:** Descriptive label. Runtime untested. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
