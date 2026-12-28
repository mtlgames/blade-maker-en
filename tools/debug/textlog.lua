-- Log every string the game draws, for the text coverage: "TEXT <hex>" per string, once a run.
-- <hex>: script number * 0x10000 + offset of the text in the file, or the RAM address for a string of the EXE or an
-- overlay (tools/tour.py turns both into ids). The two text routines are 0x80014870 and 0x80014E38, string in a0.
-- An overlay copies its strings to the stack first, so those are caught when their first byte is read.
local function half(a) local m = PCSX.getMemPtr() return m[a % 0x200000] + m[a % 0x200000 + 1] * 256 end
local function reg(name) return tonumber(PCSX.getRegisters().GPR.n[name]) % 0x100000000 end

local DESCRIPTIONS = 0x800ED000  -- where the item screens load file 19990
local SCRIPT_SIZE = 0xB000
local OVERLAY = {0x800C4448, 0x800C4528, 0x800C4564, 0x800C4588, 0x800C45E8, 0x800C4654, 0x800C8120, 0x800C46C4}
local seen = {}

local function log(at)
  if seen[at] then return end
  seen[at] = true
  L.log(string.format("TEXT %x", at))
end

local function drawn()
  local from, gp = reg("a0"), reg("gp")
  local base = half(gp) + half(gp + 2) * 65536
  if from >= base and from < base + SCRIPT_SIZE then
    log(half(0x800937A6) * 65536 + from - base)
  elseif from >= DESCRIPTIONS and from < DESCRIPTIONS + 0x3000 then
    log(19990 * 65536 + from - DESCRIPTIONS)
  else
    log(from)
  end
end
L.on_exec(0x80014870, drawn)
L.on_exec(0x80014E38, drawn)
for _, at in ipairs(OVERLAY) do
  L.on_read(at, at, function() log(at) end)
end
