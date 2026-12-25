## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `RescalePedLimbHealth(entity)->void`.
Previous binding: `N_0x2dba2fffbc28d8d8(entity)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** PED 0x4BD4F10 4BE4400 rescales per-part entries. No instant healing claim.
**Sources:** ViceHook 0x4BD4F10 / rage.tools PED/_ResetPedLimbHealth.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
