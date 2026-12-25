## PLAYER static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.**
Proposed scripting interface `ApplyLocalSpecialFocusSelector(bool) -> void`.
Previous interface `N_0xd552a25ecfc8b5dd(entity, int) -> void`. The native ID is unchanged.

**Evidence from game code (build 1.0.2.1, PE timestamp 1794606036)**

1.0.2.1 PLAYER 0x4504310 -> 4514DC0 -> 38BE6A0 -> 1248370 checks ped and component 41 via 504FD60. 53CDB30 tests nonnull +70/+78 slots for class 62C2979F. First match gets DWORD +110 directly. Reference coastguardstealhelis uses 25A7CF01 and 0 following D7A5B49889717E51 focus presets. Named bool selects these values only. Local ped from 6471F11FF69D8A77 -> 5172940, ped class check, pedTakesOrders required. Does not select a caller-supplied ped or slot. See VI-MP/natives PLAYER/_OverrideSpecialFocusTypeForPed.md and OpenRage merged 2026-11-29.

**Sources** — ViceHook 1794606036, OpenRage merged 2026-11-29, rage.tools vi-natives a8b349159fd28da7a86da203204b39dc5d92173c _OverrideSpecialFocusTypeForPed.md.

**Limitations** — Selector effect unverified. Mission-specific key, not an activation guarantee. Original raw alias preserved. The proposed name is descriptive. Offline checks passed. Gameplay and multiplayer visibility remain untested.
