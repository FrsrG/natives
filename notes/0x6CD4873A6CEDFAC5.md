## VEHICLE static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `IsBoatSinking(entity)->bool`.
Previous binding: `N_0x6cd4873a6cedfac5(entity)->bool`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** VEHICLE 0x4A88AD0 4AA89D0 boat 4F80AF0 +5B4 above 0.5. Script recovery timer supports interpretation.
**Sources:** ViceHook 0x4A88AD0 / rage.tools VEHICLE/_IsBoatSinking.md / static review.

**Limitations:** Descriptive label. Runtime untested. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
