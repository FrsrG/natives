## TASK static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `TaskTimedVehicleInteraction(entity,entity,bool,float)->void`.
Previous binding: `N_0x5becfeaec355d2c9(entity,entity,bool,float)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** TASK 0x44C9E20 6 input cells. Build 1.0.2.1 0x44C9E20 6/0. Vehicle interaction task 0xd5 sets bit 3 and duration. Ride versus proximity unresolved.
**Sources:** ViceHook NativeDB 1794606036 / rage.tools.

**Limitations:** Descriptive only. No canonical symbol or full client verification. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
