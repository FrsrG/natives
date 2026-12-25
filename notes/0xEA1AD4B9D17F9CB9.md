## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `IsPedStealingAnyVehicle(entity)->bool`.
Previous binding: `N_0xea1ad4b9d17f9cb9(entity)->bool`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** 0x4BF6340 A88AC0 finds entered vehicle then owner or driver test. 12 calls.
**Sources:** ViceHook 0x4BF6340 / rage.tools PED/_IsPedStealingAnyVehicle.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
