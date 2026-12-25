## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `GetPositionInFrontOfPed(entity,float)->vector3`.
Previous binding: `N_0xef631c3eeea7fb66(entity,float)->vector3`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** PED 0x4BCE310 21451C0 bone 8133DE19 or root plus normalized horizontal forward times distance. Returns 16B vector.
**Sources:** ViceHook 0x4BCE310 / rage.tools PED/_GetPositionInFrontOfPed.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
