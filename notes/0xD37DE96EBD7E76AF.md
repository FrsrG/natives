## VEHICLE static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `StartVehicleControlInputModifier(entity,int)->void`.
Previous binding: `N_0xd37de96ebd7e76af(entity,int)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** _UNNAMED 0x3808310 3808460 lookup hash in +9C/+A0 stride 48. Writes +44 and timer +3C.
**Sources:** ViceHook 0x3808310 / rage.tools VEHICLE/_StartVehicleControlInputModifier.md / static review.

**Limitations:** Descriptive label. Runtime untested. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
