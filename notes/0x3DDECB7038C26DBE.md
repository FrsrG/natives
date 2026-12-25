## TASK static native review · @FrsrG · 2026-12-25

**Existing binding corrected.** Proposed descriptive scripting binding: `TaskDropCarriedEntity(ped,carriedEntity)->void`.
Previous binding: `N_0x3ddecb7038c26dbe(entity,any)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** Build 1.0.2.1 wrapper 0x44C4BD0 consumes a ped and structure pointer. Body 0x44E9C40 reads flags at 0, carried entity reference at +4, optional item selector +0x14, arrays +0x28/30/38, conditional destination +0x40 and +0x54/70; dispatch 0x44EA642 uses registration type 40 (SCRIPT_TASK_DROP_ENTITY). A restricted typed adapter supplies exactly one presently carried entity in a host-owned 128-byte aligned record, zero optional pointers/flags, and refuses arbitrary pointer/scalar addresses. Only this basic drop task is exposed; not an instantaneous inventory mutation or all drop variants. Live test outstanding.
**Sources:** ViceHook 1794606036 / rage.tools a8b3491 / Savior.

**Limitations:** Only first carried entity. No external pointers or optional drop fields. Raw table retains entity,any. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
