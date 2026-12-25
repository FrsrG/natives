## TASK static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `TaskSharkAttackPed(entity,entity,bool,float)->void`.
Previous binding: `N_0x590a808ddabeee4a(entity,entity,bool,float)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** TASK 0x44C81F0 6 input cells. Build 1.0.2.1, handler 0x44C81F0, 6 input and 0 output cells.  0x044C81F0->0x044de860: ScriptTaskTypes[0xae] (0x5FA1DD74=SCRIPT_TASK_SHARK_ATTACK); sends shark ped at resolved targetPed (boatdisaster.cs, drugplaneaftermath.cs) with bool+float; sits directly before TASK_SHARK_CIRCLE_COORD.
**Sources:** ViceHook NativeDB 1794606036 / rage.tools.

**Limitations:** Descriptive only. No canonical symbol or full client verification. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
