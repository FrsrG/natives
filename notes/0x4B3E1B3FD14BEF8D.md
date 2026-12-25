## PATHFIND static native review · @FrsrG · 2026-12-25

**Existing binding corrected.**
Proposed scripting interface `GetStreetHashesAtCoord(float x,y,z,out uint street,out uint crossing) -> void; Lua GetStreetNameAtCoord(x,y,z) returns street,crossing`.
Previous interface `GetStreetNameAtCoord(Vector3,InputArgument,InputArgument) -> void and XYZ variant`. The native ID is unchanged.

**Evidence from game code (build 1.0.2.1, PE timestamp 1794606036)**

445D900 loads position and two pointers at +10h/+18h. 4486500 searches up to ten nodes, checks region and index, reads record +20h, stores first key and next distinct key at 4486619. Initialized to zero by adapter.

**Sources** — ViceHook PATHFIND, VI-MP/natives PATH/GetStreetNameAtCoord.md, local build.

**Limitations** — Initialized gameplay required. Finite coordinates +/-100000 host policy. Numeric and legacy overloads unchanged. No manager readiness guarantee outside gameplay. Use only during initialized gameplay with the path manager available. The proposed name is descriptive. Offline checks passed. Gameplay and multiplayer visibility remain untested.
