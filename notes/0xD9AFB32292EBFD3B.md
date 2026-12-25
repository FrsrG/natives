## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `IsPedInDownedMotionState(entity)->bool`.
Previous binding: `N_0xd9afb32292ebfd3b(entity)->bool`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** PED 0x4BCF0D0 4BE8760 motion +16C negative or +16F0 CB033DBF. Composite predicate only.
**Sources:** ViceHook 0x4BCF0D0 / rage.tools PED/_InDownedMotionState.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
