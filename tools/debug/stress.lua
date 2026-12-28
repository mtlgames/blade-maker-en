-- Fill the shop: COUNT of every item and material (MATERIALS: another number of those), GOLD in the purse. After
-- warp.lua, from frame 3000 to 3600 (the new game sets its own stock before that, and what the player does later must
-- count).
-- Stock: u16 pairs (?, count) per item from 0x80093988 (item id 6 Akagi first, 64 of them), materials from
-- 0x80093BE0 (40, as many as have names); gold: u32 at 0x80093790.
L.on_frame(function(n)
  if n < 3000 or n > 3600 then return end
  local m = PCSX.getMemPtr()
  local function put(at, value, size)
    for i = 0, size - 1 do m[at + i] = math.floor(value / 256 ^ i) % 256 end
  end
  if COUNT then
    for i = 0, 63 do put(0x93988 + 4 * i + 2, COUNT, 2) end
  end
  if MATERIALS or COUNT then
    for i = 0, 39 do put(0x93BE0 + 4 * i + 2, MATERIALS or COUNT, 2) end
  end
  if GOLD then put(0x93790, GOLD, 4) end
end)
