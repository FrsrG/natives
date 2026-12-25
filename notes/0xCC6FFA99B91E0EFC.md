## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `SetPedDefensiveAreaShape(entity,int,bool,bool)->void`.
Previous binding: `N_0xcc6ffa99b91e0efc(entity,int,bool,bool)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** PED 0x3CD8050 18F8340 shape lookup from 14AB5D228 then installs +1B70. Options unlabelled.
**Sources:** ViceHook 0x3CD8050 / rage.tools PED/_SetPedDefensiveAreaShape.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
