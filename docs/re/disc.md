# Disc, archive, compression

## Prior work
No earlier English patch or format notes found (two web searches: ブレイドメーカー, then ブレードメーカー + SLPS-01795).

## Files (verified: dumpsxiso)
| File | Size | What |
|---|---|---|
| `SLPS_017.95` | 741,376 | PS-X EXE, loads at 0x80010000, entry 0x80033118: code, font, some strings |
| `BM.BIN` | 21,424,128 | the one data archive: scripts, images, sound |
| `BMK_10.STR` | 33,900,032 | opening movie, 320x240, 97 s, with XA audio. Frames show only the English logo and English book text (verified by ffmpeg contact sheet). No speech detected in 96.75 s of audio by faster-whisper small with Japanese selected and VAD enabled (16 kHz mono). |
| `DUMMY.WAV` | 42,336,126 | padding (guess: name and size) |

`tools/skill.py str2352.py IN OUT` turns the extracted STR into 2352-byte sectors so ffmpeg reads it.

## BM.BIN (verified: `tools/bmarc.py`, every file loads; the game's loads match the ids)
`u16 0, u16 count (991), u32[2]`, then `count` entries `(u32 id, u32 first sector, u32 size)`, sector = 2048 bytes,
files back to back. The loader at 0x8001E864 takes `a0` = group base, `a1` = number, `a2` = destination, and loads id
`a0 + a1` (verified: hook log `tools/debug/loads.lua`; for the ids passed as `a0=10000, a1=2000` it reads 12000).

| Ids | Content |
|---|---|
| 1-9999 | TIM images (sprites, backgrounds, CGs, UI), almost all packed |
| 10000-19994 | script bytecode (165 files), all the dialogue and menus |
| 19995-19999 | code overlays loaded at 0x800C4428 (19995 and 19998 hold menu strings, 19999 the movie path) |
| 30000s | VAB sound banks |
| 40000s, 50000s | sound data and sequences (guess: magic bytes) |
| 60000-62999 | preload bundles: `u16 0, u16 n`, `(id, offset)` pairs, holding packed copies of images above. **A redrawn image must be replaced in these copies too.** |

## Rebuild (verified: `tools/build.py --identity`, byte-identical)
`dumpsxiso` -> `bmarc.pack` (header 12 bytes kept, table ends with a zero entry, files sector-aligned and zero
padded) -> `mkpsxiso` 2.30. The staged tree is what gets packed (checked with a marker file).

## LZ (verified: `tools/bmlz.py`, `tests/test_lz.py`)
Magic `9d 89 69 6b 65 00`; format in the module docstring. Unpacker in the EXE: 0x8001F648 (called at 0x8001EEF8 after
the magic check). The Python decoder matches the game's RAM byte for byte (file 12000) and consumes all 818 packed
files exactly. One header size is off by one against its output (id printed by the test).
`bmlz.compress` packs tighter than the original; it emits no self-overlapping match, like the original packer (the
game's copy loop at 0x80020010 is byte by byte, so one would also work). The u16 at header offset 8 is never read by
the unpacker: keep the original's. A file whose magic doesn't match is copied as is (0x8001EF08), so storing a file
unpacked also works (from the code; not tried in game).

## Load addresses (verified: hook log)
Script files load at 0x800E2000. The stock detail path also reads file 19990 at 0x800ED000 (trace
0x80014E38 with a0=800ED0D0, entry 1 offset D0). Reserve 0xB000 bytes for the script and 0x3000 for
descriptions before the preload at 0x800F0000. The largest original story file is 22,901 bytes (12600). Images load at
0x801C0000 or 0x80140000.

## Free space
- Disc: BM.BIN can grow. Rebuild the image and rewrite both the archive table and preload bundles.
  In 60000..62999 the header is eight bytes with count at +2 including itself. Then (u32 id, u32 byte
  offset) pairs to count*8. Entries are four-byte aligned, ending with 59999 DUMMY. Nine copies of
  scripts in 60000, 62010 and 62030 load in preference to standalone files. Verified by the originally
  Japanese 1310 warp on the first marker disc and English after updating the bundle offsets and payloads.
- EXE: the kanji glyph tables (0x80052764-0x8007ACD4, ~165 KB) are unused once no kanji is drawn (guess until a marker
  build). Zero runs: 1.9 KB at 0x8000F87B, 1 KB at 0x8007B0E0, 4 KB at 0x8007B96D (candidates only: trap-byte test
  before use). The 200 KB of zeros from 0x800925AF is runtime data (guess), not free.
