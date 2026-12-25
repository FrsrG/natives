## TASK static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `SetAircraftTask511ScalarOverride(entity,float)->void`.
Previous binding: `N_0x1003cb0ef3dbfa1a(entity,float)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** Raw TASK 0x44C32D0 3 cells. Build 1.0.2.1 0x44C32D0 TASK, _SetHeliWaypointPlaybackOverride.md. Subtype 5/6 gate then task 511 float +0x878 write. Reset counterpart 0x559F02CA6A239557 at 44BD0F0 writes -1 to this field. No claim about speed.
**Sources:** ViceHook 1794606036, rage.tools vi-natives a8b3491, alpha.

**Limitations:** No runtime verification. Descriptive only. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
