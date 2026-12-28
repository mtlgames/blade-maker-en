-- Go to another instruction of the scene once its first message is closed: after warp.lua, with
-- --var JUMP=<offset in this disc's file> and a press of circle in WKEYS. The script then runs on from there (the
-- credits, op 8F, at the end of an ending script).
local done = false
L.on_exec(0x80018464, function()  -- op 92, the box is cleared; the script's position is the u16 at gp + 0x140
  local gp = tonumber(PCSX.getRegisters().GPR.n.gp) % 0x200000
  local m = PCSX.getMemPtr()
  if done or m[0x937A6] + m[0x937A7] * 256 ~= tonumber(SCENE:match("^%d+")) then return end
  done = true
  m[gp + 0x140], m[gp + 0x141] = JUMP % 256, math.floor(JUMP / 256)
  L.log("jumped at frame " .. L.frame)
end)
