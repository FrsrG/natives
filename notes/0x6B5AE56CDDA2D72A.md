## VEHICLE static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `SetMinPetrolLevelFraction(entity,float)->void`.
Previous binding: `N_0x6b5ae56cdda2d72a(entity,float)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** VEHICLE 0x4A905B0 Petrol slot 12 clamps fraction 0..1. Raises level to at least fraction times capacity.
**Sources:** ViceHook 0x4A905B0 / rage.tools VEHICLE/_SetMinPetrolLevelFraction.md / static review.

**Limitations:** Descriptive label. Runtime untested. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
