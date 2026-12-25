## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `HasPedSupportPhysical(entity,bool)->bool`.
Previous binding: `N_0x10d1fb2efd7ec52e(entity,bool)->bool`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** PED 0x4BD1730 Ground or attached physical +234/+B30. Option checks bounding box for type 2.
**Sources:** ViceHook 0x4BD1730 / rage.tools PED/_IsPedRidingOnEntity.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
