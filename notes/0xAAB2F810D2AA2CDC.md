## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `SetPedTargetingProfile(entity,uint)->void`.
Previous binding: `N_0xaab2f810d2aa2cdc(entity,uint)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** _UNNAMED 0x3CD8690 Combat +180C.
**Sources:** ViceHook 0x3CD8690 / rage.tools PED/_SetPedTargetingProfile.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
