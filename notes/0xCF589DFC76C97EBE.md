## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `ClearPedMeleeReactionFlag(entity,int)->void`.
Previous binding: `N_0xcf589dfc76c97ebe(entity,int)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** PED 0x4BC8110 Clears bit in 64 bit set +628. Observed index 18. Selector range 0..63.
**Sources:** ViceHook 0x4BC8110 / rage.tools PED/_ClearPedMeleeResponseFlag.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
