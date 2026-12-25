## PLAYER static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.**
Proposed scripting interface `MarkLocalPlayerStatePlaying() -> void`.
Previous interface `N_0x9d9cd2cf2ae9af0e() -> void`. The native ID is unchanged.

**Evidence from game code (build 1.0.2.1, PE timestamp 1794606036)**

Build 1.0.2.1 3E90FB0 -> 59447E0 checks local player, component 4DA6540 and player info +1080, then passes fixed state 0 to 1C69AB0. Changes +B8 and timestamps +BC only on transitions, also +C0 when leaving 5. IsPlayerPlaying 4503310 -> 4515910 -> 29E10C0 reads this field and rejects 1 and 2. rage.tools PLAYER/_SetPlayerStatePlaying.md reports 4 script call(s) following gameplay mode 0. Local state marker only. Does not perform death, arrest or respawn.

**Sources** — ViceHook PE 1794606036 unnamed registration and rage.tools PLAYER blob bdfb26ce1c441f0f0af4f6683f8e0bdd411c9606.

**Limitations** — Local state only. Coordinate with the mission lifecycle. No player selector, forced death, detention, respawn or guaranteed IsPlayerPlaying result. Descriptive names, runtime untested. The catalogue leaves the namespace unassigned. The PLAYER grouping is provisional. The proposed name is descriptive. Offline checks passed. Gameplay and multiplayer visibility remain untested.
