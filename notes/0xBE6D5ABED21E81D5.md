## TASK static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `GetPedRidingVehicle(entity,bool)->entity`.
Previous binding: `N_0xbe6d5abed21e81d5(entity,bool)->entity`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** Raw TASK 0x44BF380 3 cells. Build 1.0.2.1 0x44BF380 TASK, _GetPedRidingVehicle.md. 44F56F0 checks type 266 field +0x128 with gated component fallback. Scripts pair 715BFA1C508041A0 and compare result to tow truck. Raw entity and bool retained. PED catalog grouping differs from build TASK.
**Sources:** ViceHook 1794606036, rage.tools vi-natives a8b3491, alpha.

**Limitations:** No runtime verification. Descriptive only. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
