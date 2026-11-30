@ Dark Tower's graphics (updates patch, ours): the props (build_props.py) and Baron
@ Blackout (../boss/build_boss.py), in the game's sprite format, each with its palette.
	.section .fixes, "ax", %progbits
	.macro	dt_sprite name, file
	.balign 16
__spr_dt_\name:
	.incbin	"updates/art/darktower/\file\().bin"
	.balign 4
__pal_dt_\name:
	.incbin	"updates/art/darktower/\file\()_pal.bin"
	.endm
	dt_sprite lamp, lamp
	dt_sprite turret, turret
	dt_sprite socket, socket
	dt_sprite spark, spark
	dt_sprite core, core
	dt_sprite orb, orb
	.balign 16
__spr_baron:
	.incbin	"updates/art/boss/boss.bin"
	.balign 4
__pal_baron:
	.incbin	"updates/art/boss/boss_pal.bin"
