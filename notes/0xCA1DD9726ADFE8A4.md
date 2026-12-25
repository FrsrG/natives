## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `SetPedEventReactionsDisabled(entity,bool)->void`.
Previous binding: `N_0xca1dd9726adfe8a4(entity,bool)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** GRAPHICS 0x3C15A50 Decision component 4FDF400 +D48 bit 0. Scripts pair with event suppression and decision override. Effect inferred.
**Sources:** ViceHook 0x3C15A50 / rage.tools PED/_SetPedEventReactionsDisabled.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
