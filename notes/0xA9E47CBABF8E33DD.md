## PLAYER static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.**
Proposed scripting interface `void SetIdentityDiscoveryFeedEnabled(bool p0)`.
Previous interface `N_0xa9e47cbabf8e33dd(bool)->void`. The native ID is unchanged.

**Evidence from game code (build 1.0.2.1, PE timestamp 1794606036)**

1.0.2.1 4506300 normalizes DWORD, 4512960 stores a boolean. Character-name setter 4507EF0 -> 161FCF0 updates discovery before 2846870. 28469C1 requires the byte to be one for the notification path. 14 reference calls. This permits notices, not a guarantee of display.

**Sources** — rage.tools vi-natives a8b349159fd28da7a86da203204b39dc5d92173c PLAYER, ViceHook ca2620d6. Community labels descriptive.

**Limitations** — Offline only. No replication guarantee. Local state mutation. Coordinate ownership and cleanup. The proposed name is descriptive. Offline checks passed. Gameplay and multiplayer visibility remain untested.
