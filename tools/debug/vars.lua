-- Hold script variables at a value, for screens a new game's state leaves empty. After warp.lua:
--   --script tools/debug/vars.lua --var "VARS={[230]=0,[231]=1}" [--var VARS_FROM=2815]
-- Variable n is the u16 at 0x80093758 + 2n. 230-237: where each character stands on the town and world maps (7: not
-- there), from 19995:800c9ab8.
-- FLAG=86 sets one of the story's yes/no flags (bits at 0x800930F8, read by 0x8001A094): 86 is the Music Player.
L.on_frame(function(n)
  if n < (VARS_FROM or 2815) then return end
  local m = PCSX.getMemPtr()
  if FLAG then
    local at, bit = 0x930F8 + math.floor(FLAG / 8), 2 ^ (FLAG % 8)
    if math.floor(m[at] / bit) % 2 == 0 then m[at] = m[at] + bit end
  end
  for v, value in pairs(VARS or {}) do
    local at = 0x93758 + 2 * v
    m[at], m[at + 1] = value % 256, math.floor(value / 256)
  end
end)
