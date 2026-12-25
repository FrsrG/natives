## TASK static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `TaskForceShootAtCoordWhileAiming(entity,vector3,int,int,bool)->void`.
Previous binding: `N_0xf3b516b4becdc0b1(entity,vector3,int,int,bool)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** TASK 0x44C59B0 7 input cells. Build 1.0.2.1, handler 0x44C59B0, 7 input and 0 output cells. Packed vector at +0x10, two dwords and a normalized boolean. FUN_1444e7950: coord twin of 0xCE08 (same callees only): finds aiming task 0x152 and retargets it to a coord; storyhubs calls it only while _IS_PED_AIMING; FIRE would sort before TASK_FORCE_MOTION_STATE
**Sources:** ViceHook NativeDB 1794606036 / rage.tools.

**Limitations:** Descriptive only. No canonical symbol or full client verification. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
