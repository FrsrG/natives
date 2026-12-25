## ENTITY static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.**
Proposed scripting interface `GetEntityLootCashAmount(entity) -> int32`.
Previous interface `N_0xfaee8de190fd4a1a(entity) -> int32`. The native ID is unchanged.

**Evidence from game code (build 1.0.2.1, PE timestamp 1794606036)**

Build 1.0.2.1 PE 1794606036, wrapper 0x3E866B0. 5EFF4F0 checks dynamic entity 07BA630 (invalid zero) and 4FA4E80 component (missing -1), then reads +1F0 DWORD. 0xBBBABB267446647A via 582A390 writes +1F0 at 582A3D4. OpenRage cites atmmugging adding to this value; loot meaning provisional. Follows VI-MP/natives ENTITY, OpenRage MISC estimate disputed.

**Sources** — VI-MP/natives ENTITY/_GetLeftoverLootCashAmount.md, ViceHook natives-1794606036.json, local PE and reference research incl. OpenRage where noted. Framework 77bb884.

**Limitations** — Descriptive label. Preserve 32-bit bit pattern for integer keys. No gameplay or full client build. The catalogue leaves the namespace unassigned. The ENTITY grouping is provisional. The proposed name is descriptive. Offline checks passed. Gameplay and multiplayer visibility remain untested.
