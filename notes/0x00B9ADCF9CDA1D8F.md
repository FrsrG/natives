## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `SetPedMeleeOnly(entity,bool)->void`.
Previous binding: `N_0x00b9adcf9cda1d8f(entity,bool)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** PED 0x4BD9D90 4BE0610 toggles melee component +10DA9 bit 2 and dirty flag 10. Observed after melee task.
**Sources:** ViceHook 0x4BD9D90 / rage.tools PED/_SetPedMeleeOnly.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
