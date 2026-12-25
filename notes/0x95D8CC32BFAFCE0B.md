## OBJECT static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.**
Proposed scripting interface `ApplyLocalObjectEffectFloat(entity, int groupKey, int parameterKey, float value) -> void`.
Previous interface `N_0x95d8cc32bfafce0b(entity, int, int, float) -> void`. The native ID is unchanged.

**Evidence from game code (build 1.0.2.1, PE timestamp 1794606036)**

1.0.2.1, private local prop only. 4C17070 -> 4C19EF0 -> 4F82240 checks float tag and writes at 4F82482. 115 calls. Allow 0x2DEEFADD, 0x6C041910 only and finite 0 to 1. Component 4D9FA40 selects buffered record, then key = group high DWORD and parameter low DWORD. Key insertion possible. Render effect unknown.

**Sources** — ViceHook PE 1794606036, rage.tools OBJECT blob dd0d63fff5f81236af51d42fb4f23b509a6a75b2, ORbin merged estimates and names-text tables.

**Limitations** — Restricted to named form, resource-owned unshared script props. Keys may be inserted into effect map. No claim of visible effect or guaranteed update. Legacy aliases unchanged. The proposed name is descriptive. Offline checks passed. Gameplay and multiplayer visibility remain untested.
