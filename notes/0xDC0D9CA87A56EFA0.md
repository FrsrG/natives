## TASK static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `TaskWanderInScriptArea(entity,int,float,float,bool)->void`.
Previous binding: `N_0xdc0d9ca87a56efa0(entity,int,float,float,bool)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** TASK 0x44CA6A0 6 input cells. Build 1.0.2.1: independently verified exact handler 0x44CA6A0 reads two-cell ped, numeric area ID, two floats and Boolean. Body 0x44D5390 resolves a script area through 0x44F1F810; missing area exits. Constructs a wander task, optionally wraps it in a second task when Boolean true, then registers script task ID 249 at 0x44D5544 (SCRIPT_TASK_WANDER_IN_VOLUME, parser hash 0x1268328E). The native accepts an area reference rather than world coordinates; the exact two float and optional wrapper semantics require testing. Prior OpenRage descriptive label corroborated, not runtime tested.
**Sources:** ViceHook NativeDB 1794606036 / Savior (ChatGPT research).

**Limitations:** Descriptive only. No canonical symbol or full client verification. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
