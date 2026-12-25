## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `GetPedDrunkLevel(entity)->int`.
Previous binding: `N_0xbc408ba01ca9b0aa(entity)->int`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** PED 0x4BCC540 Reads +8 on object at +1340 shared with setter.
**Sources:** ViceHook 0x4BCC540 / rage.tools PED/_GetPedDrunkLevel.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
