## ENTITY static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.**
Proposed scripting interface `GetEntityFactionHash(entity) -> int32`.
Previous interface `N_0x5dc1ecaacb63cb15(entity) -> int32`. The native ID is unchanged.

**Evidence from game code (build 1.0.2.1, PE timestamp 1794606036)**

Build 1.0.2.1 PE 1794606036, wrapper 0x3C09E00. 2085000 checks 0D36970 (350170) and 4FC04A0 law component, passes DWORD +14 unchanged via 0019DA0 or returns zero. VI-MP reference reports callers compare 11CA4541 and B09DB2C4 and use 11CA4541 as faction argument. Label descriptive, enum unknown.

**Sources** — VI-MP/natives ENTITY/_GetEntityFaction.md, ViceHook natives-1794606036.json, local PE and reference research incl. OpenRage where noted. Framework 77bb884.

**Limitations** — Descriptive label. Preserve 32-bit bit pattern for integer keys. No gameplay or full client build. The proposed name is descriptive. Offline checks passed. Gameplay and multiplayer visibility remain untested.
