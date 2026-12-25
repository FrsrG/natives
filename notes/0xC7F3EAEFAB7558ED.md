## PLAYER static native review · @FrsrG · 2026-12-25

**Existing binding corrected.**
Proposed scripting interface `bool IsLocalPlayerPropertyDd068f98State5Or6()`.
Previous interface `IsPlayerBeingArrestedC7f3()->bool`. The native ID is unchanged.

**Evidence from game code (build 1.0.2.1, PE timestamp 1794606036)**

Build 1.0.2.1, 0x4502C20 -> 4515C90 checks the local ped and asks 52DD630 for state 5 or 6 of DD068F98 via 52DD650, returning false for absent state. The broader 379D9C2ABBEBA368 query uses the same reader. The introprologue vehicle call does not establish arrest or vehicle semantics. Preserve the original arrest-labelled name. Reference: rage.tools PLAYER/_IsGameplayVehicleLocomotionStateActive.md.

**Sources** — rage.tools vi-natives a8b349159fd28da7a86da203204b39dc5d92173c PLAYER, ViceHook ca2620d6. Community labels descriptive.

**Limitations** — Offline only. No replication guarantee. The proposed name is descriptive. Offline checks passed. Gameplay and multiplayer visibility remain untested.
