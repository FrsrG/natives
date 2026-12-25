## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `SetForcedFacingAngle(entity,float,bool)->void`.
Previous binding: `N_0x2190bed3eceb9ae7(entity,float,bool)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** VEHICLE 0x4A8F850 Sports component +CB0 dirty 2, +10 bit 3. Same target reset. Angle units unverified.
**Sources:** ViceHook 0x4A8F850 / rage.tools PED/_SetForcedFacingAngle.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
