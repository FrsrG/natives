## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `IsPedGroupActive(entity)->bool`.
Previous binding: `N_0xdc00f71bfbaaab90(entity)->bool`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** 0x4BD0750 4BE7B90 resolves group like DoesGroupExist. 13 calls. Requires mapped group.
**Sources:** ViceHook 0x4BD0750 / rage.tools PED/_IsPedGroupActive.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
