-- The customer of a sale asks for the item CARD: after warp.lua, SCENE='2000_sale_menu'. CARD = kind * 256 + number:
-- its picture and drawn name are number % 12 of image 510 + 10 * kind + number / 12 (kind 0 weapons, 1 armour,
-- 2 supplies and gear).
L.on_exec(0x80024428, function()
  L.log(string.format("card %d -> %d, frame %d", tonumber(PCSX.getRegisters().GPR.n.s6) % 65536, CARD, L.frame))
  PCSX.getRegisters().GPR.n.s6 = CARD
end)
