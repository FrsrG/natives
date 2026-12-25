## VEHICLE static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `DoVehiclePickupRopeFragmentsPassCheck(entity)->bool`.
Previous binding: `N_0x698ddff64bcf35ee(entity)->bool`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** VEHICLE 0x4A8A480 4AA7340 checks gadget via 38663C0 then tests object fragments via 47694D0 child +50 bit0. Empty outer list succeeds at 4AA7498. Does not establish readiness.
**Sources:** ViceHook 0x4A8A480 / rage.tools VEHICLE/_IsVehiclePickUpRopeReady.md / static review.

**Limitations:** Descriptive label. Runtime untested. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
