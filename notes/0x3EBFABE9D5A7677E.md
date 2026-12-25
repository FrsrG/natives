## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `GetPedSweat(entity)->float`.
Previous binding: `N_0x3ebfabe9d5a7677e(entity)->float`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** PED 0x4BCD940 Savior 004-007 4BCD940 resolves ped via 526E340, calls 2145420 which null-checks ped and wetness component 4E726B0, reads float +374 at 2145443, returns 0 if unavailable. Reference pairs field with SET_PED_SWEAT. Read-only float, no pointer, no live game verification.
**Sources:** ViceHook 0x4BCD940 / rage.tools PED/_GetPedSweat.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
