## PATHFIND static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.**
Proposed scripting interface `GetJunctionLightPhaseCountAtCoords(Vector3 coords) -> int32`.
Previous interface `N_0x1bb5daad21aa23d1(Vector3 coords) -> int32`. The native ID is unchanged.

**Evidence from game code (build 1.0.2.1, PE timestamp 1794606036)**

Build 1.0.2.1 PE 1794606036, wrapper 0x4469AF0. 446C6F0 calls 4ED8850 with same threshold as 59B3347D71B7FBF2 (4484970). Scans 128 active junction records, stride C70, by XYZ distance. Returns nearest +754 DWORD or zero. VI-MP reference identifies phase update loop at +758 with 18h stride. Shared junction lookup establishes PATHFIND despite ViceHook SCRIPT label.

**Sources** — VI-MP/natives PATH/_JunctionGetNumLightPhasesAtCoords.md, ViceHook natives-1794606036.json, local PE and reference research incl. OpenRage where noted. Framework 77bb884.

**Limitations** — Canonical framework namespace PATHFIND; catalogue PATH. No gameplay or full client build. Use only during initialized gameplay with the path manager available. The catalogue lists SCRIPT. This review groups the call under PATHFIND by behavior. The proposed name is descriptive. Offline checks passed. Gameplay and multiplayer visibility remain untested.
