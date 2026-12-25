## TASK static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `RequestNextPhoneCameraTaskLens(entity)->bool`.
Previous binding: `N_0x6acbd6952cabdc9e(entity)->bool`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** Raw _UNNAMED 0x4C17D60 2 cells. 1.0.2.1 PE 1794606036 0x04C17D60, 2/1. OpenRage 0.2.0 merged and rage.tools a8b3491 MOBILE/_SelectNextCellCamLensForPed.md. Direct task 461, same as E2EB presence test and 63F2 quit mask 1. 0x308FE60 with 1 requests mask 2 at +0x130 if count at +0x25C is at least two. Input 0x6136D07B then rereads 94DE/ED52. Opposite of 024B. Functional TASK grouping, MOBILE reference. Lens and filter descriptive labels use paired script rereads and offsets, not inconsistent early list letters. Request only, no guarantee of immediate change.
**Sources:** ViceHook 1794606036 / rage.tools a8b3491 / bravo.

**Limitations:** Functional TASK grouping, MOBILE reference. Lens and filter descriptive labels use paired script rereads and offsets, not inconsistent early list letters. Request only, no guarantee of immediate change. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
