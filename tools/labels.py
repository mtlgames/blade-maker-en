"""Room for full English words in the menu overlay (BM.BIN 19998), whose labels are cut from strips of text.

The recipe (0x800C4448) and item (0x800C46C4) screens print a strip of 12 cells per row and cut labels out of it by the
u and width tables below. Japanese STR/DEF/AGL take 3 cells each, English 2, so row 3 also holds "Timed" and row 4
gets room for "Summon" and "Invincible":

    row 3   STR(2) DEF(2) blank(1) Timed(3) AGL(2) Bomb(2)
    row 4   HP Heal(4) Summon(3) Invincible(5)

A boost that lasts a while prints the first 4 cells of the Japanese "invincible for a while"; that cut now shows Timed.

The category list (0x800C4684) copied 60 bytes to the stack before printing. Its columns are 4 cells wide, so the only
limit was the copy: the renderer now reads a longer string placed in the dead copy loop.

The town and world maps (BM.BIN 19995) print the place names into strips of 7 cells and show as many cells of each as
its Japanese name has; `places` writes the English widths into those two tables. The first town place, the player's shop,
has code of its own that squeezes 7 cells to 14 pixels each: it gets the 16 pixels and the centring of the others.
"""
import struct

BASE = 0x800C4428
CATEGORIES = '19998:800c4684'

#   address: (original u16s, new u16s). Entries: STR, DEF, AGL, bomb, HP heal, summon, invincible, up/other
TABLES = {
    0x800C44C8: ((0, 0x30, 0x60, 0x90, 0, 0x40, 0x60, 0x50), (0, 0x20, 0x80, 0xA0, 0, 0x40, 0x70, 0x50)),  # u, recipe
    0x800C44E8: ((0x30, 0x30, 0x30, 0x30, 0x40, 0x20, 0x60, 0x30), (0x20, 0x20, 0x20, 0x20, 0x40, 0x30, 0x50, 0x30)),
    0x800C4710: ((0, 0x30, 0x60, 0x90, 0, 0x40, 0x60, 0xB0), (0, 0x20, 0x80, 0xA0, 0, 0x40, 0x70, 0xB0)),  # u, item
}
#   address: (original, new) instruction words
CODE = {
    0x800C6A18: (0x00C03821, 0x24070030),  # move a3,a2 -> li a3,0x30: width of Timed, recipe
    0x800C6A24: (0x24020060, 0x24020050),  # its u and v
    0x800CA29C: (0x00C03821, 0x24070030),  # the same, item screen
    0x800CA2A8: (0x24020060, 0x24020050),  # u
    0x800CA2B0: (0x2402001C, 0x2402000E),  # v
}
MAPS = 19995
#   the string with the names: (address of its table, the first name with a width there, the Japanese widths)
PLACES = {
    '11300:009a': (0x800C45AC, 1, (2, 3, 2, 1, 3, 3)),
    '11300:00cd': (0x800C462C, 0, (5, 3, 6, 4, 4, 6, 7, 7, 4, 5, 7, 5, 6, 3, 1)),
}
PLACE_CELLS = 7
SHOP = '11300:009a'
SHOP_PITCH = {0x800C9768: (0x00A32823, 0), 0x800C9778: (0x2407000E, 0x24070010)}  # i * 14 -> i * 16; width 14 -> 16
SHOP_X = 0x800C9770  # addiu a1,a1,0xC6: the first cell's x
# The window that asks on the way out of a room (0x800CB228, two rows): its width, 80 pixels, in the calls that save the
# picture, run the menu and put the picture back. "Back to Shop" needs 96, the width of the room menu beside it.
EXIT = {at: (0x24060050, 0x24060060) for at in (0x800CB244, 0x800CB268, 0x800CB2CC, 0x800CB2F0)}

COPY, TEXT, AFTER =0x800C8108, 0x800C8120, 0x800C81D4  # the copy loop, the string's new home, the code after the loop
START, END = 0x800C8200, 0x800C8208  # addiu s3,sp,0x28 (string start); addiu s2,sp,0x64 (string end)


def _words(data, address, old, new, fmt):
    at = address - BASE
    size = struct.calcsize(fmt)
    found = struct.unpack(fmt, data[at:at + size])
    if found != old:
        raise ValueError(f'{address:08x}: expected {old}, found {found}')
    data[at:at + size] = struct.pack(fmt, *new)


def place_widths(english, first):
    """Cells (two letters each) of the place names in a unit's English ({#10}name{@}name...), from name `first` on."""
    names = english.removeprefix('{#10}').split('{@}')[first:]
    out = tuple((len(name) + 1) // 2 for name in names)
    if max(out) > PLACE_CELLS or '{' in ''.join(names):
        raise ValueError(f'place names {names}: {PLACE_CELLS} cells at most')
    return out


def places(data, english):
    """Write the widths of the English place names into the unpacked map overlay. english: {string id: English}."""
    for key, (address, first, old) in PLACES.items():
        _words(data, address, old, place_widths(english[key], first), f'<{len(old)}H')
    for address, (old, new) in (SHOP_PITCH | EXIT).items():
        _words(data, address, (old,), (new,), '<I')
    x =0xBE + (PLACE_CELLS - place_widths(english[SHOP], 0)[0]) * 8  # as the other places are centred
    _words(data, SHOP_X, (0x24A500C6,), (0x24A50000 | x,), '<I')


def patch(data, categories, slot):
    """Edit the unpacked overlay (bytearray) in place. categories: the encoded category list; slot: the bytes of the
    Japanese list's slot, which nothing reads any more and is blanked."""
    old = int(CATEGORIES.split(':')[1], 16) - BASE
    data[old:old + slot] = bytes(slot)
    for address, (old, new) in TABLES.items():
        _words(data, address, old, new, '<8H')
    for address, (old, new) in CODE.items():
        _words(data, address, (old,), (new,), '<I')
    if len(categories) > AFTER - TEXT:
        raise ValueError(f'category list: {len(categories)} bytes, room for {AFTER - TEXT}')
    _words(data, START, (0x27B30028,), (0,), '<I')
    _words(data, END, (0x27B20064,), (0,), '<I')
    data[COPY - BASE:AFTER - BASE] = struct.pack(
        '<6I', 0x3C13800D, 0x26730000 | (TEXT - 0x800D0000) & 0xFFFF,  # s3 = TEXT
        0x26720000 | len(categories),  # s2 = s3 + length
        0x08000000 | (AFTER & 0x0FFFFFFF) >> 2, 0, 0).ljust(AFTER - COPY, b'\0')
    data[TEXT - BASE:TEXT - BASE + len(categories)] = categories
