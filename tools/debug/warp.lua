-- Debug warp: from a cold boot, start a new game and swap its first script for the scene asked for.
--   python -X utf8 tools/skill.py emu.py DISC --out work/qa/warp --debugger --frames 4200 \
--       --script tools/debug/warp.lua --var "SCENE='1310'"
-- SCENE:
--   "<script>[.<entry>]"  script = BM.BIN id - 10000, entry = index in the file's entry table (0 = start of code).
--                         The game's loader 0x80019F9C(a0 = script, a1 = entry) does the load.
--   "<script>[.<entry>]_via<host>"  start <host>, close its first box, then run the game's own "go to script" op
--                         (0x65): for scripts that rely on their caller to have set up the screen.
--   "title[_label]"       no new game: the title menu and what hangs off it.
--   "<script>_<label>"    a menu inside a scene: the input is ROUTES[SCENE] below.
-- A warped scene runs with a new game's flags, party and day (docs/re/debug.md).
-- Options (--var): WKEYS="300 -;6 circle" input after the warp (default: ROUTES[SCENE]); SCENE_FLAG/SCENE_VAL
-- (passed by scene_states.py); NOBOOT=1 leaves the pad to emu.py's --route.

local LOAD = 0x80019F9C      -- load script a0, entry a1
local CUR = 0x800937A6       -- u16: number of the loaded script
local OP_MESSAGE = 0x800185E8  -- op 0x97; it returns once the box is closed
local OP_WAIT = 0x80018464     -- op 0x92, after a message
local NEW_GAME = 2000        -- the script a new game starts with
local SETTLE, PAGE_WAIT = VIEW_SETTLE or 100, 160

-- Input a scene needs after its warp to show what it is there for.
local function presses(n, step) return string.rep(";" .. step, n) end
local DOWN = "6 down;30 -"
-- 1310, the Sunday home: close its box, then triangle opens the home menu
local HOME = "300 -;6 circle;200 -;6 circle;200 -;6 triangle;100 -"
local SYSTEM_MENU = HOME .. presses(4, DOWN) .. ";6 circle;150 -"
-- a workshop script: close its greeting until its own menu is up
local BENCH = "300 -" .. presses(3, "6 circle;200 -") .. ";6 circle;100 -;6 circle;200 -"
-- new game at "from day 2": the shop's first sale, up to its command menu
local SALE = "300 -;6 circle;90 -;6 down;40 -;6 circle;100 -" .. presses(150, "6 circle;45 -")
local ROUTES = {
  ["800"] = "300 -" .. presses(4, "6 circle;300 -"),
  ["1310_home_menu"] = HOME,
  ["1310_stock_category"] = HOME .. presses(2, DOWN) .. ";6 circle;200 -",
  ["1310_stock_list"] = HOME .. presses(2, DOWN) .. ";6 circle;200 -;6 circle;200 -",
  ["1310_shop_figures"] = HOME .. presses(3, DOWN) .. ";6 circle;200 -",
  ["1310_system_menu"] = SYSTEM_MENU,
  ["1310_save"] = SYSTEM_MENU .. presses(2, DOWN) .. ";6 circle;300 -",
  -- on a blank card (card.py): pick slot 1, let the game make its blocks, save (tools/debug/check.py)
  ["1310_save_write"] = SYSTEM_MENU .. presses(2, DOWN) .. ";6 circle;200 -;6 circle;200 -;6 circle;200 -;6 circle;300 -"
    .. ";6 circle;200 -;" .. DOWN .. presses(4, "6 circle;500 -"),
  ["1310_leave_menu"] ="300 -;6 circle;200 -;6 circle;200 -;40 left;100 -",
  ["1320_send_via2090"] = BENCH .. ";6 circle;200 -;6 circle;200 -",
  ["1330_forge_category_via2090"] = BENCH .. ";6 circle;200 -",
  ["1330_forge_list_via2090"] = BENCH .. ";6 circle;200 -;6 circle;200 -",
  ["1330_forge_detail_via2090"] = BENCH .. ";6 circle;200 -;6 circle;200 -;6 circle;200 -",
  ["1340_mix_menu_via2090"] = BENCH .. ";6 circle;200 -",
  ["2000_sale_menu"] = SALE,
  ["2000_sale_recommend"] = SALE .. ";30 -;6 up;60 -;6 circle;200 -",
  -- title menu: START / CONTINUE / OPTION
  ["title"] = "6 start;400 -;6 start;400 -;6 start;200 -",
  ["title_continue"] = "6 start;400 -;6 start;400 -;6 start;200 -;" .. DOWN .. ";6 circle;300 -",
  ["title_option"] = "6 start;400 -;6 start;400 -;6 start;200 -;" .. DOWN .. ";" .. DOWN .. ";6 circle;300 -",
}
-- the shop-visit aftermath scripts open with a fade and wait for the button
for n = 2031, 2081, 10 do
  ROUTES[n == 2031 and "2031" or n .. "_via2090"] = "300 -" .. presses(3, "6 circle;150 -")
end

local function byte(a) return PCSX.getMemPtr()[a % 0x200000] end
local function half(a) return byte(a) + byte(a + 1) * 256 end
local function reg(name) return tonumber(PCSX.getRegisters().GPR.n[name]) % 0x100000000 end
-- the script VM: buffer base at *gp, u16 pc at gp+0x140
local function vm_base() local gp = reg("gp") return half(gp) + half(gp + 2) * 65536 end
local function vm_pc() return half(reg("gp") + 0x140) end
local function poke(a, bytes)
  local m = PCSX.getMemPtr()
  for i = 1, #bytes do m[a % 0x200000 + i - 1] = bytes:byte(i) end
end
local function le(v) return string.char(v % 256, math.floor(v / 256) % 256) end

local scene = SCENE and tostring(SCENE) or ""
local title = scene:match("^title") ~= nil
local want, entry, goto_want, goto_entry
if scene ~= "" and not title then
  local rest, host = scene:match("^(.+)_via(%d+)$")
  local s, e, label = (rest or scene):match("^(%d+)%.?(%d*)(.*)$")
  want, entry = tonumber(s), tonumber(e) or 0
  if not want or not (label == "" or label:match("^_")) then error("warp.lua: bad SCENE " .. scene) end
  if host then want, entry, goto_want, goto_entry = tonumber(host), 0, want, entry end
end

local warped = want == nil
local loaded = -1
local keys = WKEYS or ROUTES[scene]

local function play_keys()
  if not keys then return end
  for frames, k in tostring(keys):gmatch("(%d+)%s+([%w%+%-]+)") do L.press(k, tonumber(frames)) end
end

L.on_exec(LOAD, function()
  local a0, a1 = reg("a0") % 0x10000, reg("a1") % 0x10000
  if not warped and a0 == NEW_GAME then
    local n = PCSX.getRegisters().GPR.n
    n.a0, n.a1 = want, entry
    a0, a1 = want, entry
    warped = true
    L.log(string.format("WARP %d.%d frame %d", want, entry, L.frame))
    if not goto_want then play_keys() end
  end
  L.log(string.format("script %d.%d frame %d", a0, a1, L.frame))
end)

-- String viewer (tools/debug/view.py): write VIEW's synthetic script over the host's, then shoot and page through
-- its message ops (SHOWS: the offset of each 0x97 in it).
local view, shows = nil, {}
if VIEW then
  local f = assert(io.open(VIEW, "rb"))
  view = f:read("*a")
  f:close()
  local list = assert(io.open(SHOWS, "r"))
  for off in list:read("*a"):gmatch("%d+") do shows[#shows + 1] = tonumber(off) end
  list:close()
end

-- Host scenes (the viewer and "_via"): close the host's first box, then take over at the wait op after it,
-- when its window, background and fade are up.
if BAZAAR then
  L.on_exec(0x8001a00c, function()
    if not warped then return end
    local base = vm_base()
    local start = half(base)
    poke(base + start, "\250\153\100" .. le(start + 1))
  end)
end
local takeover = view ~= nil or goto_want ~= nil
if ORDER then takeover = true end
local taken, closeAt = false, nil
local seen, showAt, pressAt = 0, nil, nil
if takeover then
  L.on_exec(OP_WAIT, function()
    if not warped or taken then return end
    if ORDER then
      -- Completion screen. Queue one Akagi with zero days remaining.
      poke(0x8009b8d8, le(0) .. le(0))
      poke(vm_base() + 2, "\235\153\100\003\000")
    elseif view then
      poke(vm_base(), view)
    else
      poke(vm_base() + 2, "\101" .. le(goto_want) .. le(0) .. le(goto_entry) .. le(0))
    end
    poke(reg("gp") + 0x140, le(2))
    taken = true
    L.log("TAKEOVER frame " .. L.frame)
    if goto_want then play_keys() end
  end)
  local function showing()  -- the pc is just past the opcode
    if not warped then return end
    if not taken then
      closeAt = closeAt or L.frame + SETTLE
    elseif view and shows[seen + 1] == vm_pc() - 1 then
      seen = seen + 1
      showAt = L.frame
    end
  end
  L.on_exec(OP_MESSAGE, showing)
  if VIEW then L.on_exec(0x80018530, showing) end  -- 96, choice
end

if LESSON then
  local started = false
  L.on_exec(0x800ca918, function()
    if half(CUR) == 9010 and not started then
      PCSX.getRegisters().GPR.n.v0 = 1
      started = true
    end
  end)
end
if WEEKLY then
  L.on_exec(0x800c71d8, function()
    if half(CUR) == 1310 and L.frame >= 4200 then PCSX.getRegisters().GPR.n.s1 = 1 end
  end)
  L.on_exec(0x800c5d48, function()
    if half(CUR) == 1310 then
      PCSX.getRegisters().GPR.n.v0 = 1  -- daily -> weekly even on day one
      poke(0x8009382c, string.rep(le(65535), 3))
    end
  end)
end
local last
L.on_frame(function(n)
  if LISTS and warped and half(CUR) == 1310 then
    poke(0x80093774, le(1)) -- 19995:800c5b84, show party and customer lists
  end
  -- close the host's first box (a second press when the first only completed the text)
  if closeAt and not taken and n >= closeAt and (n - closeAt) % PAGE_WAIT == 0 then L.press("circle", 6) end
  if showAt and n == showAt + SETTLE then
    L.shot(string.format("v%04d.png", seen - 1))
    if seen == #shows then L.stop() else L.press("circle", 6) end
    pressAt = n
  elseif pressAt and showAt < pressAt and n == pressAt + PAGE_WAIT then
    L.press("circle", 6)  -- the box wanted a second press
    pressAt = n
  end
  -- new game: START past the movie and title card, circle on the menu's START entry (both, in turn: the title's
  -- timing differs from run to run)
  if not warped and not NOBOOT and n >= 1500 and (n - 1500) % 200 == 0 then
    L.press((n - 1500) % 400 == 0 and "start" or "circle", 6)
  end
  if title and n == 1 then
    L.press("-", 1499)
    play_keys()
  end
  local cur = half(CUR)
  if cur ~= loaded then
    loaded = cur
    L.log(string.format("current %d frame %d", cur, n))
  end
  if SCENE_FLAG then
    local ok = warped and byte(SCENE_FLAG) == SCENE_VAL
    if ok ~= last then
      L.log((ok and "SCENE_OK " or "SCENE_FAIL ") .. scene .. " frame " .. n)
      last = ok
    end
  end
end)
