## VEHICLE static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `IsRouteVehicleGoingWrongWay(entity)->bool,bool,bool`.
Previous binding: `N_0xd8bac4ede0891d4c(entity,any,any)->bool`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** _UNNAMED 0x4A895F0 4AA7DC0 and 2E49940 negative route dot and reverse test. Speed squared above .25 when wrong way. Two output bytes.
**Sources:** ViceHook 0x4A895F0 / rage.tools VEHICLE/_IsRouteVehicleGoingWrongWay.md / static review.

**Limitations:** Raw name retained. Safe arguments required. No addresses accepted. Runtime untested. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
