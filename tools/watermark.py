"""يضيف علامة مائية باسم البراند على كل موديل داخل صور الكتالوج (5×4 موديلات في الصورة)."""
from PIL import Image, ImageDraw, ImageFont
import os
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cairo.ttf')
def font(sz):
    f = ImageFont.truetype(FONT, sz)
    try: f.set_variation_by_axes([800, 0])
    except Exception: pass
    return f
def mark_tile(base, box, text):
    x0, y0, x1, y1 = box; w, h = x1 - x0, y1 - y0
    sz = max(10, int(w * 0.5 / max(6, len(text))))
    f = font(sz)
    tw = int(f.getlength(text)) + 8; th = int(sz * 1.5)
    layer = Image.new('RGBA', (tw, th), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    d.text((tw / 2, th / 2), text, font=f, anchor='mm', fill=(255, 255, 255, 46), stroke_width=1, stroke_fill=(27, 52, 77, 22))
    layer = layer.rotate(30, expand=True, resample=Image.BICUBIC)
    over = Image.new('RGBA', base.size, (0, 0, 0, 0))
    sx, sy = max(layer.width * 0.9, w / 3.2), max(layer.height * 0.9, h / 6.5)
    r = 0; y = y0 - layer.height / 2
    while y < y1:
        x = x0 - layer.width / 2 + (sx / 2 if r % 2 else 0)
        while x < x1:
            over.alpha_composite(layer, (int(x), int(y))); x += sx
        y += sy; r += 1
    mask = Image.new('L', base.size, 0); ImageDraw.Draw(mask).rectangle(box, fill=255)
    over.putalpha(Image.composite(over.getchannel('A'), Image.new('L', base.size, 0), mask))
    base.alpha_composite(over)
def watermark(src, dst, tiles):
    """tiles: list of (x, y, brand)"""
    im = Image.open(src).convert('RGBA'); W, H = im.size; tw, th = W / 5, H / 4
    known = {(x, y): b for x, y, b in tiles}
    if known:
        from collections import Counter
        main = Counter(known.values()).most_common(1)[0][0]
        for yy in range(4):
            for xx in range(5): known.setdefault((xx, yy), main)
    for (x, y), b in known.items():
        box = (int(x * tw), int(y * th), int((x + 1) * tw) - 1, int(y * th + th * 0.92))
        mark_tile(im, box, b)
    im.convert('RGB').save(dst, 'JPEG', quality=82, optimize=True, progressive=True)
