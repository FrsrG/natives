## VEHICLE static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `SetVehiclePartGroupDamage(entity,uint,float,bool,bool,entity,int)->void`.
Previous binding: `N_0xae3c5dd8d5a27ca5(entity,uint,float,bool,bool,entity,int)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** _UNNAMED 0x2B79510 2B79510 loads group +10, damage +18, two bools +20/+28, source +30, weapon +40. 5B3B140 damage component 5049640. Script readback 93C629215C54A852. No extra float.
**Sources:** ViceHook 0x2B79510 / rage.tools VEHICLE/_SetVehiclePartGroupDamage.md / static review.

**Limitations:** Descriptive label. Runtime untested. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
