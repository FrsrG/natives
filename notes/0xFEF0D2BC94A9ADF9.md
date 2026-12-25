## OBJECT static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.**
Proposed scripting interface `IsPropStorageBusy(entity) -> bool`.
Previous interface `N_0xfef0d2bc94a9adf9(entity) -> bool`. The original native ID and legacy route are preserved.

**Evidence from game code (build 1.0.2.1, PE timestamp 1794606036)**

Exact 4C14330 releases a Boolean result and has only one 16-byte entity reference input. 4C1E560 delegates to 4C1E5A0, the same entity-validated component lookup used by HasPropStorage. 1745BF0 checks counted storage entries for an all-ones low-22-bit sentinel plus operation counters at +34 and +44. 1745A1B calls the same predicate and aborts that storage operation when it reports busy. Missing entity or missing storage gives false.

**Sources** — Local Native Finder OBJECT row and build 1.0.2.1 handler, and rage.tools OBJECT/_IsPropStorageBusy.md at 029694f09e0cc1b356f73bad7c84e990fa278b65.

**Limitations** — Read only. Counted storage entries are engine-owned and assumed valid during this call. False can also mean the entity or storage was unavailable. This result gives no reservation or promise that a subsequent operation will succeed. Community descriptive name; canonical symbol unverified. The proposed name is descriptive. 132 offline tests passed; gameplay and multiplayer behavior remain untested.
