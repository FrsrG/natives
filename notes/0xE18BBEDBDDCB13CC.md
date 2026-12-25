## OBJECT static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.**
Proposed scripting interface `IsFishingRodStateBit3Set(entity) -> bool`.
Previous interface `N_0xe18bbedbddcb13cc(entity) -> bool`. The native ID is unchanged.

**Evidence from game code (build 1.0.2.1, PE timestamp 1794606036)**

4A831D0 to 4AB25C0, 4AB2530 resolves an object or ped-held rod. 4333210 checks object component 4EAA5A0 and finds F8C4FCF4 using 5050850, then returns bit 3 of byte +29 or false if missing. Fishing script usage. OBJECT component query, gameplay interpretation unresolved.

**Sources** — VI-MP/natives OBJECT/_GetFishingRodStateFlag.md reference, local OpenRage merged names, ViceHook 1794606036 and PE; base 77bb884.

**Limitations** — Named query uses mapped handle only. Legacy and numeric paths unchanged. Fishing classification follows reference and object component usage, OpenRage hypothesis TASK is disputed. No engine execution or full-client build. The catalogue leaves the namespace unassigned. The OBJECT grouping is provisional. The proposed name is descriptive. Offline checks passed. Gameplay and multiplayer visibility remain untested.
