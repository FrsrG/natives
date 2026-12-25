## TASK static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `MarkAnimItemUsed(int item,uint owner0,uint owner1,uint owner2,uint owner3)->int; original raw vector alias unchanged`.
Previous binding: `N_0x2ebdaacf261592aa(int,vector3)->int`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** Build 1.0.2.1 PE 1794606036. ViceHook unnamed 3 cells. TASK/_MarkAnimItemUsed.md reports 4 calls and shared owner GUID with animation item selection. 4952DC6 copies full 16 bytes after item DWORD cell. 5820430 obtains item store 1A93990 and passes both to 15C49F0. Lookup and item eligibility gate at 15C4A4D precede expiry write 15C4C0C and complete 16-byte owner copy 15C4C17. Wrapper 4952DDA unconditionally writes 1 regardless of eligibility. Legacy pushVec clears the fourth owner word. Named path passes four script-order uint32 words intact. TASK catalogue animation helper only, no task assignment.
**Sources:** ViceHook 1794606036 / exact handler analysis / vehicle.

**Limitations:** Mutates animation cooldown when eligible. Constant 1 does not confirm an update. No owner creation or ownership assertion. TASK-catalog helper only. No direct script task dispatch. No live invocation. Animation helper in TASK reference. No task dispatch. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
