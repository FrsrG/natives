## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `SetPedDownedDuration(entity,float)->void`.
Previous binding: `N_0xbf02ddda499addb5(entity,float)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** PED 0x4BD66E0 Injury component +4D4. Observed -1,3,8,10 around incapacitation. Duration interpretation inferred.
**Sources:** ViceHook 0x4BD66E0 / rage.tools PED/_SetDownedDuration.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
