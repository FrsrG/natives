## PLAYER static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.**
Proposed scripting interface `ApplyLocalPlayerStateHashOverride(int) -> void`.
Previous interface `N_0xfb9613a8a15aecaf(int, int) -> void`. The native ID is unchanged.

**Evidence from game code (build 1.0.2.1, PE timestamp 1794606036)**

Build 1.0.2.1, 0x4504240 -> 4514E20 checks local ped 04B0330 then component 4DA6540 before +C0C DWORD store 4514E41. Six reference calls use 0x5F6F612F following config flag 789. Pair with ClearLocalPlayerStateHashOverride at cleanup.

**Sources** — ViceHook natives-1794606036.json and rage.tools PLAYER/_OverridePlayerStateHash.md blob 185831c294ba3eb4f4c3421fb3f3aeea2802d565.

**Limitations** — Local slot 0 only. Override restricted to observed 0x5F6F612F. Call paired reset in cleanup. Reset restores default, not previous value. Effect of key unknown. The proposed name is descriptive. Offline checks passed. Gameplay and multiplayer visibility remain untested.
