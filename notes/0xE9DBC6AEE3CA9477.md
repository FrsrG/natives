## VEHICLE static native review · @FrsrG · 2026-12-25

**Missing binding implemented for an existing hash.** Proposed descriptive scripting binding: `GetShopTypesForVehicleItem(int)->int[]`.
Previous binding: `N_0xe9dbc6aee3ca9477(int,any)->void`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** Exact 4A85D10->4AACA30: DWORD item key lookup in table14A922F20, type1, uses info+B8 bitset. Loops idx 0..43 only, appends each set bit index via 0E5EEE0; descriptor+6C bit1 (byte mask 1), +70==4 selects DWORD copy, count+8/capacity+C/stride+10/data+28. Existing nonnull array reset via3DE0440; capacity44 prevents grow/allocator branch; 14A2360 writes same pointer back. Host-owned bounded descriptor/output, no caller pointers or engine allocation on proven path. Lua returns list; C# int[]. Runtime untested.
**Sources:** Savior 5c3258e2a1a0aa3b89e6ceb0ea0794034b97d704 / ViceHook 0x4A85D10 / rage.tools _GetShopTypesForVehicleItem.

**Limitations:** Only the one-key form is accepted on both paths. Legacy output slot is rejected. Build-specific fixed capacity, no in-game test. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
