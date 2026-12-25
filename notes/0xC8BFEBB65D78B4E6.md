## VEHICLE static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `SetVehicleArticulatedJointAxisValue(entity,int,float)->void`.
Previous binding: `N_0xc8bfebb65d78b4e6(entity,int,float)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** VEHICLE 0x4A91D80 4A9F1F0 rejects unsigned axis >=3. Type3 parts use 0682120 stride 72, writes float +8 at 4A9F27C. Sibling E385B1084ABE6B63 targets +38 instead. Units and speed semantics unknown.
**Sources:** ViceHook 0x4A91D80 / rage.tools VEHICLE/_SetVehicleArticulatedJointAngleSpeed.md / static review.

**Limitations:** Descriptive label. Runtime untested. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
