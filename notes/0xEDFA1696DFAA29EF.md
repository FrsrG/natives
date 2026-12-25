## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `FadePedOverlayDamageByZone(entity,int,float)->void`.
Previous binding: `N_0xedfa1696dfaa29ef(entity,int,float)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** _UNNAMED 0x4BC9BA0 39E1760 zone mask 4. Restricted zone selection.
**Sources:** ViceHook 0x4BC9BA0 / rage.tools PED/_FadePedDamageByZone.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
