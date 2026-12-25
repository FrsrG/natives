## TASK static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `RefreshNearbyPedPlayerInteractionTask(entity)->void`.
Previous binding: `N_0xd8d8f1ce7e5bc02b(entity)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** Raw PLAYER 0x4504830 2 cells. Build 1.0.2.1 PE 1794606036 0x4504830 (2 cells). rage.tools a8b3491 PED/_QueuePedPlayerProximityRefresh.md. Within 200 m of local player calls 0x284EB40 on both then sets interaction task +0x5D0 to state 35 on either, via helper shared with TASK HandoverItemToPed. PED/_SetInteractionItemForPed independently describes that lookup as task 13, matching TASK/_RequestTaskInteractionStateTransition. One call after persistent character creation. Functional grouping. Source PED, raw PLAYER. No assumption about meaning of state 35 or full handover behavior.
**Sources:** ViceHook 1794606036 / rage.tools a8b3491 / bravo.

**Limitations:** Functional grouping. Source PED, raw PLAYER. No assumption about meaning of state 35 or full handover behavior. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
