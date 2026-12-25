## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `RequestPedHandPropVisibility(entity,bool,bool)->void`.
Previous binding: `N_0xd3dc4a2c27ebe4e7(entity,any,bool)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** _UNNAMED 0x3C11A30 3C29240 reads inline slot hash +28 stride +10 count +8. Task-held flag +53 mask 40, requester 2 via 1BD34A0. Option is not a show toggle.
**Sources:** ViceHook 0x3C11A30 / rage.tools PED/_RequestPedAttachSlotPropsVisibility.md / static review.

**Limitations:** True selects left, false selects right. Option controls an extra flag, not visible state. Raw alias requires safe arguments. Runtime untested. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
