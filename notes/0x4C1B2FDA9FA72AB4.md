## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `RequestPedAllPropsVisibility(entity,bool)->void`.
Previous binding: `N_0x4c1b2fda9fa72ab4(entity,bool)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** _UNNAMED 0x3C119D0 Up to six carried props. Task-held flag +53 and other items via 1BD34A0.
**Sources:** ViceHook 0x3C119D0 / rage.tools PED/_RequestPedAllPropsVisibility.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
