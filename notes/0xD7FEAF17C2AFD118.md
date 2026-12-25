## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `AddPedDrunkness(entity,float,float)->void`.
Previous binding: `N_0xd7feaf17c2afd118(entity,float,float)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** _UNNAMED 0x4BC6410 Value index 10 immediate or timed list up to eight entries. Duration units unknown.
**Sources:** ViceHook 0x4BC6410 / rage.tools PED/_AddPedDrunkness.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
