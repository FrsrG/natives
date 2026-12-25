## TASK static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `RequestPedPhoneCameraTaskExit(entity)->void`.
Previous binding: `N_0x63f2cfdeda1dc8d3(entity)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** Raw OBJECT 0x4C13070 2 cells. Build 1.0.2.1 0x04C13070 (2/0 cells), ragetools/vi-natives a8b3491 MOBILE/_ExitCellCamForPed.md. Handler 0x4C202B0 finds task 461 through 0xA6C470 and sets bit 0 at +0x130. gamemodes invokes on success of matching E2EB task query. Reference namespace MOBILE. TASK groups direct task operations here.
**Sources:** ViceHook 1794606036 / rage.tools a8b3491 / bravo.

**Limitations:** Exit request only. Raw database OBJECT classification conflicts with task-tree operation. Source MOBILE. TASK is functional grouping only. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
