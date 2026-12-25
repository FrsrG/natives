## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `ResetAllPedPropsVisibility(entity)->void`.
Previous binding: `N_0xcafc7cebdd4becf4(entity)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** _UNNAMED 0x3C11BD0 3C29040 clears requester only.
**Sources:** ViceHook 0x3C11BD0 / rage.tools PED/_ResetAllPedPropsVisibility.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
