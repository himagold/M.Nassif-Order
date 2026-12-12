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
    sz = max(14, int(w * 1.25 / max(6, len(text))))
    f = font(sz)
    tw = int(f.getlength(text)) + 20; th = int(sz * 1.6)
    layer = Image.new('RGBA', (tw, th), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    d.text((tw / 2, th / 2), text, font=f, anchor='mm', fill=(255, 255, 255, 120), stroke_width=max(1, sz // 18), stroke_fill=(27, 52, 77, 90))
    layer = layer.rotate(35, expand=True, resample=Image.BICUBIC)
    over = Image.new('RGBA', base.size, (0, 0, 0, 0))
    for fy in (0.30, 0.68):
        cx, cy = x0 + w // 2, y0 + int(h * fy)
        over.alpha_composite(layer, (cx - layer.width // 2, cy - layer.height // 2))
    # قصّ على حدود الموديل فقط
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
