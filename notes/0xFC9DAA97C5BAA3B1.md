## PLAYER static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.**
Proposed scripting interface `IsPlayerThresholdOverrideRequested() -> bool`.
Previous interface `N_0xfc9daa97c5baa3b1() -> bool`. The native ID is unchanged.

**Evidence from game code (build 1.0.2.1, PE timestamp 1794606036)**

Build 1.0.2.1, 0x45034B0 -> 4515790 -> 07FE9A0 tests the two optional records 9276D20 and 9276D48, returning true if either +10 byte is nonzero. At 07FE8FC the same query feeds 07FEF00 -> 07FF080, refreshing timer 7C18284 and forcing flag 7C178E1. Without the request or a positive timer, unsigned DWORD 7C178D4 <=225 clears the flag, 226..274 retains it, >274 sets it. This selects 07FF490 over 07FF0E0. The quantity measured by the DWORD is unknown. ViceHook and rage.tools both assign PLAYER. Photo-mode launch logic records this query. The common aiming label is unproven. Reference: rage.tools PLAYER/_IsPlayerThirdPersonAiming.md.

**Sources** — ViceHook natives-1794606036.json and rage.tools PLAYER blob bb5151302e574a4858eaaa71277ab8474bca7fea.

**Limitations** — Descriptive name. Measured quantity and gameplay effect unknown. No aiming inference. The proposed name is descriptive. Offline checks passed. Gameplay and multiplayer visibility remain untested.
