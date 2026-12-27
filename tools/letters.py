"""Original 5-pixel Blade Maker Latin font and two-letters-per-cell encoding."""

# Rows, leftmost pixel = 16. Base 32: G = 10000, H = 10001, V = 11111.
# Two top margin rows, nine to baseline and two for descenders.
ROWS = {
    ' ': '', '!': '444444004', '"': 'AAA', '#': '0AAVAAVAA', '$': '4FLKE5LU4',
    '%': '09LL248LLI', '&': '8KKA8LIID', "'": '444',
    '(': '244888442', ')': '844222448', '*': '004LEEL4', '+': '00044V44',
    ',': '00000006648', '-': '00000V', '.': '000000066', '/': '11224488G',
    '0': 'EHHJLPHHE', '1': '4CK44444E', '2': 'EH11248GV', '3': 'UH112611U',
    '4': '226AAIV22', '5': 'VGGU111HE', '6': '68GGUHHHE', '7': 'V11224488',
    '8': 'EHHHEHHHE', '9': 'EHHHF112C', ':': '000660066', ';': '00066006648',
    '<': '001248421', '=': '000V00V', '>': '00G84248G', '?': 'EH1124404',
    '@': 'EHHNNNNGE',
    'A': '4AAHHVHHH', 'B': 'UHHHUHHHU', 'C': 'EHHGGGHHE', 'D': 'SIHHHHHIS',
    'E': 'VGGGUGGGV', 'F': 'VGGGUGGGG', 'G': 'EHHGGNHHE', 'H': 'HHHHVHHHH',
    'I': 'E4444444E', 'J': '7222222IC', 'K': 'HHIKOKIHH', 'L': 'GGGGGGGGV',
    'M': 'HRRLLHHHH', 'N': 'HHPPLJJHH', 'O': 'EHHHHHHHE', 'P': 'UHHHUGGGG',
    'Q': 'EHHHHHLIE1', 'R': 'UHHHUKIHH', 'S': 'EHHGE1HHE', 'T': 'V44444444',
    'U': 'HHHHHHHHE', 'V': 'HHHHHAAA4', 'W': 'HHHHLLLRA',
    'X': 'HHAA4AAHH', 'Y': 'HHAA44444', 'Z': 'V11248GGV',
    '[': 'E8888888E', '\\': 'GG8844221', ']': 'E2222222E', '^': '4AH',
    '_': '000000000V', chr(96): '842',
    'a': '000E1FHHF', 'b': 'GGGUHHHHU', 'c': '000EHGGHE',
    'd': '111FHHHHF', 'e': '000EHVGGE', 'f': '348U88888',
    'g': '000FHHHHF1E', 'h': 'GGGUHHHHH', 'i': '040C4444E', 'j': '0206222222C',
    'k': 'GGGHIKSIH', 'l': 'C44444443', 'm': '000QLLLLH', 'n': '000UHHHHH',
    'o': '000EHHHHE', 'p': '000UHHHHUGG', 'q': '000FHHHHF11', 'r': '000MPGGGG',
    's': '000FGE11U', 't': '088U88883', 'u': '000HHHHHF', 'v': '000HHHAA4',
    'w': '000HHLLLA', 'x': '000HA44AH', 'y': '000HHHHHF1E', 'z': '000V248GV',
    '{': '344484443', '|': '444444444', '}': 'O4442444O', '~': '00009M',
}
PAD = 95


def bitmap():
    assert set(ROWS) == set(map(chr, range(32, 127)))
    result = bytearray()
    for code in range(32, 127):
        rows = ROWS[chr(code)]
        assert len(rows) <= 11 and (rows or code == 32)
        result.extend(int(c, 32) for c in '00' + rows.ljust(14, '0'))
    return bytes(result) + bytes(16)


def encode(text):
    """Printable ASCII -> pairs. A0-CF isn't a Japanese lead. Never emit a zero byte."""
    out = bytearray()
    for i in range(0, len(text), 2):
        a = ord(text[i]) - 32
        b = ord(text[i + 1]) - 32 if i + 1 < len(text) else PAD
        if not 0 <= a < PAD or not 0 <= b < PAD + int(i + 1 == len(text)):
            raise ValueError(f'non-printable or non-ASCII in {text!r}')
        out.extend((0xA0 + a // 2, 0x40 + (a % 2) * 96 + b))
    return bytes(out)


def decode(data):
    """Pairs and original ASCII directives (for checking inserted text)."""
    out = []
    it = iter(data)
    for hi in it:
        if hi < 128:
            out.append(chr(hi))
        else:
            lo = next(it)
            assert 0xa0 <= hi <= 0xcf and lo >= 64
            a, b = divmod(lo - 64, 96)
            out.append(chr(32 + (hi - 0xa0) * 2 + a))
            if b != PAD:
                out.append(chr(32 + b))
    return ''.join(out)
