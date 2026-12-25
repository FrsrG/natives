## TASK static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `SetLeadAndConverseWaitRequest(entity,bool)->void`.
Previous binding: `N_0xb6b00b5c2a0cceca(entity,bool)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** Raw _UNNAMED 0x44C1090 3 cells. NativeDB 1794606036 _UNNAMED 0x44C1090 (3 cells), TASK/_LeadAndConverseSetPaused.md. Task 222 shared with UpdateTaskLeadAndConverseSpeeds. Sets +0x1C0 when player lags, cleared when close, 237 calls.
**Sources:** ViceHook 1794606036, rage.tools vi-natives a8b3491, bravo.

**Limitations:** Wait request inferred from script usage, no guaranteed pause. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
