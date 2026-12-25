## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.**
Proposed scripting interface `IsPedInteractionFlag244Set(entity) -> bool`.
Previous interface `N_0xd9b76cbfb7a7d4eb(entity)->bool retained`. The original native ID and legacy route are preserved.

**Evidence from game code (build 1.0.2.1, PE timestamp 1794606036)**

Build 1.0.2.1 PE 1794606036. 4BD2310 -> 526E340 CPed -> 4BE6C20 -> 4FC0590 slot 0x10, reads byte +0x244. OpenRage 0.2.0 merged reports two calls checking player or partner to cancel an offer. Its LAW suspect label is tentative and not asserted here. Missing ped or component returns false. Sibling relationship also noted by rage.tools PED/_ShouldPedDeferInteraction.md. Shared with PED ShouldPedDeferInteraction at 21444C2, which checks separate bytes +0x247 and +0x248. Functional grouping only. Offline only. 4BD2310 -> 4BE6C20 CPed 526E340 slot 10 via 4FC0590 +244 null-safe; same component as 62F1DE37E51C3AF3, story interaction context. Precise purpose unknown.

**Sources** — Exact-build ViceHook / Native Finder registration, bounded static handler analysis and community reference where identified above.

**Limitations** — Proposed name is descriptive. Offline checks passed on the submitted framework base. Complete gameplay and multiplayer behavior not established by these static findings.
