## VEHICLE static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `SetVehicleDestructionMode(entity,bool)->void`.
Previous binding: `N_0x0ef09c0bce05c4ad(entity,bool)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** VEHICLE 0x4A929E0 4A9E300 4DB7A10 settings +298,+279,+281,+282 and deformation +284. Part damage callback.
**Sources:** ViceHook 0x4A929E0 / rage.tools VEHICLE/_SetVehicleDestructionMode.md / static review.

**Limitations:** Descriptive label. Runtime untested. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
