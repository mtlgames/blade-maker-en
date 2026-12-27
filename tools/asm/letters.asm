.psx
.open "SLPS_017.95", 0x8000f800

; Both the dialogue and menu sprite paths use this lookup.
.org 0x8001d4e4
    j pairLookup
    nop

; Dialogue advance. The ring's reader still points at the glyph just printed.
.org 0x8001a750
    j advance
    nop

; Unused end of the level 2 kanji (beyond E7FC).
.org 0x80079e00
.area 0x1e0
pairLookup:
    srl t0,a0,8
    addiu t0,t0,-0xa0
    sltiu t1,t0,48
    bnez t1,pair
    andi t2,a0,0xff
    addiu sp,sp,-0x18
    j 0x8001d4ec
    addiu v0,a0,0x7ec0
pair:
    sll t0,t0,1
    sltiu t1,t2,0xa0
    bnez t1,even
    addiu t2,t2,-0x40
    addiu t0,t0,1
    addiu t2,t2,-96
even:
    sll t0,t0,4
    sll t2,t2,4
    lui t3,0x8007
    ori t3,t3,0xa000
    addu t0,t0,t3
    addu t2,t2,t3
    addiu v0,t3,-32
    move t4,v0
    addiu t5,v0,26
row:
    lbu t6,0(t0)
    lbu t7,0(t2)
    sll t6,t6,11
    sll t7,t7,4
    or t6,t6,t7
    srl t7,t6,8
    sb t7,0(t4)
    sb t6,1(t4)
    addiu t0,t0,1
    addiu t2,t2,1
    addiu t4,t4,2
    bne t4,t5,row
    nop
    jr ra
    nop

advance:
    lhu t0,0x22(gp)
    lui t1,0x8009
    sll t0,t0,3
    addu t1,t1,t0
    lhu t2,0x2a4a(t1)
    addiu v0,v0,14
    srl t0,t2,8
    addiu t0,t0,-0xa0
    sltiu t0,t0,48
    beqz t0,full
    andi t2,t2,0xff
    addiu t0,zero,0x9f
    beq t2,t0,half
    addiu t0,zero,0xff
    bne t2,t0,full
    nop
half:
    addiu v0,v0,-7
full:
    j 0x8001a758
    addu v1,v1,v0
.endarea
.org 0x8007a000
.incbin "letters.dat"
.close
