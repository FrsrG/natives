## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `ResetTuningPreset()->void`.
Previous binding: `N_0xfe4bbb412d32dd2e()->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** PED 0x4BD5480 1D6C090 restores global preset default 14A9E8A40. Shared state. Does not restore a previous custom preset.
**Sources:** ViceHook 0x4BD5480 / rage.tools PED/_ResetTuningPreset.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
