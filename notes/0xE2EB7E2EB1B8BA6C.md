## TASK static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `IsPedPhoneCameraTaskActive(entity)->bool`.
Previous binding: `N_0xe2eb7e2eb1b8ba6c(entity)->bool`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** Raw OBJECT 0x4C14130 2 cells. Build 1.0.2.1 0x04C14130 (2/1 cells), ragetools/vi-natives a8b3491 MOBILE/_IsCellCamActiveForPed.md. Checks task 461 on ped task tree +0x650. gamemodes calls 63F2 only when true. 63F2 queries the same task before requesting exit. Reference namespace MOBILE. TASK groups direct task operations here.
**Sources:** ViceHook 1794606036 / rage.tools a8b3491 / bravo.

**Limitations:** Task presence does not establish render state. Source MOBILE. TASK is functional grouping only. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
