## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `StopPedScriptedReaction(entity)->void`.
Previous binding: `N_0x16cfd25abcddb94e(entity)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** _UNNAMED 0x4A95980 Clears bit 11, notifies and clears +4C bit 2 shared with start.
**Sources:** ViceHook 0x4A95980 / rage.tools PED/_StopPedScriptedReaction.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
