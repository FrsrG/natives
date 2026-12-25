## TASK static native review · @FrsrG · 2026-12-25

**Existing binding corrected.** Proposed descriptive scripting binding: `GetAnimItemClipData(uint itemHash,out uint dictionaryHash,out uint clipHash,out float phase,out float value36,out float rate,out uint flags)->bool`.
Previous binding: `N_0xa811abda63dacbfc(int,any,any,any,entity,any)->bool`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** Build 1.0.2.1 PE 1794606036 4952CC0 forwards item DWORD and six independent addresses to 584C1B0, returning low byte. Same 1A93990 store, 00FF260 lookup and 4D9F880 type check as 80376182069907CD, but requires descriptor 6DA6F90 instead of 6DA7588. Missing or mismatched item fails at 584C282. 584C226/22C write dictionary and clip DWORDs from +14/+18. 584C236/242/250 write float32 values from +35/+36/+37, including special case 41 at 1B26280. 584C26D writes zero-extended byte as DWORD from virtual +1F0. Reference TASK/_GetAnimItemClipData.md reports SetClip, phase and ClipRate. TASK catalogue animation helper, no direct task dispatch claim.
**Sources:** ViceHook 1794606036 / exact handler analysis / movement.

**Limitations:** Both names require one input item hash. Old raw table retained. Six caller-supplied pointers including the misleading entity pair are disallowed. Intermediate value36 semantics unverified. No runtime test. Animation helper in TASK reference. No task dispatch. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
