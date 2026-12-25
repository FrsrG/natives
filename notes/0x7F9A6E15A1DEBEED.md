## ENTITY static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.**
Proposed scripting interface `GetLastDrawnPositionOfEntityBone(entity,int32) -> Vector3`.
Previous interface `N_0x7f9a6e15a1debeed(entity,int32) -> Vector3`. The native ID is unchanged.

**Evidence from game code (build 1.0.2.1, PE timestamp 1794606036)**

Build 1.0.2.1 PE 1794606036, wrapper 0x3C0B570. 3C2EAA0 initializes zero vector, checks entity, skeleton via +A8 and unsigned bone index below +1D4. Reads matrix by mapped index or calls 4DA5AE0 on -1 then copies position at 3C2EB7D. Reference reports 98 calls. No frame recency guarantee.

**Sources** — VI-MP/natives ENTITY/_GetLastDrawnPositionOfEntityBone.md, ViceHook natives-1794606036.json, local PE and reference research incl. OpenRage where noted. Framework 77bb884.

**Runtime evidence (build 1.0.2.1, PE timestamp 1794606036, private VI:MP loopback, runs Q262C–F)**

Last-drawn skeleton-local translation. Direct world-position expectation rejected in E. Head, pelvis, hands and feet on two frames, maximum transformed discrepancy 0.025m. Local matrix shared with reference. Heading near zero, no independent recency proof.

**Limitations** — Returns skeleton-local translation, not a world-space position; caller must apply the outer transform when needed. Tested heading near zero. No independent last-drawn frame recency guarantee. Offline checks passed. These are scoped live Lua observations; multiplayer replication and managed/C# behavior remain untested.
