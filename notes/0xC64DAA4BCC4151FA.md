## PATHFIND static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.**
Proposed scripting interface `IsRoadSpawnSearchComplete(int) -> bool`.
Previous interface `N_0xc64daa4bcc4151fa(int) -> bool`. The native ID is unchanged.

**Evidence from game code (build 1.0.2.1, PE timestamp 1794606036)**

Build 1.0.2.1, 0x445FFE0 -> 1549D70 checks request state +100 equals 2 or missing. 1549DA0 checks empty hash table then hashes request id and compares key instead of using it as an index. Story scripts poll between road spawn request 4194 and result C4E5. True on unknown id, not evidence of successful search.

**Sources** — ViceHook natives-1794606036.json and rage.tools PATH/_IsRoadSpawnSearchComplete.md blob cc59173fbecdd94372920034fc2155bac557221c.

**Limitations** — Read-only. Use only during initialized gameplay with the path manager available. The catalogue leaves the namespace unassigned. The PATHFIND grouping is provisional. The proposed name is descriptive. Offline checks passed. Gameplay and multiplayer visibility remain untested.
