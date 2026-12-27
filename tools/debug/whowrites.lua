-- Log the first PCs that write a RAM range: --var ADDR=0x800e2040 (find the routine that fills a buffer).
local seen, count = {}, 0
L.on_write(ADDR, ADDR + 1, function()
  local pc = L.pc()
  if not seen[pc] and count < 12 then
    seen[pc] = true
    count = count + 1
    local r = PCSX.getRegisters().GPR.n
    L.log(string.format("write %08x pc=%08x ra=%08x a0=%08x a1=%08x a2=%08x", ADDR, tonumber(pc), tonumber(r.ra),
      tonumber(r.a0), tonumber(r.a1), tonumber(r.a2)))
  end
end)
