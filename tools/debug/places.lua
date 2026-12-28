-- Walk the town map's name plate through every place, 150 frames each from frame 3600: after warp.lua, SCENE='1300'.
-- The cursor reaches some places only on certain days; the plate is drawn from the place number passed to
-- 19995:800c9348, so that is what changes.
L.on_exec(0x800C9348, function()
  if L.frame >= 3600 then
    PCSX.getRegisters().GPR.n.a0 = math.floor((L.frame - 3600) / 150) % 7
  end
end)
