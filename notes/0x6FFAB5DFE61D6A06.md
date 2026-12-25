## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `SetPedPlayerAlly(entity,bool)->void`.
Previous binding: `N_0x6ffab5dfe61d6a06(entity,bool)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** PED 0x3CD83D0 Perception +4C bit 8. True registers via 3B2C500. Scripts pair with vehicle ally flag. Ally role inferred.
**Sources:** ViceHook 0x3CD83D0 / rage.tools PED/_SetPedPlayerAlly.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
