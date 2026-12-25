## OBJECT static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.**
Proposed scripting interface `ApplyLocalObjectEffectBool(entity, int groupKey, int parameterKey, bool value) -> void`.
Previous interface `N_0xf96d5a8e41efea9d(entity, int, int, bool) -> void`. The native ID is unchanged.

**Evidence from game code (build 1.0.2.1, PE timestamp 1794606036)**

1.0.2.1, private local prop only. 4C17000 -> 4C19FE0 -> 4F7BD40 checks type bits and writes a byte at 4F7BF88. 17 script calls. Allow group 0x2DEEFADD and names 0x41A508E6 or 0x267D2908 only. Component 4D9FA40 selects buffered record, then key = group high DWORD and parameter low DWORD. Key insertion possible. Render effect unknown.

**Sources** — ViceHook PE 1794606036, rage.tools OBJECT blob c7df69c6543a8ff4d7f80f40f4e4c4ef8b6c75b7, ORbin merged estimates and names-text tables.

**Limitations** — Restricted to named form, resource-owned unshared script props. Keys may be inserted into effect map. No claim of visible effect or guaranteed update. Legacy aliases unchanged. The proposed name is descriptive. Offline checks passed. Gameplay and multiplayer visibility remain untested.
