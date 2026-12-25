## ENTITY static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.**
Proposed scripting interface `IsEntityRenderTargetOfTypeReady(entity, int) -> bool`.
Previous interface `N_0xdfbdba6ec647bcfa(entity, int) -> bool`. The native ID is unchanged.

**Evidence from game code (build 1.0.2.1, PE timestamp 1794606036)**

Build 1.0.2.1, 0x3C08130 -> 0350170 -> 3C34180 -> 2617590 -> 1BF49E0 resolves entity key in nonempty render target map 7661240. Type compared to byte +0C, not indexed. Requires +0D bit 1 and nonzero DWORD +8. Render target interpretation from companion removal and visual update references.

**Sources** — ViceHook natives-1794606036.json and rage.tools ENTITY/_EntityIsRenderTargetOfTypeReady.md blob 9bd92847f295c961f2c8a81052d2da776b36c1b4.

**Limitations** — Read-only. The catalogue leaves the namespace unassigned. The ENTITY grouping is provisional. The proposed name is descriptive. Offline checks passed. Gameplay and multiplayer visibility remain untested.
