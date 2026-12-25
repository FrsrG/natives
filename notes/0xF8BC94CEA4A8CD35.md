## OBJECT static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.**
Proposed scripting interface `HasObjectItemUseCount(entity) -> bool`.
Previous interface `N_0xf8bc94cea4a8cd35(entity) -> bool`. The native ID is unchanged.

**Evidence from game code (build 1.0.2.1, PE timestamp 1794606036)**

Build 1.0.2.1 PE 1794606036, handler 0x44C0E30. 44F3A40 resolves 350170, requires type 4 then 24B9C50 checks 4FA4E80 and tests +258 != 0. Same numerator as 6EEF. Reference carrying inference is not established.

**Sources** — rage.tools OBJECT/_IsWorldItemCarried.md reference label, ViceHook natives-1794606036.json, local OpenRage merged call evidence and independent PE check. 77bb884.

**Limitations** — Tests for an object with a nonzero item-use count. Does not prove it is carried. No gameplay test or full client build. The catalogue leaves the namespace unassigned. The OBJECT grouping is provisional. The proposed name is descriptive. Offline checks passed. Gameplay and multiplayer visibility remain untested.
