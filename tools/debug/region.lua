-- The region map (op EE) in place of the town map (op ED): after warp.lua with SCENE='1300'. Both ops only differ in
-- the overlay function they call, so the town op's call is pointed at the other one before the scene starts.
local CALL = 0x19A38                      -- jal 0x800C904C, the town map
local REGION = string.char(0x53, 0x26, 0x03, 0x0C)  -- jal 0x800C994C
L.on_frame(function(n)
  if n == 2 or n == 2700 then
    local m = PCSX.getMemPtr()
    for i = 1, 4 do m[CALL + i - 1] = REGION:byte(i) end
    PCSX.invalidateCache()
  end
end)
