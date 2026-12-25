## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `IsPedAwareOfEntity(entity,entity)->bool`.
Previous binding: `N_0xeb9dfbfc193f747e(entity,entity)->bool`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** _UNNAMED 0x4BC6BD0 Perception 4F20050 target entry +50 timestamp within threshold. Paired with hearing checks.
**Sources:** ViceHook 0x4BC6BD0 / rage.tools PED/_ArePedAwareOfEntity.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
