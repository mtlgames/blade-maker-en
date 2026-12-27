# Fonts

Every font or glyph sheet the build reads ends up inside the released patch, so its licence must allow that. One row
per file; a font with no known licence doesn't go into a release.

| File | Source (URL, version) | Licence | Redistributable in a patch | Used for | Changes made |
|---|---|---|---|---|---|
| fonts/MedievalSharp.ttf | https://github.com/google/fonts/tree/main/ofl/medievalsharp | SIL OFL 1.1 (fonts/MedievalSharp-OFL.txt) | Yes | Location cards 6800-6821 and card 6000, drawn as bitmaps (tools/gfx.py) | None |
| tools/letters.py | Original bitmap drawings for this project, v1 | Project-original, no third-party assets | Yes | All printable ASCII | Pairs in a 14 px cell with a half-cell pad for odd lengths |
