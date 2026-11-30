@ Updates patch: Rare's finished races without pylons (ours: the transformation only).
@ tools/course_convert.py makes, in the build folder, from your ROM's extracted assets
@ (assets/objects, assets/ai_networks) and updates/courses/rare/*.py, for each course: its
@ recipe (our hidden checkpoints that replace the pylons, and the sizes) and the wall grid
@ for its track. At boot updates/code/tables.s makes each object list in RAM from Rare's
@ list in the ROM and the recipe, so nothing of Rare's is in this repository or the patch.

	.section .bss
	.balign 4
obj_beach_01_walled:	.space	2560			@ RAM_LIST_SIZE in tools/course_convert.py
obj_beach_00_walled:	.space	2560			@ RAM_LIST_SIZE in tools/course_convert.py
obj_lava_00_walled:	.space	2560			@ RAM_LIST_SIZE in tools/course_convert.py
obj_snow_00_walled:	.space	2560			@ RAM_LIST_SIZE in tools/course_convert.py
obj_farm_00_walled:	.space	2560			@ RAM_LIST_SIZE in tools/course_convert.py
obj_haunted_00_walled:	.space	2560			@ RAM_LIST_SIZE in tools/course_convert.py

	.section .fixes, "ax", %progbits
	.balign 4
rare_course_recipes:			@ recipe, Rare's list, the list in RAM
	.word	recipe_beach_01, obj_beach_01, obj_beach_01_walled
	.word	recipe_beach_00, obj_beach_00, obj_beach_00_walled
	.word	recipe_lava_00, obj_lava_00, obj_lava_00_walled
	.word	recipe_snow_00, obj_snow_00, obj_snow_00_walled
	.word	recipe_farm_00, obj_farm_00, obj_farm_00_walled
	.word	recipe_haunted_00, obj_haunted_00, obj_haunted_00_walled
	.word	0, 0, 0
	.balign 4
recipe_beach_01:
	.incbin "updates/beach_01_recipe.bin"
	.balign 4
walls_beach_01:
	.incbin "updates/beach_01_walls.bin"
	.balign 4
recipe_beach_00:
	.incbin "updates/beach_00_recipe.bin"
	.balign 4
walls_beach_00:
	.incbin "updates/beach_00_walls.bin"
	.balign 4
recipe_lava_00:
	.incbin "updates/lava_00_recipe.bin"
	.balign 4
walls_lava_00:
	.incbin "updates/lava_00_walls.bin"
	.balign 4
recipe_snow_00:
	.incbin "updates/snow_00_recipe.bin"
	.balign 4
walls_snow_00:
	.incbin "updates/snow_00_walls.bin"
	.balign 4
recipe_farm_00:
	.incbin "updates/farm_00_recipe.bin"
	.balign 4
walls_farm_00:
	.incbin "updates/farm_00_walls.bin"
	.balign 4
recipe_haunted_00:
	.incbin "updates/haunted_00_recipe.bin"
	.balign 4
walls_haunted_00:
	.incbin "updates/haunted_00_walls.bin"
