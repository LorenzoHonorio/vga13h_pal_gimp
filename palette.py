import colorsys

def expand6(val: int) -> int:
	return int(val * 255 / 63);
def generate_vga_palette(filename: str = "vga_13h.gpl") -> None:
	colors = []

	name_index = 0

	vga_16_6bit = [
		(0, 0, 0),
		(0, 0, 42),
		(0, 42, 0),
		(0, 42, 42),
		(42, 0, 0),
		(42, 0, 42),
		(42, 21, 0),
		(42, 42, 42),
		(21, 21, 63),
		(21, 21, 21),
		(21, 63, 63),
		(21, 63, 21),
		(63, 21, 21),
		(63, 21, 63),
		(63, 63, 21),
		(63, 63, 63),
	]
	for idx, (r6, g6, b6) in enumerate(vga_16_6bit):
		colors.append((expand6(r6), expand6(g6), expand6(b6), f"VGA_{name_index:02X}"))
		name_index += 1

	for i in range(16):
		value = int(i * 255 / 15)
		colors.append((value, value, value, f"VGA_{name_index:02X}"))
		name_index += 1

	brightnesses = [255, 130, 65]
	saturations  = [1.0, 0.5, 0.25]
	hue_slices = 24
	for i, b in enumerate(brightnesses):
		for j, s in enumerate(saturations):
			for h in range(hue_slices):
				print(b, s)

				new_h = (h - 8) % 24
				red, grn, blu = colorsys.hsv_to_rgb(new_h/24, s, b)
				colors.append((int(red), int(grn), int(blu), f"VGA_{name_index:02X}"))
				name_index += 1

	for i in range(256 - len(colors)):
		colors.append((0, 0, 0, f"VGA_{name_index:02X}"))
		name_index += 1
	
	with open(filename, "w", encoding="utf-8", newline="\n") as f:
		f.write("GIMP Palette \n")
		f.write("Name: VGA Mode 13h (256)\n")
		f.write("Columns: 16\n")
		for r, g, b, name in colors:
			f.write(f"{r:3d} {g:3d} {b:3d} {name}\n")
	
	print(f"Arquivo '{filename}' gerado com {len(colors)} cores.")

if __name__ == "__main__":
	generate_vga_palette()
