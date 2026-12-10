# Dựng thumbnail 1280x720: cảnh vẽ bằng hệ nhân vật của kênh + chữ tiêu đề lớn viền dày.
import sys, io, subprocess, os
sys.path.insert(0, '/home/claude/binhphamvanhoc/scripts')
import lib, styles
from PIL import Image, ImageDraw, ImageFont
lib.STILL = True; lib.T = 2.0; lib.TL = 2.0
ANTON = "/usr/share/fonts/truetype/anton/Anton-Regular.ttf"
def font(path, size): return ImageFont.truetype(path, size)
def find_font(name):
    out = subprocess.run(["fc-match", "-f", "%{file}", name], capture_output=True, text=True).stdout
    return out
def raster(body, grade):
    png = subprocess.run(["rsvg-convert", "-w", "1280", "-h", "720"], input=lib.svg(body).encode(), capture_output=True).stdout
    im = Image.open(io.BytesIO(png)).convert("RGB")
    return styles.tron(im, seed=7, t=0, **grade)
def stroke_text(d, xy, t, f, fill, stroke=10, sc="#0A0A0A", anchor="la"):
    d.text(xy, t, font=f, fill=fill, stroke_width=stroke, stroke_fill=sc, anchor=anchor)
def compose(im, title, hook, title_col="#FFE14A", hook_bg="#C0261E", side="left", sub=None):
    im = im.convert("RGBA")
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    # dải tối phía chữ để chữ nổi
    for i in range(560):
        a = int(170 * max(0, 1 - i / 560))
        x = i if side == "left" else 1279 - i
        d.line([(x, 0), (x, 720)], fill=(0, 0, 0, a))
    im = Image.alpha_composite(im, ov); d = ImageDraw.Draw(im)
    TF = find_font("Anton"); BF = find_font("Fira Sans:black")
    x0 = 48 if side == "left" else 1232; anc = "l" if side == "left" else "r"
    # nhãn kênh
    cf = font(BF, 28); tag = "BÌNH PHẨM VĂN HỌC"
    w = d.textlength(tag, font=cf)
    bx = x0 if side == "left" else x0 - w - 28
    d.rounded_rectangle([bx, 36, bx + w + 28, 82], 8, fill="#F2E4B8"); d.text((bx + 14, 59), tag, font=cf, fill="#1A1410", anchor="lm")
    # tiêu đề (tự co cỡ cho vừa ~600px, tối đa 2 dòng)
    lines = title.split("\n"); size = 170
    while size > 60 and max(d.textlength(l, font=font(TF, size)) for l in lines) > 640: size -= 6
    tf = font(TF, size); y = 150
    for l in lines:
        stroke_text(d, (x0, y), l, tf, title_col, 12, anchor=anc + "t"); y += int(size * 1.08)
    if sub:
        sf = font(BF, 34); stroke_text(d, (x0, y + 6), sub, sf, "#F4EEDE", 6, anchor=anc + "t"); y += 56
    # hook trong hộp đỏ, nghiêng nhẹ
    hf = font(BF, 52); hw = d.textlength(hook, font=hf)
    box = Image.new("RGBA", (int(hw) + 50, 86), (0, 0, 0, 0)); bd = ImageDraw.Draw(box)
    bd.rounded_rectangle([0, 0, box.width - 1, 85], 10, fill=hook_bg, outline="#0A0A0A", width=5)
    bd.text((25, 43), hook, font=hf, fill="#FFFFFF", anchor="lm")
    box = box.rotate(2.5, expand=True, resample=Image.BICUBIC)
    px = x0 - 6 if side == "left" else x0 - box.width + 6
    im.alpha_composite(box, (int(px), min(560, y + 20)))
    return im.convert("RGB")
