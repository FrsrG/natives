## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `UnregisterEntityWithPed(entity,entity)->void`.
Previous binding: `N_0xf2bc1abe7fe3e12a(entity,entity)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** _UNNAMED 0x4BDC930 5BF56B0 releases reference +194/+198 and compacts list.
**Sources:** ViceHook 0x4BDC930 / rage.tools PED/_UnregisterEntityWithPed.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
