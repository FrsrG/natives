## VEHICLE static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `GetVehiclePresetMakeItem(int)->int`.
Previous binding: `N_0xb5f440fbedebc47e(int)->int`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** Exact 4A870F0 reads DWORD and writes DWORD; 4AAA790->3817E20 searches preset table14A922F18 by DWORD +20, type1, walks item list with 32EA800 filter type39 and 4E682E0; 32EA830 copies item hash +10, absent returns 0.
**Sources:** Savior f4edfbbd290aa0caccdec5beb94b25c8539cd86d / ViceHook 0x4A870F0 / rage.tools _GetVehiclePresetMakeItem.

**Limitations:** Static classification only. Original aliases retained. Use named API for corrected widths. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
