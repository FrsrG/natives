## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `GetEntityPedIsInteractingWith(entity)->entity`.
Previous binding: `N_0x060ce1cfb5ec3ae0(entity)->entity`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** _UNNAMED 0x4BCABB0 Motion component +1DC0 or 2FD77B0 fallback resolved as script entity. Compared against partner in scripts.
**Sources:** ViceHook 0x4BCABB0 / rage.tools PED/_GetEntityPedIsInteractingWith.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
