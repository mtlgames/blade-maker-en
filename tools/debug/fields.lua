-- Day-one probes for fields whose normal consumers need story flags.
-- Replace just the source pointer and exclusive end; retain native sizes, sprites and projection.
local function half(a)
  local m = PCSX.getMemPtr()
  a = a % 0x200000
  return m[a] + 256 * m[a + 1]
end
local function word(a) return half(a) + half(a+2)*65536 end
local function redirect(r, first, last)
  r.a0, r.a1 = first, last
  L.log(string.format("field %08x..%08x",first,last))
end
L.on_exec(0x80014e38, function()
  local r = PCSX.getRegisters().GPR.n
  local from = tonumber(r.ra) % 0x100000000
  if half(0x800937a6) == 2530 and from == 0x800cd3c8 then
    -- Merchant's goods column. Script 12530 indexed row 13 (first furnishing).
    local base = word(0x800924a8)
    redirect(r,base+half(base+26),base+half(base+28))
  elseif half(0x800937a6) == 1310 and from == 0x800c86b0 then
    -- Same fixed name slot. No verified retail caller of the enemies' name bytes.
    redirect(r,0x8004d5e0,0x8004d5f0)
  end
end)
