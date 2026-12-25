## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `IsSportsPedActive(entity,bool,bool)->bool`.
Previous binding: `N_0x9f0e5aaac37ec2b4(entity,bool,bool)->bool`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** _UNNAMED 0x44C0AF0 Sports component +10 bit zero with optional bit 15 and +370 bit 2 tests.
**Sources:** ViceHook 0x44C0AF0 / rage.tools PED/_IsSportsPedActive.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
