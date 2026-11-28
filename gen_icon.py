from PIL import Image, ImageDraw
import math

def create_icon(size):
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Gradient background (indigo → purple)
    for y in range(size):
        t = y / size
        r = int(79 + (109 - 79) * t)
        g = int(70 + (40 - 70) * t)
        b = int(229 + (217 - 229) * t)
        draw.rectangle([(0, y), (size - 1, y)], fill=(r, g, b, 255))

    # Round corners
    mask = Image.new('L', (size, size), 0)
    md = ImageDraw.Draw(mask)
    md.rounded_rectangle([(0, 0), (size - 1, size - 1)], radius=size // 5, fill=255)
    img.putalpha(mask)
    draw = ImageDraw.Draw(img)

    cx = size // 2
    s = size / 192  # scale factor

    # Stem
    sw = max(3, int(7 * s))
    stem_top = int(50 * s)
    stem_bot = int(148 * s)
    draw.rounded_rectangle(
        [(cx - sw // 2, stem_top), (cx + sw // 2, stem_bot)],
        radius=sw // 2,
        fill=(74, 222, 128, 255)
    )

    # Left leaf
    lw, lh = int(38 * s), int(20 * s)
    ly = int(118 * s)
    draw.ellipse([(cx - lw - sw // 2, ly - lh), (cx - sw // 2, ly + lh)], fill=(34, 197, 94, 255))

    # Right leaf
    draw.ellipse([(cx + sw // 2, ly - lh), (cx + sw // 2 + lw, ly + lh)], fill=(34, 197, 94, 255))

    # Cross flower — 4 oval petals
    fy = int(58 * s)   # flower centre y
    pw = int(18 * s)   # petal short radius
    pl = int(34 * s)   # petal long radius
    petal_color = (255, 255, 255, 220)

    # top
    draw.ellipse([(cx - pw, fy - pl - pw), (cx + pw, fy + pw)], fill=petal_color)
    # bottom
    draw.ellipse([(cx - pw, fy - pw), (cx + pw, fy + pl + pw)], fill=petal_color)
    # left
    draw.ellipse([(cx - pl - pw, fy - pw), (cx + pw, fy + pw)], fill=petal_color)
    # right
    draw.ellipse([(cx - pw, fy - pw), (cx + pl + pw, fy + pw)], fill=petal_color)

    # Centre circle
    cr = int(14 * s)
    draw.ellipse([(cx - cr, fy - cr), (cx + cr, fy + cr)], fill=(253, 224, 71, 255))

    # Tiny dot in centre
    dr = int(5 * s)
    draw.ellipse([(cx - dr, fy - dr), (cx + dr, fy + dr)], fill=(234, 179, 8, 255))

    return img

for sz, name in [(192, 'icon-192.png'), (512, 'icon-512.png')]:
    create_icon(sz).save(
        f'/Users/danielgratzer/Documents/3_Arbeit_und_Projekte/Claude_Code/medstreak/{name}'
    )
    print(f'{name} ✓')
