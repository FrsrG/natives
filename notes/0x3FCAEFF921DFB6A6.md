## TASK static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `GetVehicleWaypointTargetScalar(entity)->float`.
Previous binding: `N_0x3fcaeff921dfb6a6(entity)->float`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** Raw _UNNAMED 0x4A82E00 2 cells. Build 1.0.2.1 0x4A82E00 _UNNAMED, _GetDistanceToVehicleWaypointTarget.md. Shared helper with TASK GET_VEHICLE_WAYPOINT_TARGET_POINT at 4A873E0 returns float +0x1604 or -1. Script threshold checks at 8 and 70. Units unknown.
**Sources:** ViceHook 1794606036, rage.tools vi-natives a8b3491, alpha.

**Limitations:** No runtime verification. Descriptive only. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
