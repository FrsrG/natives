## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `GetPedCurrentSpeed(entity)->float`.
Previous binding: `N_0x239ba7ae13bf1bfb(entity)->float`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** PED 0x4BCC2D0 Reads +144 near transform data. Scripts compare with 3 before speech and facing checks. Units unknown.
**Sources:** ViceHook 0x4BCC2D0 / rage.tools PED/_GetPedCurrentSpeed.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
