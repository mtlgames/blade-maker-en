-- Observe renderer arguments, window and error traps alongside warp.lua.
local function reg(r) return tonumber(PCSX.getRegisters().GPR.n[r]) % 0x100000000 end
local function b(a) return PCSX.getMemPtr()[a % 0x200000] end
local function h(a) return b(a) + 256*b(a+1) end
local function log(s) L.log(string.format("%d %s", L.frame,s)) end
L.on_exec(0x80020644,function()
  log(string.format("ASSERT %08x from %08x",reg("a0"),reg("ra")))
end)
L.on_exec(0x8002d3c0,function()
  local sp=reg("sp")
  log(string.format("entry %d from %08x stack %04x %04x %04x %04x %04x %04x",reg("a0"),reg("ra"),h(sp+0x10),h(sp+0x14),h(sp+0x18),h(sp+0x1c),h(sp+0x20),h(sp+0x24)))
end)
local last
for _,pc in ipairs({0x80014870,0x80014e38,0x8001cd00,0x8001d39c,0x8001c7d0,0x8001e864}) do
  L.on_exec(pc,function()
    local a=reg('a0')
    local key=tostring(pc)..reg('ra')
    if key~=last or pc==0x80014870 or pc==0x8001e864 then
      log(string.format("%08x from %08x %08x %08x %08x %08x win %d,%d %dx%d step %d",pc,reg("ra"),a,reg("a1"),reg("a2"),reg("a3"),h(0x9375c),h(0x9375e),h(0x93760),h(0x93762),h(0x93764)))
    end
    last=key
  end)
end
L.on_frame(function(n)
  if n>2800 and n%100==0 then log(string.format("pc %08x ra %08x script %04x",L.pc(),reg('ra'),h(reg('gp')+0x140))) end
end)
