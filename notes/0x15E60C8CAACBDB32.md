## VEHICLE static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `IsVehicleDefinitionType5Or14To16(int)->bool`.
Previous binding: `N_0x15e60c8caacbdb32(int)->bool`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** Exact 4A88BF0 forwards DWORD to 18AB5F0; key lookup in table14A922FA0, key +20, valid kind+19==1, reads record info+1C and 18AB6C0 tests code <17 and mask 0x1C020 (5,14,15,16). Missing/zero false. Native id known but previously unnamed; descriptive predicate only, table's gameplay class nouns unverified.
**Sources:** Savior c4ad9ef370553d324df8b350134d608b97b65ece / ViceHook 0x4A88BF0.

**Limitations:** Definition type numbers only. No class names verified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
