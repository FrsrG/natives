## TASK static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `SetPedItemInteractionFlag45(entity,bool)->bool`.
Previous binding: `N_0x4edcd7c29afbd6f0(entity,bool)->bool`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** Raw _UNNAMED 0x44BDA50 3 cells. Vicehook 1794606036 0x44BDA50 (3 cells), Reference/natives _DISABLE_PED_ITEM_INTERACTION: ped item interaction lookup (shared with DOES_TEXT_BLOCK_EXIST group), sets or clears bit 0x200000000000 at +0x530, returns true if the interaction exists; motelwakeup calls (player,0) near config flag 843 Bit 45 from 0x200000000000. Boolean result reports interaction present.
**Sources:** ViceHook 1794606036, rage.tools vi-natives a8b3491, charlie.

**Limitations:** Disable semantics not established. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
