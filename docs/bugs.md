# Blade Maker 1.0 playtests

BIN SHA-1 `93c4f8b55937d117d634208b8f180cf786db3b29`. Three playtesters used PCSX-Redux and
`play.py` to sample each chapter from a fresh scene warp. These were short, independent sessions
with new-game flags. They don't establish that every branch can be reached in a continuous game.
Reports, step logs, PNGs and states are in `work/qa/rc/chNN/`, except chapter 06 in `work/qa/maprc/ch06/`.

| Chapter | Warp | Last step | Tested |
|---|---|---|---|
| 01 | 1310_home_menu | 0010 | Stock List through Akagi, Shop Report, System and text speed |
| 02 | 2000 | 0009 | Chose From the prologue and read the Tower introduction |
| 03 | 2030 | 0008 | Street argument and speaker change after the camera pan |
| 04 | 2090 | 0008 | Chose Hear him out and followed Reuter's briefing |
| 05 | 2400 | 0007 | Velda's advice on the morning after repayment |
| 06 | 2500 | 0007 | Cycled town destinations, entered Church and met the priest |
| 07 | 2600_via2090 | 0009 | Velda on pricing and regulars, then the end of the isolated routine |
| 08 | 3500 | 0008 | Anita asked for the village chief |
| 09 | 3530 | 0007 | Delivered the Blaster and discussed damage to the ruins |
| 10 | 4500 | 0009 | Merchants waiting for the adventurer from Daland |
| 11 | 5500 | 0010 | Eimie's ammunition costs, transition into battle and HP display |
| 12 | 6500 | 0009 | Crave asked about the missing children |
| 13 | 7500 | 0009 | Lasting questioned Bren at the docks |
| 14 | 8500 | 0008 | Ford questioned a soldier about the attack and the alliance |

## Findings

- [x] Chapter 07, steps 0004–0009 (waived: same result on the Japanese disc). After Velda's
  last line the shop stayed on screen without a prompt. Replayed the inputs on a Japanese
  cold warp, allowing two additional advances for Japanese line scrolling. Both stop at the
  same empty shop scene (`work/qa/rc/aligned07.png`). This isolated subroutine has no normal
  caller. Progress from a regular shop visit was not tested.
- [x] Reuter's final accounts (waived: D14 preserves the original formatting). Values over
  9,999 G can lose zeros. Identified in the code, unseen in these sessions.

No other issues reported.
