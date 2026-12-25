## TASK static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `FleeCoordViaAdvanced(entity,vector3,int,vector3,uint64,float,int,entity)->void`.
Previous binding: `N_0x1da56d83e2c2bcff(entity,vector3,int,vector3,any,float,int,entity)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** TASK 0x44C4ED0 12 input cells. Build 1.0.2.1 0x44C4ED0 12/0. Flee task 0x37 via point from coordinates. Adds 0x400 to mask at +0x38.
**Sources:** ViceHook NativeDB 1794606036 / rage.tools.

**Limitations:** Descriptive only. No canonical symbol or full client verification. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
