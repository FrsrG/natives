## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `CanPedCarryAnotherEntity(entity)->bool`.
Previous binding: `N_0x350ecdb6fa14f4ae(entity)->bool`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** _UNNAMED 0x3C05FA0 3C36410 counts carried entities excluding types 0,2,7,10 and compares against two or four.
**Sources:** ViceHook 0x3C05FA0 / rage.tools PED/_CanPedCarryAnotherEntity.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
