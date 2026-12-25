## TASK static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `IsScenarioInfoFlagSet(entity,int)->bool`.
Previous binding: `N_0xcae602e79cabc8c5(entity,int)->bool`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** Raw _UNNAMED 0x44601D0 3 cells. NativeDB 1794606036 _UNNAMED 0x44601D0 (3 cells), TASK/_IsScenarioInfoFlagSet.md. Point lookup via 0x4482A10 then type index +0x4C and type info 0x44F1BA00. Tests flag bit at +0x28. Uses two-cell point handle matching DoesScenarioPointExist.
**Sources:** ViceHook 1794606036, rage.tools vi-natives a8b3491, bravo.

**Limitations:** Known indices include 11, 130 and 132. Other ranges unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
