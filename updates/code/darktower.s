@ FIX "dark-tower" (updates build, ours): Dark Tower (level 12), the last task of Back to
@ the Light, made playable. Rare drew the arena and placed 25 objects of six types (21-26)
@ whose code isn't in this build; tab_types gives those types our classes (data/rodata.s),
@ and types 19 and 20, unused, are our gloom orb and our boss. New design, not a
@ restoration: Rare's intent for these objects isn't known.
@
@ The task: the tower has put out the island's lights. Dixie relights the eight lamps round
@ it (type 24) by shooting them, while four turrets (21) fire gloom orbs at her (a shot
@ stuns a turret for a while) and four dark sockets (22) now and then snuff the nearest
@ lamp she has lit. With all eight lit, the four cables round the core (26) fizzle out, the
@ core (25) opens and Baron Blackout flies out of it in the Snuffer (type 20): twenty hits
@ bring him down and the task is won (FINISH). Three hits on Dixie and it's lost (RETIRE):
@ the lives are the dogfight's (updates/code/dogfight.s), shown by the strike counter. Her
@ plane always has the cannon. The computer planes take no part: they're hidden.
@ Graphics: updates/art/darktower (props) and updates/art/boss (the Baron).

	.section .bss
	.balign 4
dt_state:	.space	24
	.equ	DT_PHASE, 0			@ 0 lamps, 1 the core opens, 2 the Baron, 3 he's down, 4 won
	.equ	DT_TIMER, 4
	.equ	DT_BOSS, 8			@ his object
	.equ	DT_HP, 12			@ hits left on him
	.equ	DT_HIDDEN, 16			@ the computer planes have been hidden

	.section .fixes, "ax", %progbits
	.thumb
	.balign 4

	.equ	DARK_TOWER_LEVEL, 12
	.equ	TYPE_CANNON, 9			@ a cannon salvo (act_weapon_cannon)
	.equ	TYPE_ORB, 19
	.equ	TYPE_BOSS, 20
	.equ	TYPE_LAMP, 24
	.equ	SPR_LAMP, 128			@ updates/code/tables.s: our sprites
	.equ	SPR_TURRET, 129
	.equ	SPR_SOCKET, 130
	.equ	SPR_SPARK, 131
	.equ	SPR_CORE, 132
	.equ	SPR_ORB, 133
	.equ	SPR_BARON, 134
	.equ	DT_LAMPS, 8
	.equ	DT_SOCKET_PERIOD, 2880		@ each socket snuffs every 48 s (one of the four every 12 s)
	.equ	DT_BOSS_HP, 20
	.equ	DT_BOSS_SHUDDER, 24		@ frames after a hit when shots pass through him
	.equ	DT_CX, 512			@ the core, in whole units
	.equ	DT_CZ, 512
	.equ	DT_RADIUS, 330			@ the Baron's circle
	.equ	ORB_SPEED, 0x380		@ units per frame, 8.8
	.equ	ORB_LIFE, 110
	.equ	ORB_HIT2, 20 * 20		@ squared distance at which an orb hits Dixie
	.equ	TURRET_RANGE2, 360 * 360
	.equ	TUNE_BARON, 16			@ updates/music/baron.py
	.equ	SFX_FRAZZLE, 52
	.equ	SFX_SHOOT2, 45
	.equ	SFX_LOCK_CLUNK, 70
	.equ	SFX_LIGHT_ON_OFF, 79
	.equ	SFX_GHOSTIE_HIT, 87
	.equ	SFX_EGGSPLODE, 92
	.equ	SFX_PULSE6, 96
	.equ	SFX_EVIL_LAUGH, 97
	.equ	O_FLAGS, 0
	.equ	O_TYPE, 2
	.equ	O_X, 32
	.equ	O_Y, 36
	.equ	O_Z, 40
	.equ	O_VX, 44
	.equ	O_VY, 48
	.equ	O_VZ, 52
	.equ	O_HEADING, 60
	.equ	O_SPR, 68
	.equ	O_A, 80				@ our per-object state
	.equ	O_B, 84
	.equ	O_C, 88
	.equ	O_D, 92
	.equ	OBJECTS, 128			@ objectv: 128 objects of 208 bytes
	.equ	OBJECT_SIZE, 208

@ r0 = 1 on Dark Tower, else 0. Uses r0 only.
	.thumb_func
dt_mode:
	ldr	r0, =game_level
	ldr	r0, [r0, #0]
	cmp	r0, #DARK_TOWER_LEVEL
	bne	1f
	movs	r0, #1
	bx	lr
1:	movs	r0, #0
	bx	lr

@ r0 = 1 where hits cost lives (a dogfight or Dark Tower). Uses r0 and r1.
	.thumb_func
df_lives_mode:
	push	{lr}
	bl	df_mode
	cmp	r0, #0
	bne	1f
	bl	dt_mode
1:	pop	{r1}
	bx	r1

@ r0 = 1 while the task is on (the race monitor's state is "racing"). Uses r0, r1.
	.thumb_func
dt_fighting:
	ldr	r0, =monitor
	ldr	r0, [r0, #0]
	ldr	r0, [r0, #MON_STATE]
	cmp	r0, #MON_RACING
	bne	1f
	movs	r0, #1
	bx	lr
1:	movs	r0, #0
	bx	lr
	.ltorg

dt_bx_r3:
	bx	r3

@ r0 = object: r0 = its spr_info entry. Uses r0, r1.
	.thumb_func
dt_spr:
	adds	r0, #O_SPR
	ldrh	r0, [r0, #0]
	lsls	r0, r0, #4
	ldr	r1, =spr_info
	adds	r0, r0, r1
	bx	lr

@ r0 = object, r1 = frame. Uses r0-r2.
	.thumb_func
dt_frame:
	adds	r2, r1, #0
	adds	r0, #O_SPR
	ldrh	r0, [r0, #0]
	lsls	r0, r0, #4
	ldr	r1, =spr_info
	adds	r0, r0, r1
	strh	r2, [r0, #12]
	bx	lr

@ r0 = sound effect. Uses r0-r3.
	.thumb_func
dt_sound:
	push	{lr}
	movs	r1, #127
	movs	r2, #128
	lsls	r2, r2, #10
	ldr	r3, =audio_new_fx+1
	bl	dt_bx_r3
	pop	{r0}
	bx	r0
	.ltorg

@ r0, r1 = objects: r0 = their squared distance in whole units. Uses r0-r3.
	.thumb_func
dt_dist2:
	push	{r4, lr}
	ldr	r2, [r0, #O_X]
	ldr	r3, [r1, #O_X]
	subs	r2, r2, r3
	asrs	r2, r2, #8
	muls	r2, r2
	ldr	r3, [r0, #O_Y]
	ldr	r4, [r1, #O_Y]
	subs	r3, r3, r4
	asrs	r3, r3, #8
	muls	r3, r3
	adds	r2, r2, r3
	ldr	r3, [r0, #O_Z]
	ldr	r4, [r1, #O_Z]
	subs	r3, r3, r4
	asrs	r3, r3, #8
	muls	r3, r3
	adds	r0, r2, r3
	pop	{r4}
	pop	{r1}
	bx	r1

@ Common set-up: r0 = object, r1 = sprite, r2 = scale (256 = full size). Flags 1 (it runs
@ in races), its sprite with its palette, its hit cylinder from the sprite, frame 0, our
@ state cleared.
	.thumb_func
dt_setup:
	push	{r4, r5, lr}
	adds	r4, r0, #0
	adds	r5, r2, #0
	movs	r0, #1
	strh	r0, [r4, #O_FLAGS]
	adds	r0, r4, #0
	movs	r2, #3
	ldr	r3, =obj_setup_sprite+1
	bl	dt_bx_r3
	adds	r0, r4, #0
	bl	dt_spr
	ldrh	r1, [r0, #8]
	movs	r2, #64
	orrs	r1, r2
	strh	r1, [r0, #8]
	strh	r5, [r0, #6]
	adds	r0, r4, #0
	ldr	r3, =obj_calc_bcylinder+1
	bl	dt_bx_r3
	movs	r0, #0
	str	r0, [r4, #O_A]
	str	r0, [r4, #O_B]
	str	r0, [r4, #O_C]
	str	r0, [r4, #O_D]
	pop	{r4, r5}
	pop	{r0}
	bx	r0
	.ltorg

@ r0 = object: r0 = nonzero if one of Dixie's cannon shots hit it (the shot is used up).
	.thumb_func
dt_shot:
	push	{lr}
	ldr	r3, =ptcl_hit+1
	bl	dt_bx_r3
	pop	{r1}
	bx	r1
	.ltorg

@ ---------------------------------------------------------------- the lamps (type 24)
@ O_A: lit. Dark until a shot lights it (while the lamps are the task); a socket can snuff it.
	.thumb_func
dt_init_lamp:
	push	{lr}
	movs	r1, #SPR_LAMP
	movs	r2, #128
	lsls	r2, r2, #1
	bl	dt_setup
	pop	{r0}
	bx	r0

	.thumb_func
dt_act_lamp:
	push	{r4, lr}
	adds	r4, r0, #0
	ldr	r0, =dt_state
	ldr	r0, [r0, #DT_PHASE]
	cmp	r0, #0
	bne	1f
	ldr	r0, [r4, #O_A]
	cmp	r0, #0
	bne	1f
	bl	dt_fighting
	cmp	r0, #0
	beq	1f
	adds	r0, r4, #0
	bl	dt_shot
	cmp	r0, #0
	beq	1f
	movs	r0, #1
	str	r0, [r4, #O_A]
	movs	r0, #SFX_LIGHT_ON_OFF
	bl	dt_sound
1:	adds	r0, r4, #0
	ldr	r1, [r4, #O_A]
	bl	dt_frame
	pop	{r4}
	pop	{r0}
	bx	r0
	.ltorg

@ ---------------------------------------------------------------- the sockets (type 22)
@ O_A: countdown to the next snuff (staggered by corner). The last second it swells.
	.thumb_func
dt_init_socket:
	push	{r4, lr}
	adds	r4, r0, #0
	movs	r1, #SPR_SOCKET
	movs	r2, #128
	lsls	r2, r2, #1
	bl	dt_setup
	ldr	r0, [r4, #O_X]			@ the corners take turns: x > 512 adds 12 s,
	lsrs	r0, r0, #17			@ z > 512 adds 24 s (one snuff every 12 s in all)
	ldr	r1, =720
	muls	r0, r1
	ldr	r1, [r4, #O_Z]
	lsrs	r1, r1, #17
	ldr	r2, =1440
	muls	r1, r2
	adds	r0, r0, r1
	ldr	r1, =900
	adds	r0, r0, r1
	str	r0, [r4, #O_A]
	pop	{r4}
	pop	{r0}
	bx	r0
	.ltorg

	.thumb_func
dt_act_socket:
	push	{r4, r5, r6, r7, lr}
	adds	r4, r0, #0
	movs	r5, #0				@ frame
	ldr	r0, =dt_state
	ldr	r0, [r0, #DT_PHASE]
	cmp	r0, #0
	bne	9f
	bl	dt_fighting
	cmp	r0, #0
	beq	9f
	ldr	r0, [r4, #O_A]
	subs	r0, #1
	str	r0, [r4, #O_A]
	cmp	r0, #60
	bge	9f
	movs	r5, #1				@ swelling: about to snuff
	cmp	r0, #0
	bgt	9f
	ldr	r0, =DT_SOCKET_PERIOD
	str	r0, [r4, #O_A]
	ldr	r6, =objectv			@ the nearest lit lamp
	movs	r7, #0				@ r7 = it
	ldr	r0, =0x7fffffff
	push	{r0}				@ [sp+4] = its distance
	movs	r0, #OBJECTS
	push	{r0}				@ [sp] = objects left to look at
1:	ldrh	r0, [r6, #O_FLAGS]
	cmp	r0, #0
	beq	2f
	ldrh	r0, [r6, #O_TYPE]
	cmp	r0, #TYPE_LAMP
	bne	2f
	ldr	r0, [r6, #O_A]
	cmp	r0, #0
	beq	2f
	adds	r0, r4, #0
	adds	r1, r6, #0
	bl	dt_dist2
	ldr	r1, [sp, #4]
	cmp	r0, r1
	bhs	2f
	str	r0, [sp, #4]
	adds	r7, r6, #0
2:	adds	r6, #OBJECT_SIZE
	ldr	r0, [sp, #0]
	subs	r0, #1
	str	r0, [sp, #0]
	bne	1b
	add	sp, #8
	cmp	r7, #0
	beq	3f
	movs	r0, #0
	str	r0, [r7, #O_A]			@ snuffed
	movs	r0, #SFX_PULSE6
	bl	dt_sound
	b	9f
3:	movs	r0, #120			@ nothing lit: look again in two seconds
	str	r0, [r4, #O_A]
9:	adds	r0, r4, #0
	adds	r1, r5, #0
	bl	dt_frame
	pop	{r4, r5, r6, r7}
	pop	{r0}
	bx	r0
	.ltorg

@ ---------------------------------------------------------------- the turrets (type 21)
@ O_A: countdown to the next shot; O_B: stunned for this many frames.
	.thumb_func
dt_init_turret:
	push	{r4, lr}
	adds	r4, r0, #0
	movs	r1, #SPR_TURRET
	movs	r2, #128
	lsls	r2, r2, #1
	bl	dt_setup
	ldr	r0, [r4, #O_X]			@ staggered first shots
	ldr	r1, [r4, #O_Z]
	adds	r0, r0, r1
	lsrs	r0, r0, #11
	movs	r1, #127
	ands	r0, r1
	adds	r0, #180
	str	r0, [r4, #O_A]
	pop	{r4}
	pop	{r0}
	bx	r0

	.thumb_func
dt_act_turret:
	push	{r4, r5, lr}
	adds	r4, r0, #0
	movs	r5, #0				@ frame
	bl	dt_fighting
	cmp	r0, #0
	beq	9f
	ldr	r0, =dt_state
	ldr	r0, [r0, #DT_PHASE]
	cmp	r0, #1
	bhs	9f				@ quiet once the core opens: the fight is the Baron's
	ldr	r0, [r4, #O_B]
	cmp	r0, #0
	beq	1f
	subs	r0, #1				@ stunned
	str	r0, [r4, #O_B]
	movs	r5, #1
	b	9f
1:	adds	r0, r4, #0
	bl	dt_shot
	cmp	r0, #0
	beq	2f
	movs	r0, #240			@ shot: stunned for four seconds
	str	r0, [r4, #O_B]
	movs	r5, #1
	movs	r0, #SFX_FRAZZLE
	bl	dt_sound
	b	9f
2:	ldr	r0, [r4, #O_A]
	subs	r0, #1
	str	r0, [r4, #O_A]
	bgt	9f
	movs	r0, #30				@ not in range: look again in half a second
	str	r0, [r4, #O_A]
	ldr	r1, =players
	ldr	r1, [r1, #0]
	adds	r0, r4, #0
	bl	dt_dist2
	ldr	r1, =TURRET_RANGE2
	cmp	r0, r1
	bhs	9f
	adds	r0, r4, #0
	movs	r1, #20				@ from the barrel, 20 units up, at where she is
	movs	r2, #0
	movs	r3, #0
	bl	dt_fire
	ldr	r1, =260			@ every 4.3 s
	str	r1, [r4, #O_A]
9:	adds	r0, r4, #0
	adds	r1, r5, #0
	bl	dt_frame
	pop	{r4, r5}
	pop	{r0}
	bx	r0
	.ltorg

@ ---------------------------------------------------------------- the cables (type 26)
@ Sparking (frames 0/1) while the lamps are the task, then fizzled (frame 2).
	.thumb_func
dt_init_cable:
	push	{lr}
	movs	r1, #SPR_SPARK
	movs	r2, #192
	bl	dt_setup
	pop	{r0}
	bx	r0

	.thumb_func
dt_act_cable:
	push	{r4, lr}
	adds	r4, r0, #0
	movs	r1, #2
	ldr	r0, =dt_state
	ldr	r0, [r0, #DT_PHASE]
	cmp	r0, #0
	bne	1f
	ldr	r0, [r4, #O_A]
	adds	r0, #1
	str	r0, [r4, #O_A]
	lsrs	r1, r0, #2
	movs	r0, #1
	ands	r1, r0
1:	adds	r0, r4, #0
	bl	dt_frame
	pop	{r4}
	pop	{r0}
	bx	r0
	.ltorg

@ ---------------------------------------------------------------- the core (type 25)
@ Sealed (frame 0) until the lamps are lit, then open (1). It runs the task.
	.thumb_func
dt_init_core:
	push	{lr}
	movs	r1, #SPR_CORE
	movs	r2, #192
	lsls	r2, r2, #1
	bl	dt_setup
	ldr	r0, =dt_state			@ a new task
	movs	r1, #0
	movs	r2, #0
1:	str	r1, [r0, r2]
	adds	r2, #4
	cmp	r2, #24
	blo	1b
	pop	{r0}
	bx	r0
	.ltorg

	.thumb_func
dt_act_core:
	push	{r4, r5, r6, r7, lr}
	adds	r4, r0, #0
	ldr	r7, =dt_state
	bl	dt_hide_cpu
	ldr	r1, [r7, #DT_PHASE]
	movs	r0, #0
	cmp	r1, #0
	beq	1f
	movs	r0, #1
1:	adds	r1, r0, #0
	adds	r0, r4, #0
	bl	dt_frame
	bl	dt_fighting
	cmp	r0, #0
	bne	1f
	b	dt_core_out
1:
	.ifdef DT_AUTOPILOT
	bl	dt_autopilot			@ test builds only (see dt_autopilot)
	.endif
	ldr	r0, =monitor			@ the HUD's place: 1st (there is no one else)
	ldr	r0, [r0, #0]
	adds	r0, #MON_PLACE
	movs	r1, #1
	strb	r1, [r0, #0]
	ldr	r0, =players			@ Dixie's cannon (weapon 2), reloaded as soon as
	ldr	r0, [r0, #0]			@ her last salvo is over (a cannon object fires its
	adds	r0, #134			@ ten shots, then frees itself; reloading sooner
	ldrh	r1, [r0, #6]			@ would pile up salvos that, with the particles all
	cmp	r1, #0				@ in use, never finish: the objects run out)
	bne	1f
	ldr	r2, =objectv
	movs	r3, #0
2:	ldrh	r1, [r2, #O_FLAGS]
	cmp	r1, #0
	beq	3f
	ldrh	r1, [r2, #O_TYPE]
	cmp	r1, #TYPE_CANNON
	beq	1f				@ a salvo still firing: not yet
3:	adds	r2, #OBJECT_SIZE
	adds	r3, #1
	cmp	r3, #OBJECTS
	blo	2b
	movs	r1, #2
	strh	r1, [r0, #0]
	movs	r1, #1
	strh	r1, [r0, #6]
	subs	r0, #134
	ldr	r1, [r0, #80]
	movs	r2, #8
	orrs	r1, r2
	str	r1, [r0, #80]
1:	ldr	r0, [r7, #DT_PHASE]
	cmp	r0, #0
	beq	dt_core_lamps
	cmp	r0, #1
	beq	dt_core_opening
	cmp	r0, #3
	beq	dt_core_won
	b	dt_core_out
dt_core_lamps:					@ count the lit lamps
	ldr	r5, =objectv
	movs	r6, #0				@ lit
	movs	r3, #0
1:	ldrh	r0, [r5, #O_FLAGS]
	cmp	r0, #0
	beq	2f
	ldrh	r0, [r5, #O_TYPE]
	cmp	r0, #TYPE_LAMP
	bne	2f
	ldr	r0, [r5, #O_A]
	adds	r6, r6, r0
2:	adds	r5, #OBJECT_SIZE
	adds	r3, #1
	cmp	r3, #OBJECTS
	blo	1b
	cmp	r6, #DT_LAMPS
	blo	dt_core_out
	movs	r0, #1				@ all lit: the core opens
	str	r0, [r7, #DT_PHASE]
	ldr	r0, =monitor			@ and the light gives Dixie a life back
	ldr	r0, [r0, #0]
	adds	r0, #MON_HITS
	ldrb	r1, [r0, #0]
	cmp	r1, #0
	beq	1f
	subs	r1, #1
	strb	r1, [r0, #0]
1:
	movs	r0, #0
	str	r0, [r7, #DT_TIMER]
	movs	r0, #SFX_LOCK_CLUNK
	bl	dt_sound
	b	dt_core_out
dt_core_opening:
	ldr	r0, [r7, #DT_TIMER]
	adds	r0, #1
	str	r0, [r7, #DT_TIMER]
	cmp	r0, #40
	bne	1f
	movs	r0, #SFX_EVIL_LAUGH
	bl	dt_sound
	b	dt_core_out
1:	cmp	r0, #90
	bne	dt_core_out
	movs	r0, #TYPE_BOSS			@ out comes the Baron
	ldr	r3, =obj_new+1
	bl	dt_bx_r3
	adds	r5, r0, #0
	beq	dt_core_out
	ldr	r0, [r4, #O_X]
	str	r0, [r5, #O_X]
	ldr	r0, [r4, #O_Y]
	str	r0, [r5, #O_Y]
	ldr	r0, [r4, #O_Z]
	str	r0, [r5, #O_Z]
	adds	r0, r5, #0
	ldr	r3, =obj_initialise+1
	bl	dt_bx_r3
	movs	r0, #2
	str	r0, [r7, #DT_PHASE]
	movs	r0, #TUNE_BARON			@ his theme takes over from the castle tune
	ldr	r3, =audio_start_tune+1
	bl	dt_bx_r3
	b	dt_core_out
dt_core_won:
	ldr	r0, [r7, #DT_TIMER]
	adds	r0, #1
	str	r0, [r7, #DT_TIMER]
	cmp	r0, #150
	bne	dt_core_out
	movs	r0, #4
	str	r0, [r7, #DT_PHASE]
	ldr	r4, =monitor			@ FINISH, as a won dogfight
	ldr	r4, [r4, #0]
	bl	df_win
dt_core_out:
	pop	{r4, r5, r6, r7}
	pop	{r0}
	bx	r0
	.ltorg

	.ifdef DT_AUTOPILOT
@ Test builds only (make ... EXTRA_DEFSYM=DT_AUTOPILOT; never in the patches): steers the
@ player's plane as a player would, to judge the task's difficulty. It turns toward the
@ nearest dark lamp at least 140 units away, or toward where the Baron will be when a shot reaches him, at most
@ DT_BOT_TURN a frame (the plane turns about 150 with the stick held, 180 with a shoulder
@ button too); the test script holds A and presses B. It doesn't dodge.
	.equ	DT_BOT_TURN, 170
	.thumb_func
dt_autopilot:
	push	{r4, r5, r6, r7, lr}
	ldr	r4, =players
	ldr	r4, [r4, #0]
	ldr	r0, [r4, #120]
	cmp	r0, #0
	bne	9f				@ tumbling: no control
	ldr	r0, =dt_state
	ldr	r1, [r0, #DT_PHASE]
	cmp	r1, #2
	beq	5f
	cmp	r1, #0
	bne	9f
	ldr	r6, =objectv			@ the nearest dark lamp
	movs	r7, #0
	ldr	r0, =0x7fffffff
	push	{r0}
	movs	r0, #OBJECTS
	push	{r0}
1:	ldrh	r0, [r6, #O_FLAGS]
	cmp	r0, #0
	beq	2f
	ldrh	r0, [r6, #O_TYPE]
	cmp	r0, #TYPE_LAMP
	bne	2f
	ldr	r0, [r6, #O_A]
	cmp	r0, #0
	bne	2f
	adds	r0, r4, #0
	adds	r1, r6, #0
	bl	dt_dist2
	ldr	r1, =140 * 140			@ too close to line up (inside the turning circle):
	cmp	r0, r1				@ fly on and come round to it, as a player would
	blo	2f
	ldr	r1, [sp, #4]
	cmp	r0, r1
	bhs	2f
	str	r0, [sp, #4]
	adds	r7, r6, #0
2:	adds	r6, #OBJECT_SIZE
	ldr	r0, [sp, #0]
	subs	r0, #1
	str	r0, [sp, #0]
	bne	1b
	add	sp, #8
	cmp	r7, #0
	beq	9f
	ldr	r5, [r7, #O_X]			@ aim at it
	ldr	r6, [r7, #O_Z]
	b	6f
5:	ldr	r7, [r0, #DT_BOSS]		@ the Baron, led by a shot's flight (distance / 16)
	cmp	r7, #0
	beq	9f
	ldr	r0, [r7, #O_X]			@ r5 = frames of lead: (|dx| + |dz|) / 16
	ldr	r1, [r4, #O_X]
	subs	r0, r0, r1
	bpl	1f
	negs	r0, r0
1:	ldr	r1, [r7, #O_Z]
	ldr	r2, [r4, #O_Z]
	subs	r1, r1, r2
	bpl	2f
	negs	r1, r1
2:	adds	r0, r0, r1
	lsrs	r5, r0, #12
	cmp	r5, #40
	bls	3f
	movs	r5, #40
3:	ldr	r0, [r7, #O_HEADING]
	lsls	r0, r0, #16
	asrs	r0, r0, #16
	adds	r6, r0, #0
	ldr	r3, =__ptr_ram_sin
	ldr	r3, [r3, #0]
	bl	dt_bx_r3
	lsls	r0, r0, #16
	asrs	r0, r0, #16			@ sin * 3.5 units a frame * lead, as 8.8
	movs	r1, #56
	muls	r0, r1
	muls	r0, r5
	asrs	r0, r0, #8
	ldr	r1, [r7, #O_X]
	adds	r0, r0, r1
	push	{r0}
	adds	r0, r6, #0
	ldr	r3, =__ptr_ram_cos
	ldr	r3, [r3, #0]
	bl	dt_bx_r3
	lsls	r0, r0, #16
	asrs	r0, r0, #16
	movs	r1, #56
	muls	r0, r1
	muls	r0, r5
	asrs	r0, r0, #8
	ldr	r1, [r7, #O_Z]
	adds	r6, r0, r1
	pop	{r5}
6:	ldr	r0, [r4, #O_X]			@ r5, r6 = the aim point (8.8)
	subs	r0, r5, r0
	asrs	r0, r0, #8
	ldr	r1, [r4, #O_Z]
	subs	r1, r6, r1
	asrs	r1, r1, #8
	ldr	r3, =__ptr_ram_atan2
	ldr	r3, [r3, #0]
	bl	dt_bx_r3
	ldr	r1, [r4, #O_HEADING]
	subs	r0, r0, r1			@ the turn wanted, as a signed 16-bit angle
	lsls	r0, r0, #16
	asrs	r0, r0, #16
	ldr	r2, =DT_BOT_TURN
	cmp	r0, r2
	ble	7f
	adds	r0, r2, #0
7:	negs	r2, r2
	cmp	r0, r2
	bge	8f
	adds	r0, r2, #0
8:	adds	r1, r1, r0
	lsls	r1, r1, #16
	asrs	r1, r1, #16
	str	r1, [r4, #O_HEADING]
9:	pop	{r4, r5, r6, r7}
	pop	{r0}
	bx	r0
	.ltorg
	.endif

@ The computer planes take no part: out of drawing and collisions (once), and kept on
@ Dixie's plane so their arrows on the HUD map sit under hers. Uses r0-r6.
	.thumb_func
dt_hide_cpu:
	push	{r4, r5, r6, lr}
	ldr	r6, =players
	ldr	r4, [r6, #0]
	movs	r5, #1
1:	lsls	r0, r5, #2
	ldr	r3, [r6, r0]
	cmp	r3, #0
	beq	3f
	ldr	r0, [r4, #O_X]
	str	r0, [r3, #O_X]
	ldr	r0, [r4, #O_Y]
	str	r0, [r3, #O_Y]
	ldr	r0, [r4, #O_Z]
	str	r0, [r3, #O_Z]
	ldr	r0, =dt_state
	ldr	r0, [r0, #DT_HIDDEN]
	cmp	r0, #0
	bne	3f
	push	{r3}
	adds	r0, r3, #0
	ldr	r3, =obj_remove_draw+1
	bl	dt_bx_r3
	pop	{r0}
	ldr	r3, =obj_remove_hit+1
	bl	dt_bx_r3
3:	adds	r5, #1
	cmp	r5, #3
	ble	1b
	ldr	r0, =dt_state
	movs	r1, #1
	str	r1, [r0, #DT_HIDDEN]
	pop	{r4, r5, r6}
	pop	{r0}
	bx	r0
	.ltorg

@ ---------------------------------------------------------------- Baron Blackout (type 20)
@ O_A: his angle round the core; O_B: frames since he came out (he rises first);
@ O_C: countdown to his next volley; O_D: shudder after a hit.
	.thumb_func
dt_init_boss:
	push	{r4, lr}
	adds	r4, r0, #0
	movs	r1, #SPR_BARON
	movs	r2, #160
	lsls	r2, r2, #1
	bl	dt_setup
	movs	r0, #120
	str	r0, [r4, #O_C]
	ldr	r0, =dt_state
	str	r4, [r0, #DT_BOSS]
	movs	r1, #DT_BOSS_HP
	str	r1, [r0, #DT_HP]
	pop	{r4}
	pop	{r0}
	bx	r0
	.ltorg

	.thumb_func
dt_act_boss:
	push	{r4, r5, r6, r7, lr}
	adds	r4, r0, #0
	ldr	r7, =dt_state
	ldr	r0, [r7, #DT_HP]
	cmp	r0, #0
	bne	1f
	b	dt_boss_falling
1:	ldr	r0, [r4, #O_B]
	cmp	r0, #90
	bhs	dt_boss_flying
	adds	r0, #1				@ rising out of the core, turning
	str	r0, [r4, #O_B]
	ldr	r0, [r4, #O_Y]
	adds	r0, #16
	str	r0, [r4, #O_Y]
	ldr	r0, [r4, #O_HEADING]
	movs	r1, #3
	lsls	r1, r1, #8
	adds	r0, r0, r1
	lsls	r0, r0, #16
	asrs	r0, r0, #16
	str	r0, [r4, #O_HEADING]
	b	dt_boss_out
dt_boss_flying:
	ldr	r5, [r4, #O_A]			@ round the core
	adds	r5, #110
	str	r5, [r4, #O_A]
	lsls	r0, r5, #16
	asrs	r0, r0, #16
	ldr	r3, =__ptr_ram_sin
	ldr	r3, [r3, #0]
	bl	dt_bx_r3
	lsls	r6, r0, #16
	asrs	r6, r6, #16			@ sin, 4.12
	lsls	r0, r5, #16
	asrs	r0, r0, #16
	ldr	r3, =__ptr_ram_cos
	ldr	r3, [r3, #0]
	bl	dt_bx_r3
	lsls	r0, r0, #16
	asrs	r0, r0, #16			@ cos
	ldr	r1, =DT_RADIUS
	muls	r0, r1				@ z = 512 + R cos  (4.12 * units >> 4 = 8.8)
	asrs	r0, r0, #4
	movs	r1, #DT_CZ >> 4
	lsls	r1, r1, #12
	adds	r0, r0, r1
	str	r0, [r4, #O_Z]
	ldr	r1, =DT_RADIUS
	muls	r6, r1
	asrs	r6, r6, #4
	movs	r1, #DT_CX >> 4
	lsls	r1, r1, #12
	adds	r6, r6, r1
	ldr	r0, [r4, #O_D]			@ a shudder after a hit
	cmp	r0, #0
	beq	1f
	subs	r0, #1
	str	r0, [r4, #O_D]
	movs	r1, #3
	lsls	r1, r1, #8			@ 3 units one way or the other
	movs	r2, #4
	tst	r0, r2
	beq	2f
	negs	r1, r1
2:	adds	r6, r6, r1
1:	str	r6, [r4, #O_X]
	lsls	r0, r5, #1			@ height: 10 units (planes fly low), bobbing 4
	lsls	r0, r0, #16
	asrs	r0, r0, #16
	ldr	r3, =__ptr_ram_sin
	ldr	r3, [r3, #0]
	bl	dt_bx_r3
	lsls	r0, r0, #16
	asrs	r0, r0, #16
	movs	r1, #4
	muls	r0, r1
	asrs	r0, r0, #4
	movs	r1, #10
	lsls	r1, r1, #8
	adds	r0, r0, r1
	str	r0, [r4, #O_Y]
	movs	r0, #64				@ heading along the circle
	lsls	r0, r0, #8
	adds	r0, r5, r0
	lsls	r0, r0, #16
	asrs	r0, r0, #16
	str	r0, [r4, #O_HEADING]
	bl	dt_fighting
	cmp	r0, #0
	beq	dt_boss_out
	ldr	r0, [r4, #O_D]			@ still shuddering from a hit: shots pass through
	cmp	r0, #0
	bne	3f
	adds	r0, r4, #0			@ hit?
	bl	dt_shot
	cmp	r0, #0
	beq	3f
	movs	r0, #DT_BOSS_SHUDDER
	str	r0, [r4, #O_D]
	ldr	r0, [r7, #DT_HP]
	subs	r0, #1
	str	r0, [r7, #DT_HP]
	bne	2f
	movs	r0, #3				@ down
	str	r0, [r7, #DT_PHASE]
	movs	r0, #0
	str	r0, [r7, #DT_TIMER]
	movs	r0, #SFX_EGGSPLODE
	bl	dt_sound
	b	dt_boss_out
2:	movs	r0, #SFX_GHOSTIE_HIT
	bl	dt_sound
3:	ldr	r0, [r4, #O_C]			@ a volley of three orbs
	subs	r0, #1
	bgt	2f
	movs	r0, #0				@ ready: fires when she's in front of the Snuffer's
2:	str	r0, [r4, #O_C]			@ mouth (within 45 degrees of his heading), so
	bgt	dt_boss_out			@ behind him is the place to be
	ldr	r1, =players
	ldr	r1, [r1, #0]
	ldr	r0, [r1, #O_X]
	ldr	r2, [r4, #O_X]
	subs	r0, r0, r2
	asrs	r0, r0, #8
	ldr	r1, [r1, #O_Z]
	ldr	r2, [r4, #O_Z]
	subs	r1, r1, r2
	asrs	r1, r1, #8
	ldr	r3, =__ptr_ram_atan2
	ldr	r3, [r3, #0]
	bl	dt_bx_r3
	ldr	r1, [r4, #O_HEADING]
	subs	r0, r0, r1
	lsls	r0, r0, #16
	asrs	r0, r0, #16
	bpl	2f
	negs	r0, r0
2:	ldr	r1, =0x2000
	cmp	r0, r1
	bgt	dt_boss_out
	ldr	r0, [r7, #DT_HP]
	movs	r1, #150			@ a volley every 2.5 s
	cmp	r0, #7
	bhi	4f
	movs	r1, #100			@ faster when he's nearly done
4:	str	r1, [r4, #O_C]
	adds	r0, r4, #0
	movs	r1, #0				@ a fan: the middle orb at her, the outer two wide
	ldr	r2, =-0xc00			@ (they catch her only if she turns into them)
	movs	r3, #0
	bl	dt_fire
	adds	r0, r4, #0
	movs	r1, #0
	movs	r2, #0
	movs	r3, #0
	bl	dt_fire
	adds	r0, r4, #0
	movs	r1, #0
	ldr	r2, =0xc00
	movs	r3, #0
	bl	dt_fire
	b	dt_boss_out
dt_boss_falling:				@ spinning down in smoke, then gone
	ldr	r0, [r4, #O_HEADING]
	movs	r1, #8
	lsls	r1, r1, #8
	adds	r0, r0, r1
	lsls	r0, r0, #16
	asrs	r0, r0, #16
	str	r0, [r4, #O_HEADING]
	ldr	r0, [r4, #O_Y]
	ldr	r1, =0x180
	subs	r0, r0, r1
	str	r0, [r4, #O_Y]
	ldr	r1, [r4, #O_B]
	adds	r1, #1
	str	r1, [r4, #O_B]
	movs	r2, #15
	ands	r1, r2
	bne	1f
	movs	r0, #SFX_FRAZZLE
	bl	dt_sound
	ldr	r0, [r4, #O_Y]
1:	movs	r1, #4
	lsls	r1, r1, #8
	cmp	r0, r1
	bgt	dt_boss_out
	movs	r0, #0
	str	r0, [r7, #DT_BOSS]
	adds	r0, r4, #0
	ldr	r3, =obj_free+1
	bl	dt_bx_r3
dt_boss_out:
	pop	{r4, r5, r6, r7}
	pop	{r0}
	bx	r0
	.ltorg

@ ---------------------------------------------------------------- the gloom orbs (type 19)
@ O_A: frames left. They fly straight; one that reaches Dixie costs her a life.
	.thumb_func
dt_init_orb:
	push	{r4, lr}
	adds	r4, r0, #0
	movs	r1, #SPR_ORB
	movs	r2, #128
	lsls	r2, r2, #1
	bl	dt_setup
	movs	r0, #ORB_LIFE
	str	r0, [r4, #O_A]
	pop	{r4}
	pop	{r0}
	bx	r0

	.thumb_func
dt_act_orb:
	push	{r4, lr}
	adds	r4, r0, #0
	ldr	r0, [r4, #O_X]
	ldr	r1, [r4, #O_VX]
	adds	r0, r0, r1
	str	r0, [r4, #O_X]
	ldr	r0, [r4, #O_Y]
	ldr	r1, [r4, #O_VY]
	adds	r0, r0, r1
	str	r0, [r4, #O_Y]
	ldr	r0, [r4, #O_Z]
	ldr	r1, [r4, #O_VZ]
	adds	r0, r0, r1
	str	r0, [r4, #O_Z]
	ldr	r0, [r4, #O_A]
	subs	r0, #1
	str	r0, [r4, #O_A]
	ble	8f
	ldr	r0, [r4, #O_Y]
	cmp	r0, #0
	blt	8f				@ into the ground
	bl	dt_fighting
	cmp	r0, #0
	beq	8f
	ldr	r1, =players
	ldr	r1, [r1, #0]
	ldr	r0, [r1, #120]			@ still tumbling from a hit: it passes through
	cmp	r0, #0
	bne	9f
	adds	r0, r4, #0
	bl	dt_dist2
	ldr	r1, =ORB_HIT2
	cmp	r0, r1
	bhs	9f
	ldr	r0, =players			@ a hit: a life, and she tumbles
	ldr	r0, [r0, #0]
	ldr	r3, =fix_df_hit_far+1
	bl	dt_bx_r3
8:	adds	r0, r4, #0
	ldr	r3, =obj_free+1
	bl	dt_bx_r3
9:	pop	{r4}
	pop	{r0}
	bx	r0
	.ltorg

@ dt_fire(r0 = from, r1 = height above it in units, r2 = angle to the side, r3 = frames of
@ lead): a gloom orb toward where Dixie will be then. Uses r0-r7.
	.thumb_func
dt_fire:
	push	{r4, r5, r6, r7, lr}
	adds	r4, r0, #0
	lsls	r6, r1, #8
	adds	r7, r2, #0
	push	{r3}
	movs	r0, #TYPE_ORB
	ldr	r3, =obj_new+1
	bl	dt_bx_r3
	adds	r5, r0, #0
	bne	1f
	b	8f
1:	ldr	r0, [r4, #O_X]
	str	r0, [r5, #O_X]
	ldr	r0, [r4, #O_Y]
	adds	r0, r0, r6
	str	r0, [r5, #O_Y]
	ldr	r0, [r4, #O_Z]
	str	r0, [r5, #O_Z]
	adds	r0, r5, #0
	ldr	r3, =obj_initialise+1
	bl	dt_bx_r3
	pop	{r3}				@ aim: Dixie + lead frames of her velocity
	push	{r3}
	ldr	r1, =players
	ldr	r1, [r1, #0]
	ldr	r0, [r1, #O_VX]
	muls	r0, r3
	ldr	r2, [r1, #O_X]
	adds	r0, r0, r2
	ldr	r2, [r5, #O_X]
	subs	r0, r0, r2
	asrs	r0, r0, #8			@ dx, units
	ldr	r2, [r1, #O_VZ]
	ldr	r3, [sp, #0]
	muls	r2, r3
	ldr	r3, [r1, #O_Z]
	adds	r2, r2, r3
	ldr	r3, [r5, #O_Z]
	subs	r2, r2, r3
	asrs	r2, r2, #8			@ dz
	ldr	r3, [r1, #O_Y]
	ldr	r1, [r5, #O_Y]
	subs	r3, r3, r1
	asrs	r3, r3, #8			@ dy
	push	{r0, r2, r3}
	adds	r1, r2, #0
	ldr	r3, =__ptr_ram_atan2
	ldr	r3, [r3, #0]
	bl	dt_bx_r3			@ heading to the target
	adds	r0, r0, r7			@ + the spread
	lsls	r6, r0, #16
	asrs	r6, r6, #16
	adds	r0, r6, #0
	ldr	r3, =__ptr_ram_sin
	ldr	r3, [r3, #0]
	bl	dt_bx_r3
	lsls	r0, r0, #16
	asrs	r0, r0, #16
	ldr	r1, =ORB_SPEED
	muls	r0, r1
	asrs	r0, r0, #12
	str	r0, [r5, #O_VX]
	adds	r0, r6, #0
	ldr	r3, =__ptr_ram_cos
	ldr	r3, [r3, #0]
	bl	dt_bx_r3
	lsls	r0, r0, #16
	asrs	r0, r0, #16
	ldr	r1, =ORB_SPEED
	muls	r0, r1
	asrs	r0, r0, #12
	str	r0, [r5, #O_VZ]
	pop	{r0, r2, r3}			@ climb: dy * speed / the distance across
	cmp	r0, #0				@ (|dx| + |dz|, roughly, at least 16)
	bge	2f
	negs	r0, r0
2:	cmp	r2, #0
	bge	3f
	negs	r2, r2
3:	adds	r1, r0, r2
	cmp	r1, #16
	bge	4f
	movs	r1, #16
4:	ldr	r0, =ORB_SPEED
	muls	r0, r3
	swi	6				@ BIOS Div: r0 = r0 / r1
	str	r0, [r5, #O_VY]
	movs	r0, #SFX_SHOOT2
	bl	dt_sound
8:	add	sp, #4				@ the lead
	pop	{r4, r5, r6, r7}
	pop	{r0}
	bx	r0
	.ltorg

@ Our classes, after Rare's in tab_classes_x (updates/code/tables.s): init, act, react, 0
	.balign 4
dt_classes:
	.word	dt_init_boss+1, dt_act_boss+1, 0, 0		@ CLASS_DT_BOSS (type 20)
	.word	dt_init_turret+1, dt_act_turret+1, 0, 0		@ CLASS_DT_TURRET (21)
	.word	dt_init_socket+1, dt_act_socket+1, 0, 0		@ CLASS_DT_SOCKET (22)
	.word	dt_init_lamp+1, dt_act_lamp+1, 0, 0		@ CLASS_DT_LIGHT (24)
	.word	dt_init_core+1, dt_act_core+1, 0, 0		@ CLASS_DT_CORE (25)
	.word	dt_init_cable+1, dt_act_cable+1, 0, 0		@ CLASS_DT_CABLE (26)
	.word	dt_init_orb+1, dt_act_orb+1, 0, 0		@ CLASS_DT_ORB (19)

	.balign 4
walls_dark_tower:				@ updates/courses/dark_tower/walls.py
	.incbin	"updates/courses/dark_tower/walls.bin"
