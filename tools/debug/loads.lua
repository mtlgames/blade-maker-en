-- Log every file load (0x8001e864: a1 = BM.BIN file id, a2 = destination) and dump RAM at DUMP_AT frames.
-- emu.py ... --debugger --script tools/debug/loads.lua --var "DUMP_AT={3000,5000}" (dumps land in the --out folder)
local function reg(n) return tonumber(PCSX.getRegisters().GPR.n[n]) end

L.on_exec(0x8001e864, function()
  L.log(string.format("load id=%d dest=%08x a0=%x a3=%x ra=%08x", reg("a1") % 0x10000, reg("a2"), reg("a0"), reg("a3"), reg("ra")))
end)

L.on_frame(function(n)
  for _, f in ipairs(DUMP_AT or {}) do
    if n == f then L.dump_ram(OUT .. "ram" .. f .. ".bin") end
  end
end)
