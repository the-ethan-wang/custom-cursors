from PIL import Image
import struct
import io
import os

def convert_cur(image_path, output_path, hotspot=(0, 0)):
    img = Image.open(image_path).convert("RGBA")
    assert img.size == (64, 64)
    assert 1 <= hotspot[0] <= 64
    assert 1 <= hotspot[1] <= 64

    png_bytes_io = io.BytesIO()
    img.save(png_bytes_io, format="PNG")
    png_data = png_bytes_io.getvalue()

    header = struct.pack("<HHH", 0, 2, 1)

    hotspot_x, hotspot_y = hotspot
    size = len(png_data)
    offset = 6 + 16

    directory = struct.pack(
        "<BBBBHHII",
        64,
        64,
        0,
        0,
        hotspot_x,
        hotspot_y,
        size,
        offset
    )

    with open(output_path, "wb") as f:
        f.write(header)
        f.write(directory)
        f.write(png_data)

for file in os.scandir("input_png"):
    inp = file.path
    out = os.path.join("output_cur", file.name.replace(".png",".cur"))
    convert_cur(inp, out, hotspot=(32, 32))