## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `UpdateEntityKnowledgeForPed(entity,entity)->void`.
Previous binding: `N_0xcfad082cabf447a9(entity,entity)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** _UNNAMED 0x4BDCB10 4F20050 target registration flags 1,1,1,0 with line-of-sight compute. No visibility guarantee.
**Sources:** ViceHook 0x4BDCB10 / rage.tools PED/_UpdateEntityKnowledgeForPed.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
