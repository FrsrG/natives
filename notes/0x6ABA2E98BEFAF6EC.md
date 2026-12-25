## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `CancelInstantlyFillPedPopulation()->void`.
Previous binding: `N_0x6aba2e98befaf6ec()->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** PED 0x4BC74F0 3B6C830 and CDC1B0 clear global A9EC598 tested by IsInstantlyFillPedPopulationFinished. Global effect.
**Sources:** ViceHook 0x4BC74F0 / rage.tools PED/_CancelInstantlyFillPedPopulation.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
