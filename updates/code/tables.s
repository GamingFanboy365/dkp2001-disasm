@ FIX "ram-tables" (updates build, ours): the game's tables with our entries added, and
@ Rare's races without pylons, made in RAM at boot from the ROM's own data.
@
@ Rusty needs a row in a few of Rare's tables (sprites, palettes, voices, sound effects,
@ the character select's voices). Inserting entries into the tables in the ROM would move
@ everything after them, so the updates patch would have to carry most of the ROM. Instead
@ the tables stay where they are: at boot each is copied into RAM with our entries after it,
@ and the code that reads them is pointed at the copy (the "ram-tables" lines in asm/src).
@
@ The same goes for Rare's six races that lose their pylons (updates/courses/rare): their
@ object lists are made in RAM at boot from the lists in the ROM, so no copy of Rare's data
@ is in the patch. tools/course_convert.py writes, per course, only our part: the hidden
@ checkpoints that replace the pylons, and the sizes needed to lay the list out.
@
@ EWRAM above the game's .bss is never used (AgbMain clears it, then nothing touches it),
@ and these buffers are .bss after the game's own. The copies are made right after AgbMain's
@ clear, in place of its call to AGBPrintInit (which is then called).

	.section .bss
	.balign 4
tab_sprites_x:		.space	(tab_palettes - tab_sprites) + 2 * 8
tab_palettes_x:		.space	(tab_classes - tab_palettes) + 2 * 4
player_voice_fx_x:	.space	(D_0806f824 - player_voice_fx) + 64
samplist_x:		.space	(tune_list - vgroup127_samplist) + 8 * 4
sel_voice_a_x:		.space	(D_084d7ee8 - D_084d7edc) + 4
sel_voice_b_x:		.space	(D_084d7ef4 - D_084d7ee8) + 4

	.section .fixes, "ax", %progbits
	.thumb
	.balign 4

@ Called from AgbMain (through fix_updates_boot in object.c.s) in place of AGBPrintInit.
updates_boot_far:
	push	{r4-r7, lr}
	ldr	r3, 9f
1:	ldmia	r3!, {r0, r1, r2}		@ from, to, bytes (a multiple of 4)
	cmp	r2, #0
	beq	3f
2:	ldmia	r0!, {r4}
	stmia	r1!, {r4}
	subs	r2, #4
	bgt	2b
	b	1b
3:	ldr	r7, 8f
4:	ldmia	r7!, {r0, r1, r2}		@ our recipe, Rare's list, the list in RAM
	cmp	r0, #0
	beq	5f
	bl	build_course
	b	4b
5:	ldr	r3, 7f
	bl	call_r3				@ AGBPrintInit()
	pop	{r4-r7}
	pop	{r0}
	bx	r0
call_r3:
	bx	r3
	.balign 4
7:	.word	AGBPrintInit+1
8:	.word	rare_course_recipes
9:	.word	boot_copies

boot_copies:
	.word	tab_sprites, tab_sprites_x, tab_palettes - tab_sprites
	.word	rusty_sprite_rows, tab_sprites_x + (tab_palettes - tab_sprites), 2 * 8
	.word	tab_palettes, tab_palettes_x, tab_classes - tab_palettes
	.word	rusty_palette_rows, tab_palettes_x + (tab_classes - tab_palettes), 2 * 4
	.word	player_voice_fx, player_voice_fx_x, D_0806f824 - player_voice_fx
	.word	rusty_voice_row, player_voice_fx_x + (D_0806f824 - player_voice_fx), 64
	.word	vgroup127_samplist, samplist_x, tune_list - vgroup127_samplist
	.word	rusty_samples, samplist_x + (tune_list - vgroup127_samplist), 8 * 4
	.word	D_084d7edc, sel_voice_a_x, D_084d7ee8 - D_084d7edc
	.word	rusty_sel_voice_a, sel_voice_a_x + (D_084d7ee8 - D_084d7edc), 4
	.word	D_084d7ee8, sel_voice_b_x, D_084d7ef4 - D_084d7ee8
	.word	rusty_sel_voice_b, sel_voice_b_x + (D_084d7ef4 - D_084d7ee8), 4
	.word	0, 0, 0

@ Our entries: what follows each table's copy.
rusty_sprite_rows:
	.word	__spr_rusty			@ sprite 126: Rusty's plane (updates/art/rusty)
	.byte	0x02, 0x00, 0x5c, 0x00
	.word	__spr_rusty_head		@ sprite 127: his racer icon
	.byte	0x00, 0x00, 0x5d, 0x00
rusty_palette_rows:
	.word	__pal_rusty			@ palette 92: his plane
	.word	__pal_rusty_head		@ palette 93: his racer icon
rusty_voice_row:
	@ character 6, Rusty: power-up the crow; happy the cheer, the whoop, the yee-haw;
	@ hit the brawk; random hits two squawks (updates/sound/rusty)
	.word	105, 106, 107, 108, 109, 110, 111, 0, 0, 0, 0, 0, 0, 0, 0, 0
rusty_samples:
	.word	rusty_crow_inf			@ effect 105
	.word	rusty_cheer_inf			@ 106
	.word	rusty_whoop_inf			@ 107
	.word	rusty_yeehaw_inf		@ 108
	.word	rusty_brawk_inf			@ 109
	.word	rusty_squawk1_inf		@ 110
	.word	rusty_squawk2_inf		@ 111
	.word	rusty_cluck_inf			@ 112
rusty_sel_voice_a:
	.hword	105, 0				@ the character select: his crow
rusty_sel_voice_b:
	.hword	112, 0				@ and a cluck

@ build_course(r0 recipe, r1 Rare's object list in the ROM, r2 the new list in RAM)
@ The recipe (course_convert.py): hwords base (the new entry table's size), Rare's list's
@ size, our entries' size, our records' size; then our entries (the checkpoints and the
@ end marker, their offsets already counted from the new list's start); then our records.
@ The new list: an entry for each of Rare's objects but the pylons (types 52-56), offsets
@ moved past the new table; our entries; Rare's whole list as it is; our records.
build_course:
	push	{r4-r7, lr}
	ldrh	r3, [r0, #0]			@ base
	movs	r4, r2				@ where the next entry goes
	movs	r5, r1				@ Rare's next entry
1:	ldrh	r6, [r5, #0]			@ its record's offset (0: the end)
	cmp	r6, #0
	beq	3f
	ldrh	r7, [r1, r6]			@ the record's type
	subs	r7, #52
	cmp	r7, #4
	bls	2f				@ a pylon: left out
	adds	r7, r6, r3
	strh	r7, [r4, #0]
	ldrh	r7, [r5, #2]
	strh	r7, [r4, #2]
	ldrh	r7, [r5, #4]
	strh	r7, [r4, #4]
	ldrh	r7, [r5, #6]
	strh	r7, [r4, #6]
	adds	r4, #8
2:	adds	r5, #8
	b	1b
3:	movs	r5, r0
	adds	r5, #8				@ our entries
	ldrh	r6, [r0, #4]
	bl	copy_bytes			@ r4 is now the new list + base
	push	{r5}
	movs	r5, r1				@ Rare's whole list
	ldrh	r6, [r0, #2]
	bl	copy_bytes
	ldrh	r6, [r0, #2]
	lsrs	r6, r6, #1
	bcc	4f
	movs	r6, #0				@ an odd size: a zero keeps our records hword-aligned
	strb	r6, [r4, #0]
	adds	r4, #1
4:	pop	{r5}				@ our records
	ldrh	r6, [r0, #6]
	bl	copy_bytes
	pop	{r4-r7}
	pop	{r0}
	bx	r0

@ copy r6 bytes from r5 to r4 (both advance); uses r7
copy_bytes:
	cmp	r6, #0
	beq	2f
1:	ldrb	r7, [r5, #0]
	strb	r7, [r4, #0]
	adds	r5, #1
	adds	r4, #1
	subs	r6, #1
	bne	1b
2:	bx	lr
