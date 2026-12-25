## VEHICLE static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `IsVehicleAnyTyreBurst(entity)->bool`.
Previous binding: `N_0xf6eea69d3c3fc26a(entity)->bool`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** VEHICLE 0x4A89CD0 Type below 9 checks wheel component 515D910 list +94/+98, bit 38 at +1190.
**Sources:** ViceHook 0x4A89CD0 / rage.tools VEHICLE/_IsVehicleAnyTyreBurst.md / static review.

**Limitations:** Descriptive label. Runtime untested. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
