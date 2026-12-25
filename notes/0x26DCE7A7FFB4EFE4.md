## TASK static native review · @FrsrG · 2026-12-25

**Existing binding corrected.** Proposed descriptive scripting binding: `TaskVehicleTransferInventoryItem(int ped,int vehicle,uint selector,int inventoryId,uint guid0,uint guid1,uint guid2,uint guid3)->bool; raw table retained, typed host requires eight arguments`.
Previous binding: `N_0x26dce7a7ffb4efe4(entity,any,int,any,any)->bool`. The underlying native ID is unchanged.

**Evidence (read from the game code, Xbox Series build 1.0.2.1, PE timestamp 1794606036):** Build registration 44CA490 TASK 6 cells. 44D58C0 copies 96 bytes, forces +4=2 at 44D5987 and uses same builder 44D5D90 and dispatcher 44D60B0 as storage. Reuse ordinary reference +10/+18, mode2 +34, selector +C, others zero. Inventory ID int, required item GUID four script uint32 words via 10FF7B0, both converted halves checked 44D59C5/59D1. Inventory and item lookup before 1794CB0 removal at 44D5A24, flag 1. Fifth argument accessed at 44D5C05 only in type2 branch, null check C19 skips converter C26, converted halves checked C2B/C33 before applying. Use aligned all-zero 16B second GUID to represent absence. Reference TASK/_TaskVehicleTransferInventoryItem.md reports two calls and same-struct fallback. Preflight existing IsEntityAPed, IsEntityAVehicle and InventoryGetInventoryIdFromPed.
**Sources:** ViceHook 1794606036 / rage.tools / vehicle.

**Limitations:** Removes item before task dispatch. False does not imply rollback. Restricted to positive ID matching ped, supplied four-word GUID in script order, no second item. No guarantee of gameplay outcome. Review required before integration. The binding name is descriptive, not a confirmed original Rockstar symbol. Runtime behavior and multiplayer visibility have not been tested.
