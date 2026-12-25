## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `SetMaxHealthRechargePercent(entity,float)->void`.
Previous binding: `N_0xdaf07979eb8fcfb3(entity,float)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** _UNNAMED 0x4BD7450 Recharge +8. Observed 0.5 and -1 reset.
**Sources:** ViceHook 0x4BD7450 / rage.tools PED/_SetMaxHealthRechargePercent.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
