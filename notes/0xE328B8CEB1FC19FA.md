## VEHICLE static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `SetVehiclePartMaxDamage(entity,int,float)->void`.
Previous binding: `N_0xe328b8ceb1fc19fa(entity,int,float)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** _UNNAMED 0x2B795A0 2B79710 override. Definition default removes override through 2B79830.
**Sources:** ViceHook 0x2B795A0 / rage.tools VEHICLE/_SetVehiclePartMaxDamage.md / static review.

**Limitations:** Descriptive label. Runtime untested. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
