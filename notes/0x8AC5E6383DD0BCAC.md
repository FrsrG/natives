## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `RemovePedBlackboardTimer(entity,int)->void`.
Previous binding: `N_0x8ac5e6383dd0bcac(entity,int)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** _UNNAMED 0x4BD4390 Scope 2 list +4304.
**Sources:** ViceHook 0x4BD4390 / rage.tools PED/_RemovePedBlackboardTimer.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
