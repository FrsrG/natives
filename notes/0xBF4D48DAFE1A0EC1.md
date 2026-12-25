## VEHICLE static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `ClearVehicleAccessFlags(entity)->void`.
Previous binding: `N_0xbf4d48dafe1a0ec1(entity)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** _UNNAMED 0x4A7F9C0 4ABB9E0 same 4DC4490 byte cleared.
**Sources:** ViceHook 0x4A7F9C0 / rage.tools VEHICLE/_ClearCustomVehicleAccessFlags.md / static review.

**Limitations:** Descriptive label. Runtime untested. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
