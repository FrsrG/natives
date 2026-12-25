## OBJECT static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.**
Proposed scripting interface `GetOffsetFromCoordAndRotationInWorldCoords(vector3, vector3, vector3) -> vector3`.
Previous interface `N_0xfd99eb6f2171efea(vector3, vector3, vector3) -> vector3`. The native ID is unchanged.

**Evidence from game code (build 1.0.2.1, PE timestamp 1794606036)**

1.0.2.1 OBJECT 0x4C13A30 -> 4C1F1E0 takes three aligned vectors at offsets 0,16,32 and applies component rotations to offset followed by addition of origin. Six input cells and two result cells. 34 calls with entity coords and rotation or bone position. Euler order and units not independently tested. See rage.tools OBJECT/_GetOffsetFromCoordAndRotationInWorldCoords.md and OpenRage merged 2026-11-29.

**Sources** — ViceHook 1794606036, OpenRage merged 2026-11-29, rage.tools vi-natives a8b349159fd28da7a86da203204b39dc5d92173c _GetOffsetFromCoordAndRotationInWorldCoords.md.

**Runtime evidence (build 1.0.2.1, PE timestamp 1794606036, private VI:MP loopback, runs Q262C–F)**

Prior pass extended. All five nonidentity rotations consistent only with XYZ radians application to seed (2,-3,5).

**Limitations** — Verified tested Euler rotations and offsets using XYZ radians. Other combinations, edge cases and multiplayer behavior are not established. Offline checks passed. These are scoped live Lua observations; multiplayer replication and managed/C# behavior remain untested.
