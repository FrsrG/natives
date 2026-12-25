## TASK static native review · @FrsrG · 2026-12-25

**Existing binding corrected.** Proposed descriptive scripting binding: `WaypointRecordingGetNumPoints(int,any)->bool + int`.
Previous binding: `WaypointRecordingGetNumPoints(int,any)->bool`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** 1.0.2.1 0x4A979D0 TASK 2 cells. Reference TASK/WaypointRecordingGetNumPoints.md, hash identity independently reproduced from 0x5343532C01A07234. One fixed output slot for point count.
**Sources:** ViceHook 1794606036 / rage.tools a8b3491 / alpha.

**Limitations:** Retain name and existing argument list. Use host-owned zeroed Slot only. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
