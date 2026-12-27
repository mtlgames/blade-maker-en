"""PS1 memory card: write a blank formatted one, or edit the game's save on a card.

    python -X utf8 tools/debug/card.py blank OUT.mcd
    python -X utf8 tools/debug/card.py money IN.mcd OUT.mcd GOLD     IN holds a save the game wrote in its first block
"""
import sys
from pathlib import Path

FRAME = 128
SIZE = 128 * 1024
MONEY = (0x2208, 0x22B8)  # block 1 of the save: the slot list's gold, the game state's gold


def seal(frame):
    """The frame with its last byte set to the XOR of the other 127."""
    x = 0
    for b in frame[:FRAME - 1]:
        x ^= b
    return bytes(frame[:FRAME - 1]) + bytes([x])


def blank():
    card = bytearray(SIZE)

    def put(n, head):
        card[n * FRAME:(n + 1) * FRAME] = seal(bytearray(head.ljust(FRAME, b'\0')))

    put(0, b'MC')
    for n in range(1, 16):  # directory: free entry, no next block
        put(n, b'\xa0\0\0\0\0\0\0\0\xff\xff')
    for n in range(16, 36):  # broken-sector list: none
        put(n, b'\xff\xff\xff\xff\0\0\0\0\xff\xff')
    card[63 * FRAME:64 * FRAME] = card[:FRAME]
    return bytes(card)


def set_money(card, gold):
    """The first save slot's gold: the slot list's copy and the game state's."""
    card = bytearray(card)
    for at in MONEY:
        card[at:at + 4] = gold.to_bytes(4, 'little')
    return bytes(card)


def main(argv):
    if len(argv) == 2 and argv[0] == 'blank':
        Path(argv[1]).write_bytes(blank())
    elif len(argv) == 4 and argv[0] == 'money':
        Path(argv[2]).write_bytes(set_money(Path(argv[1]).read_bytes(), int(argv[3])))
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])
