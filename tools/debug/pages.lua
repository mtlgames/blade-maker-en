-- Read a scene (or a viewer block) page by page: after warp.lua, with --var PAGES=1.
-- The game draws sprite 0x8B, the little sword, whenever a text window waits for the button: at the end of a message
-- and at each full window. This shoots the page then, and presses circle. A choice is shot and its first option taken
-- (PICK=n: the n-th, counted from 0).
-- Shots: p<script>_<offset of the message's first string, hex>_<page>.png, choices c<script>_<offset of op 96>.png,
-- screens that wait without the sword w<script>_<frame>.png.
-- textlog.lua, loaded beside it, logs the strings drawn.
-- STOP_AT=<offset>: end the run at that instruction (the viewer's last). STAY=1: end it when another script loads.
-- IDLE=n: end it after n frames without a page or a choice.
-- LAST=<offset>: the scene's last instruction, an op 92: end there. Such a script is the tail of another one; entered
-- by itself it runs on into garbage and crashes the emulator, on the original disc too (2100).

local function byte(a) return PCSX.getMemPtr()[a % 0x200000] end
local function half(a) return byte(a) + byte(a + 1) * 256 end
local function reg(name) return tonumber(PCSX.getRegisters().GPR.n[name]) % 0x100000000 end
local function pc() return half(reg("gp") + 0x140) end
local function script() return half(0x800937A6) end

local SWORD = 0x8B

local key, open, page = nil, false, 0
local waitAt, choiceAt, choiceKey, lastAt
local drawAt  -- a message being drawn: mode 0 waits for the button without the sword (location cards)
local started = VIEW == nil
local ended = false

L.on_exec(0x800184CC, function()  -- op 95, a string joins the message
  if not open then
    key = string.format("%d_%04x", script(), pc() - 1)
    open, page = true, 0
  end
end)
L.on_exec(0x800185E8, function()  -- op 97, the message is drawn
  open = false
  drawAt = L.frame
  if STOP_AT and started and pc() - 1 == STOP_AT then L.stop() end
end)
L.on_exec(0x80018464, function()  -- op 92, the box is cleared
  started, drawAt = true, nil
  if LAST and pc() - 1 == LAST and script() == tonumber((tostring(SCENE):match("^%d+"))) then
    if not ended then L.log("the script's last instruction") end
    ended = true
    local at = (reg("gp") + 0x140) % 0x200000  -- the run ends with this frame: stay on this instruction till then
    PCSX.getMemPtr()[at], PCSX.getMemPtr()[at + 1] = LAST % 256, math.floor(LAST / 256)
    L.stop()
  end
end)
L.on_exec(0x8001F040, function()
  if reg("a0") % 0x10000 == SWORD and not waitAt then waitAt = L.frame end
end)
L.on_exec(0x8002188C, function()
  if reg("a0") % 0x10000 == SWORD then waitAt = nil end
end)
L.on_exec(0x80018530, function()  -- op 96, a choice
  choiceKey = string.format("c%d_%04x", script(), pc() - 1)
  choiceAt = L.frame
  open = false
end)
if STAY then
  local first
  L.on_exec(0x80019F9C, function()
    local want = tonumber((tostring(SCENE):match("^%d+")))
    local a0 = reg("a0") % 0x10000
    if first and a0 ~= want then L.log("leaves for " .. a0) L.stop() end
    if a0 == want then first = true end
  end)
end

L.on_frame(function(n)
  if waitAt then
    local t = n - waitAt
    if t == 8 and key then  -- the last letters are on screen a few frames after the sword
      L.shot(string.format("p%s_%d.png", key, page))
      L.log(string.format("PAGE %s_%d %d %d %d %d", key, page, half(0x8009375C), half(0x8009375E), half(0x80093760),
        half(0x80093762)))
      page = page + 1
      lastAt = n
    end
    if t >= 9 and (t - 9) % 40 == 0 then L.press("circle", 4) end
  end
  if waitAt then drawAt = nil end
  if drawAt and n - drawAt == 240 then
    L.shot(string.format("w%d_%04d.png", script(), n))
    L.press("circle", 6)
    drawAt, lastAt = n, n
  end
  if choiceAt then
    local t = n - choiceAt
    if t == 30 then
      L.shot(choiceKey .. ".png")
      for _ = 1, PICK or 0 do L.press("down", 6) L.press("-", 20) end
      L.press("circle", 6)
      choiceAt, lastAt = nil, n
    end
  end
  if n == 3500 then lastAt = lastAt or n end  -- the warp is over by then
  if IDLE and lastAt and n - lastAt > IDLE then L.log("idle, pc " .. string.format("%04x", pc())) L.stop() end
end)
