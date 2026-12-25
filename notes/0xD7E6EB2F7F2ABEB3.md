## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.**
Proposed scripting interface `ApplyPedComponent47Override4(entity, bool) -> void`.
Previous interface `N_0xd7e6eb2f7f2abeb3(entity, bool) -> void`. The original native ID and legacy route are preserved.

**Evidence from game code (build 1.0.2.1, PE timestamp 1794606036)**

Build 1.0.2.1 PE 1794606036. PED/_EnablePedCombatStance.md. 4BF3850 resolves ped via 526E340 and normalizes bool. 4C0C180 resolves component slot 0x47 through 4DD7540. 57C2130 sets +756 bit 4 and writes bool at +758 bit 4. 17A0040 and 0E5F830 read override slots 6 down to 0. No combat inference. Raw AUDIO. Offline only. 4C0C180 null checks, 57C2130 sets presence bit and stores Boolean. False installs override. No combat claim.

**Sources** — Exact-build ViceHook / Native Finder registration, bounded static handler analysis and community reference where identified above.

**Limitations** — Proposed name is descriptive. Offline checks passed on the submitted framework base. Complete gameplay and multiplayer behavior not established by these static findings.
