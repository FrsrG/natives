## PED static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `SetPedPartnerMotionOption(entity,bool)->void`.
Previous binding: `N_0xbfaf3d9680faf84a(entity,bool)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** PED 0x4BD9560 Motion +1DC0 partner component virtual +38 bool. Keep behavior unproven.
**Sources:** ViceHook 0x4BD9560 / rage.tools PED/_SetPedKeepPartnerMotion.md / static review.

**Limitations:** Descriptive label. Gameplay unverified. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
