## OBJECT static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.**
Proposed scripting interface `GetObjectPathSamplePosition(entity,float) -> x,y,z (Lua) / Vector3 (C#)`.
Previous interface `N_0xfce6df4cc56fa9c8(entity,float) -> any`. The native ID is unchanged.

**Evidence from game code (build 1.0.2.1, PE timestamp 1794606036)**

1.0.2.1 PE 1794606036. 4C12850 consumes 16-byte reference and float and copies 80 bytes to SDK return storage. 4C224F0 validates CObject via 133BBD0 and path via 4EEA0C0. 3B15D80 samples the path with 2C0BC60, 3B14A00 divides the parameter by total length. 4C225F3-4C22629 decodes split position and stores XYZ at +0x10; 4C22900 writes zero fallback. Named subset returns only XYZ (zero ambiguous); sample limited to 0..100000 by host, units unverified. 77bb884 client/gamehost/script_cells.cpp forwards host::runNative() result, client/host/host.h up to 16 cells, ViceHook src/core.cpp g_ret[16]. Copy 12 bytes before any next invocation.

**Sources** — VI-MP/natives OBJECT/_ComputeObjectPathPoint.md reference hypothesis, exact PE and ViceHook natives-1794606036.json, 77bb884. Name descriptive.

**Limitations** — Sample units unknown. Missing path and valid origin indistinguishable. No full client build or gameplay test. The catalogue leaves the namespace unassigned. The OBJECT grouping is provisional. The proposed name is descriptive. Offline checks passed. Gameplay and multiplayer visibility remain untested.
