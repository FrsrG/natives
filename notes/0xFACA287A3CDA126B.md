## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `SetPedMaxInjuryLevel(entity,int)->void`.
Previous binding: `N_0xfaca287a3cda126b(entity,int)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** PED 0x4BD98B0 Injury +B0 bounded by +B4. Inverted level ordering. Selector range 0..6.
**Sources:** ViceHook 0x4BD98B0 / rage.tools PED/_SetPedMaxInjuryLevel.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
