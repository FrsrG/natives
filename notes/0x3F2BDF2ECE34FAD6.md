## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `RefreshPedHeldWeaponObject(entity)->void`.
Previous binding: `N_0x3f2bdf2ece34fad6(entity)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** PED 0x4BC76A0 Held weapon +18 refreshed then current time stored at object +18. Cleaning effect unknown.
**Sources:** ViceHook 0x4BC76A0 / rage.tools PED/_CleanPedWeapon.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
