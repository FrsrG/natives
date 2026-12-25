## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `ClearPedOverlayDamageByZone(entity,int)->void`.
Previous binding: `N_0x778eaf02cb3eeeeb(entity,int)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** PED 0x4BC82E0 Zone mask 4. Restricted to referenced zone values.
**Sources:** ViceHook 0x4BC82E0 / rage.tools PED/_ClearPedOverlayDamageByZone.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
