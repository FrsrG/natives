## TASK static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `IsCarryBlockedOrItemInteractionBusy(entity,entity)->bool`.
Previous binding: `N_0x9f46bfabe7e1c7b9(entity,entity)->bool`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** Raw _UNNAMED 0x44C0EF0 4 cells. Build 1.0.2.1 0x44C0EF0 rage.tools _IS_WORLD_ITEM_INTERACTED_BY_PED. LOW: true if the object is carry-blocked (14059ee00, as _GET_IS_CARRIABLE_BLOCKED_FOR_PED) or the ped's item-interaction task 0x162 holds an item/count or flag; moteldrink skips items with it beside _IS_WORLD_ITEM_CARRIED/_BUSY.
**Sources:** ViceHook 1794606036, rage.tools vi-natives a8b3491, lead.

**Limitations:** Descriptive operation only, no inferred gameplay labels. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
