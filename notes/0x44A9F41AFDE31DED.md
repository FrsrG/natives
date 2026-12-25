## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `GetPedItemInteractionQueryKind(entity)->int`.
Previous binding: `N_0x44a9f41afde31ded(entity,any)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** _UNNAMED 0x3C10030 3C10030 to 3C2A5C0. 72 bytes written with discriminator +44 via switch 675A10C. Return only 0..4, no embedded refs or opaque fields.
**Sources:** ViceHook 0x3C10030 / rage.tools PED/_QueryPedItemInteraction.md / static review.

**Limitations:** Private output. Metadata and raw references are discarded. Raw alias retained and requires safe arguments. No runtime verification. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
