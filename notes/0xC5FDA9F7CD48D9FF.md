## VEHICLE static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `GetVehicleFittedMakeItem(entity)->int`.
Previous binding: `N_0xc5fda9f7cd48d9ff(entity)->int`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** VEHICLE 0x4A86720 Savior 001-003 Exact 4A86720 -> 4AABD10 resolves CVehicle and inventory component 4E68150 with null checks; 32EA800 sets filter, 4E68240 search then 32EA830 item +10 DWORD; missing 0. Reference 49 calls compare item hash. Raw int return retained.
**Sources:** ViceHook 0x4A86720 / rage.tools VEHICLE/_GetVehicleFittedMakeItem.md / static review.

**Limitations:** Descriptive label. Runtime untested. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
