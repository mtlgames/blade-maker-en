-- Put a chosen string into a window the game opens by itself. After warp.lua:
--   --var ENTRY=33 [--var OF=39]   the string table's entry 33 instead of entry 39 (without OF: instead of any)
--   --var HELP=12                  for a tutorial window: its width in pairs of letters (tools/screens.py HELP)
-- Every string of a script's table (menus, memory card messages, tutorial windows, shop lists) is looked up by
-- 0x8002D3C0, entry number in a0; bit 15 picks another table and is left alone. 0x80030E94 opens a tutorial window:
-- entry in the low byte of a0, width in a3.
--   --var REPLACE=<offset> --var GO=<offset>   overwrite the instruction there with a jump (op 0x64) once the scene is
-- loaded: into a menu that needs a walk through a room. Offsets are of the file on this disc.
local function half(a) local m = PCSX.getMemPtr() return m[a % 0x200000] + m[a % 0x200000 + 1] * 256 end
local function reg(name) return tonumber(PCSX.getRegisters().GPR.n[name]) % 0x100000000 end
local function wanted() return half(0x800937A6) == tonumber((tostring(SCENE):gsub(".*_via.*", "%0"):match("^%d+"))) end

if ENTRY then
  L.on_exec(0x8002D3C0, function()
    local a0 = reg("a0")
    if a0 >= 0x8000 or not wanted() or (OF and a0 ~= OF) then return end
    L.log(string.format("entry %d for %d frame %d", ENTRY, a0, L.frame))
    PCSX.getRegisters().GPR.n.a0 = ENTRY
  end)
end
if HELP then
  L.on_exec(0x80030E94, function() PCSX.getRegisters().GPR.n.a3 = HELP end)
end
if REPLACE then
  local done = false
  L.on_exec(0x8001404C, function()  -- an operand is read: the scene runs
    if done or not wanted() then return end
    done = true
    local gp, m = reg("gp"), PCSX.getMemPtr()
    local at = (half(gp) + half(gp + 2) * 65536 + REPLACE) % 0x200000
    m[at], m[at + 1], m[at + 2] = 0x64, GO % 256, math.floor(GO / 256)
    L.log("jump placed at frame " .. L.frame)
  end)
end
