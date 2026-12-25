## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `SetPedMotionMode(entity,int,bool)->void`.
Previous binding: `N_0xd1e1c64df6dea04f(entity,int,bool)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** PED 0x4BDA0C0 4BE0420 to A00F00. Modes 1 and 2 set targeting bit, zero restores. Range 0..4. Boolean opaque.
**Sources:** ViceHook 0x4BDA0C0 / rage.tools PED/_SetPedModeType.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
