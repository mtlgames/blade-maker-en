-- Show any item on the stock and recipe screens: from frame FROM on, Akagi's record is a copy of item ITEM's.
-- After warp.lua: --script tools/debug/item.lua --var ITEM=51 --var FROM=3980   (51 Red Potion ... 69 Music Player:
-- the order of the 32-byte records at 0x8004E524, characters first; name, type, stats and effect are in the record).
-- FROM must fall while the list with Akagi is open: earlier, the list leaves out what is no katana. The stock screen
-- also gets the item's own id, so its picture, description and special cases are the item's.
local RECORDS, AKAGI = 0x4E524, 6
local PICK = 0x800CB038  -- 19998, the stock list's circle button: v1 = the id about to be shown
local record, now
L.on_frame(function(n)
  now = n
  if n < FROM then return end
  local m = PCSX.getMemPtr()
  if not record then
    record = {}
    for i = 0, 31 do record[i] = m[RECORDS + 32 * ITEM + i] end
  end
  for i = 0, 31 do m[RECORDS + 32 * AKAGI + i] = record[i] end
end)
L.on_exec(PICK, function()
  if not now or now < FROM then return end
  local r = PCSX.getRegisters().GPR.n
  L.log("item id " .. r.v1)
  r.v1 = r.v1 + ITEM - AKAGI
end)
