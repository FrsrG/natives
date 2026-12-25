## ENTITY static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.**
Proposed scripting interface `GetLastDrawnRotationOfEntityBone(entity,int,bool,int) -> Vector3`.
Previous interface `N_0xe3edb5ddbde4cb12(entity,int,bool,int) -> entity`. The native ID is unchanged.

**Evidence from game code (build 1.0.2.1, PE timestamp 1794606036)**

Build 1.0.2.1 PE 1794606036, wrapper 0x3C0B5E0. 3C0B610 reads reference, bone, bool and order. 3C2E8C0 checks skeleton +A8 and bone below count +1D4. Optional LOD path via 4D9FA40, otherwise matrix lookup or 4DA5AE0. 5EFB3E0 converts quaternion using order; 3C2EA84 stores vector, not an entity. Caller uses camera rotation and order 2. Preserve original entity-shaped raw row. Independent 5EFB410 unsigned (order-1)<=4 dispatch, default math for other values.

**Sources** — VI-MP/natives ENTITY/_GetLastDrawnRotationOfEntityBone.md, ViceHook natives-1794606036.json, local PE and reference research incl. OpenRage where noted. Framework 77bb884.

**Limitations** — Descriptive label. No full client build or runtime test. Raw aliases preserve original types. The proposed name is descriptive. Offline checks passed. Gameplay and multiplayer visibility remain untested.
