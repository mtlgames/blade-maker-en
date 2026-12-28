-- Log every string the game draws, for the text coverage: "TEXT <hex>" per string, once a run.
-- <hex>: script number * 0x10000 + offset of the text in the file, or the RAM address for a string of the EXE or an
-- overlay (tools/tour.py turns both into ids). The two text routines are 0x80014870 and 0x80014E38, string in a0.
-- An overlay copies its strings to the stack first, so those are caught where the code loads their address (a hook on
-- reads of the string made every run five times slower).
local function half(a) local m = PCSX.getMemPtr() return m[a % 0x200000] + m[a % 0x200000 + 1] * 256 end
local function reg(name) return tonumber(PCSX.getRegisters().GPR.n[name]) % 0x100000000 end

local DESCRIPTIONS = 0x800ED000  -- where the item screens load file 19990
local SCRIPT_SIZE = 0xB000
-- the instruction that loads the string's address: {word there, the string's id}. All overlays load at the same
-- place, so the word tells whether this is the right one.
local OVERLAY = {
  [0x800C88A4] = {0x244E4564, 0x800C4564}, [0x800CA768] = {0x244B4654, 0x800C4654},  -- 19995
  [0x800C52EC] = {0x24434448, 0x800C4448}, [0x800C810C] = {0x26738120, 0x800C4684},  -- 19998
  [0x800C88AC] = {0x244346C4, 0x800C46C4}, [0x800CBB70] = {0x24434528, 0x800C4528},
  [0x800CBCA0] = {0x24434588, 0x800C4588}, [0x800CBDE0] = {0x244345E8, 0x800C45E8},
}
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
for pc, string in pairs(OVERLAY) do
  L.on_exec(pc, function()
    if half(pc) + half(pc + 2) * 65536 == string[1] then log(string[2]) end
  end)
end
