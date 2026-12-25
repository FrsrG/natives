## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `GetPointForPedItemInteraction(entity,bool)->bool,float,float,float`.
Previous binding: `N_0xec17ee9cc45cd0f3(entity,any,bool)->bool`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** PED 0x4BCE2A0 4BCE2A0 passes output +10 and bool +18. 4BE9210 task lookup via 4F3E9A0. Successful branch 4BE92C0 writes 16 aligned bytes. Option meaning unknown.
**Sources:** ViceHook 0x4BCE2A0 / rage.tools PED/_GetPointForPedItemInteraction.md / static review.

**Limitations:** Reads the current interaction point. Missing results return false and zero coordinates. Raw name retained. Caller pointers rejected. Live behavior unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
