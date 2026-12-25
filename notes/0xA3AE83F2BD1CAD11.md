## TASK static native review · @FrsrG · 2026-12-25

**Existing binding corrected.** Proposed descriptive scripting binding: `ClearPedTaskTarget(entity)->void`.
Previous binding: `TaskStayInCover(entity)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** Raw TASK 0x44BD400 2 cells. Build 1794606036 0x44BD400 e; ragetools/vi-natives a8b3491 TASK/_ClearPedMoveTarget: component 46 receives default target descriptor (1466E16E8, 40000.0) in no-target branch. Paired 7E9A4699512D1E93 stores the target entity. No cover task is created. Located among ClearPed handlers.
**Sources:** ViceHook 1794606036 / rage.tools a8b3491 / charlie.

**Limitations:** Descriptive reset. Reference confidence low, specific movement or combat side effect not asserted. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
