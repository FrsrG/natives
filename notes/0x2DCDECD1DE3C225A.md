## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `GetCombatGroupSize(int)->uint`.
Previous binding: `N_0x2dcdecd1de3c225a(int)->uint`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** 0x3CD1070 Reads +E8 count adjacent to +D8 member list on registry 49E40C58. Six calls.
**Sources:** ViceHook 0x3CD1070 / rage.tools PED/_GetCombatGroupSize.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
