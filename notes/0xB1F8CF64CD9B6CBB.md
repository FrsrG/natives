## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `ResetPedPerceptionSubprofile160(entity)->void`.
Previous binding: `N_0xb1f8cf64cd9b6cbb(entity)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** PED 0x4BD4EA0 Clears component 40 slot +160 then 136B860 rebuilds component B.
**Sources:** ViceHook 0x4BD4EA0 / rage.tools PED/_ResetPedInvestigationProfile.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
