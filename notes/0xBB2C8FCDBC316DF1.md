## VEHICLE static native review · @FrsrG · 2026-12-25

**Existing binding corrected.** Proposed descriptive scripting binding: `GetEntryPointPosition(entity,entity,int)->vector3`.
Previous binding: `N_0xbb2c8fcdbc316df1(entity,entity,int)->entity`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** _UNNAMED 0x4BF41B0 4C08610 maps seat via 566F90 and 50E1790. 16A25D0 writes position. Zero fallback. Eleven navmesh uses.
**Sources:** ViceHook 0x4BF41B0 / rage.tools VEHICLE/_GetEntryPointPosition.md / static review.

**Limitations:** Named variant returns position. Legacy raw entity row remains for compatibility and must not be used for coordinates. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
