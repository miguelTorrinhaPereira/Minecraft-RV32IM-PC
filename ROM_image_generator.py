from mcschematic import MCSchematic, Version
from sys import argv


SCHEMATICS_DIR_PATH = '/home/miguel/.minecraft/config/worldedit/schematics'
ROM_SIZE = 1024
HALT_INSTRUCTION = b"\x23\x2e\x00\x3e"
NOP = b"\x13\x00\x00\x00"



def get_starting_coord(i: int):
    side = (i & 0b1000000000) >> 9
    bank = (i & 0b111100000) >> 5
    bank_side = (i & 0b10000) >> 4
    slot = i & 0b1111

    z_center_offset = 4 + (bank % 2 == 0)
    side_factor = 1 - 2*side
    bank_side_factor = 1 - 2 * bank_side

    x = -7 * bank + bank_side_factor - 1
    y = 0
    z = (2 * slot + z_center_offset) * side_factor
    direction = "west" if bank_side else "east"

    return x, y, z, direction


if len(argv) < 2 or len(argv) > 3:
    print("Usage: python3 ROM_image_generator <filename> [schematic_name]")
    exit(1)

filename = argv[1]
if len(argv) == 3:
    schematic_name = argv[2]
else:
    schematic_name = "ROM_image"

with open(filename, "rb") as file:
    code = file.read()

code_instruction_count = min(len(code) // 4, ROM_SIZE - 1)
if code_instruction_count > 1023:
    print("Too many instructions")
    exit()

rom_image = code + HALT_INSTRUCTION
code_instruction_count += 1

rom = MCSchematic()
for instruction_idx in range(code_instruction_count):
    x, y, z, direction = get_starting_coord(instruction_idx)
    for byte_idx in range(4):
        instruction = format(rom_image[4 * instruction_idx + byte_idx], '08b')[::-1]

        for bit_idx in range(8):
            rom.setBlock((x, y - 1, z), 'minecraft:purple_wool')
            if instruction[bit_idx] == '1':
                rom.setBlock((x, y, z), f'minecraft:repeater[facing={direction}]')
            else:
                rom.setBlock((x, y, z), 'minecraft:purple_wool')

            y += 2
        y += 2

rom.save(SCHEMATICS_DIR_PATH, schematic_name, Version.JE_1_21_4)
