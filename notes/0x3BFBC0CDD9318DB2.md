## ENTITY static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.**
Proposed scripting interface `GetEntityLinkedInteractionHash(entity) -> int32`.
Previous interface `N_0x3bfbc0cdd9318db2(entity) -> int32`. The native ID is unchanged.

**Evidence from game code (build 1.0.2.1, PE timestamp 1794606036)**

Build 1.0.2.1 PE 1794606036, wrapper 0x3C0B790. 3C2E6A0 checks 350170 entity and 4FA4E80 interaction component before reading DWORD +208, otherwise zero. OpenRage reports caller comparing this result to the vault hash.

**Sources** — VI-MP/natives ENTITY/_GetLinkedInteractionHashOfEntity.md, ViceHook natives-1794606036.json, local PE and reference research incl. OpenRage where noted. Framework 77bb884.

**Limitations** — Descriptive label. Preserve 32-bit bit pattern for integer keys. No gameplay or full client build. The proposed name is descriptive. Offline checks passed. Gameplay and multiplayer visibility remain untested.
