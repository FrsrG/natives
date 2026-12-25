## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `RegisterEntityWithPed(entity,entity)->void`.
Previous binding: `N_0x5ebf4adcc6b66a5a(entity,entity)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** PED 0x4BD3B60 Unique reference list +194/+198 on perception component paired with F2BC1ABE7FE3E12A.
**Sources:** ViceHook 0x4BD3B60 / rage.tools PED/_RecogniseEntityForPed.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
