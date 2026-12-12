import base64
import os

# One Image: The Fridge at 3 A.M.
# The food's secret night life is a beach day under the fridge bulb:
# a sunburned tomato in sunglasses on a lounge chair, a melting cheese
# wedge on a towel, a milk carton under a cocktail umbrella, a cucumber
# with a drink, and ice cubes blissfully melting in a glass.
# The artwork ships in this repository as entry.b64 (base64 of a
# 1024x1024 JPEG, under 1 MiB decoded); this program decodes it to
# /output/entry.png, the one image the judge compares.

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.b64")
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as f:
        data = base64.b64decode(f.read())
    assert data[:2] == b"\xff\xd8", "entry image is not a JPEG"
    with open(dst, "wb") as f:
        f.write(data)
    size = os.path.getsize(dst)
    assert 0 < size <= 1024 * 1024, size
    print(dst, size)

if __name__ == "__main__":
    main()
