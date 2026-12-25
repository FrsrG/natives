## TASK static native review · @FrsrG · 2026-12-25

**Existing binding corrected.** Proposed descriptive scripting binding: `TaskVehicleEntryInteraction(pedHandle,vehicleHandle,mode,bool)->bool; restricted 96B mode2 entity input; modes 1/2; raw alias retained`.
Previous binding: `N_0xf0472bbaaad07d6d(entity,any,int,bool)->bool`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** Exact build 1.0.2.1 handler 0x44C94B0 reads ped, pointer, signed mode and Boolean, then 0x44DA000 resolves the ped and target via 0x5BEE410(record+0x10), requires vehicle type2 and modes 1/2, selecting interaction 9/11. It copies precisely 96 bytes at 0x44DA1AD and calls the same inverse descriptor constructor 0x1FEDFC0 at 0x44DA1DD. That constructor sets mode2 for basic entity reference, independently validated by boot-interaction sibling 0x36B0DA5231CFE40B. Host supplies 96-byte aligned target record with vehicle ref +0x10/+0x18 and mode2 +0x34, remaining optional fields zero, explicit mode 1 or 2 and Boolean. Preserves raw legacy row as typed vehicle handle form, rejects arbitrary pointer/other modes, validates ped authority. Exact behavior of Boolean remains unverified; returns engine success, not completed entry. Live gameplay untested.
**Sources:** ViceHook 1794606036 / rage.tools / Savior.

**Limitations:** Only verified modes 1 and 2; Boolean meaning opaque; no arbitrary pointer. Depends on #23 shared vehicle target record header. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
