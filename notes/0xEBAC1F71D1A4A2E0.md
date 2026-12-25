## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `SetPedKnockoutThreshold(entity,int)->void`.
Previous binding: `N_0xebac1f71d1a4a2e0(entity,int)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** PED 0x4BD9660 4BE0D30 stores injury config +120. Observed one after knockout task. Restricted 0..2000.
**Sources:** ViceHook 0x4BD9660 / rage.tools PED/_SetPedKnockoutThreshold.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
