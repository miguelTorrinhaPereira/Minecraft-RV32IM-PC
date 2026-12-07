How to load a program:

1. Open ripes.
	`$ ripes`
2. Write the program, address 0 to 1019 are usable as normal address. 1020 to 1023 are reserved.
3. Save the program. (save the binary)
4. Run:
	`$ python3 ROM_image_generator.py <filename.bin> [schematic name]`
5. In minecraft, stand in the golden block in the instruction ROM (purple) next to the program counter.
6. Run in minecraft `//schem load <schematic name>`
7. Run in minecraft `//paste -a`
8. Next to the program counter, bellow it, there is the reset button to start the computer.


You need the world edit mod.
You can use the schematic clean_room to set every thing to a nop.
