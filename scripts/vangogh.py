"""Phong cách Van Gogh: phủ nét cọ lên một ảnh nền màu phẳng.

paint(base, t, vortices, stars, seed) -> PIL.Image
- base: ảnh RGB (PIL) vẽ bằng lib (mảng màu phẳng, viền mực).
- vortices: [(cx, cy, r, chiều)] tọa độ theo khung 1280x720 — bầu trời xoáy, quay theo t.
- stars: [(cx, cy, r)] — quầng sáng đồng tâm, nhấp nháy theo t.
Nét cọ chạy dọc theo đường nét của hình (structure tensor); chỗ phẳng thì theo dòng gợn sóng ngang.
"""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi

INK_OUT = (24, 28, 52)

def _vg_color(c, rng):
    r, g, b = [x / 255 for x in c]
    mx, mn = max(r, g, b), min(r, g, b); l = (mx + mn) / 2
    # đẩy bão hòa, ngả vàng chrome / xanh coban
    if mx - mn > 0.02:
        k = 1.35
        r, g, b = [l + (x - l) * k for x in (r, g, b)]
    j = rng.uniform(-0.07, 0.07)
    r, g, b = [min(1, max(0, x + j + rng.uniform(-0.03, 0.03))) for x in (r, g, b)]
    return (int(r * 255), int(g * 255), int(b * 255))

class Painter:
    def __init__(self, base, vortices=(), stars=(), seed=1, spacing=9, length=(14, 26), width=(5, 8), ink_col=INK_OUT):
        self.ink_col = tuple(ink_col)
        self.base = base.convert("RGB"); self.W, self.H = self.base.size
        self.sx = self.W / 1280.0
        a = np.asarray(self.base).astype(float)
        self.arr = a
        gray = ndi.gaussian_filter(a.mean(axis=2), 2.0)
        gx = ndi.sobel(gray, 1); gy = ndi.sobel(gray, 0)
        jxx = ndi.gaussian_filter(gx * gx, 10); jyy = ndi.gaussian_filter(gy * gy, 10); jxy = ndi.gaussian_filter(gx * gy, 10)
        self.theta = 0.5 * np.arctan2(2 * jxy, jxx - jyy) + math.pi / 2
        lam = np.sqrt((jxx - jyy) ** 2 + 4 * jxy ** 2); self.coh = np.clip(lam / (jxx + jyy + 1e-6), 0, 1) * np.clip((jxx + jyy) / 4000.0, 0, 1)
        self.vort = [(cx * self.sx, cy * self.sx, r * self.sx, d) for cx, cy, r, d in vortices]
        self.stars = [(cx * self.sx, cy * self.sx, r * self.sx) for cx, cy, r in stars]
        self.ink = (a.max(axis=2) < 36)
        self.ink = ndi.binary_dilation(self.ink, iterations=1)
        self.sky = ndi.binary_erosion((a[:, :, 2] > a[:, :, 0] + 25) & (a[:, :, 2] >= a[:, :, 1]), iterations=int(6 * self.sx))
        rng = np.random.default_rng(seed); sp = spacing * self.sx
        ys, xs = np.mgrid[sp / 2:self.H:sp, sp / 2:self.W:sp]
        pts = np.stack([xs.ravel(), ys.ravel()], 1) + rng.uniform(-sp / 2, sp / 2, (xs.size, 2))
        self.pts = pts[rng.permutation(len(pts))]
        self.len = rng.uniform(*length, len(pts)) * self.sx; self.wid = rng.uniform(*width, len(pts)) * self.sx
        self.jit = rng.uniform(-0.25, 0.25, len(pts)); self.phase = rng.uniform(0, 6.28, len(pts))
        self.cols = [_vg_color(tuple(a[int(min(self.H - 1, max(0, y))), int(min(self.W - 1, max(0, x)))]), rng) for x, y in self.pts]
        self.in_vort = np.zeros(len(pts), int) - 1
        for k, (cx, cy, r, d) in enumerate(self.vort):
            dd = np.hypot(self.pts[:, 0] - cx, self.pts[:, 1] - cy)
            xi = np.clip(self.pts[:, 0].astype(int), 0, self.W - 1); yi = np.clip(self.pts[:, 1].astype(int), 0, self.H - 1)
            self.in_vort[(dd < r) & (self.in_vort < 0) & self.sky[yi, xi]] = k
        self.rng = rng

    def angle_at(self, x, y, t):
        xi = int(min(self.W - 1, max(0, x))); yi = int(min(self.H - 1, max(0, y)))
        ang = self.theta[yi, xi]; c = self.coh[yi, xi]
        vx, vy = math.cos(ang) * c, math.sin(ang) * c
        # dòng gợn sóng mặc định
        wa = 0.35 * math.sin(y / (40 * self.sx) + x / (160 * self.sx) + 0.6 * t)
        vx += (1 - c) * math.cos(wa); vy += (1 - c) * math.sin(wa)
        for cx, cy, r, d in (self.vort if self.sky[yi, xi] else ()):
            dx, dy = x - cx, y - cy; dist = math.hypot(dx, dy) + 1e-6
            w = max(0.0, 1 - dist / r) ** 0.7 * 3.0
            if w > 0: vx += -dy / dist * d * w; vy += dx / dist * d * w
        for cx, cy, r in self.stars:
            dx, dy = x - cx, y - cy; dist = math.hypot(dx, dy) + 1e-6
            if dist < r * 3:
                w = 4.0; vx += -dy / dist * w; vy += dx / dist * w
        return math.atan2(vy, vx)

    def frame(self, t=0.0, wiggle=True):
        im = self.base.filter(ImageFilter.GaussianBlur(3 * self.sx)); d = ImageDraw.Draw(im)
        for i, (x, y) in enumerate(self.pts):
            k = self.in_vort[i]
            if k >= 0:
                cx, cy, r, dr = self.vort[k]; a = dr * 0.18 * t
                dx, dy = x - cx, y - cy; x, y = cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a)
            elif wiggle:
                x += 1.5 * self.sx * math.sin(t * 1.3 + self.phase[i]); y += 1.0 * self.sx * math.cos(t * 1.1 + self.phase[i])
            if self.ink[int(min(self.H - 1, max(0, y))), int(min(self.W - 1, max(0, x)))]:
                continue
            col = self.cols[i] if k < 0 else _vg_color(tuple(self.arr[int(min(self.H - 1, max(0, y))), int(min(self.W - 1, max(0, x)))]), self.rng)
            pts = [(x, y)]; L = self.len[i] / 3
            c0 = self.arr[int(min(self.H - 1, max(0, y))), int(min(self.W - 1, max(0, x)))]
            for s in range(3):
                a = self.angle_at(pts[-1][0], pts[-1][1], t) + self.jit[i]
                nx, ny = pts[-1][0] + L * math.cos(a), pts[-1][1] + L * math.sin(a)
                xi, yi = int(min(self.W - 1, max(0, nx))), int(min(self.H - 1, max(0, ny)))
                if np.abs(self.arr[yi, xi] - c0).sum() > 90 or self.ink[yi, xi]: break
                pts.append((nx, ny))
            if len(pts) < 2: pts.append((x + 2, y))
            wd = int(self.wid[i]); d.line(pts, fill=col, width=wd, joint="curve")
            r = wd / 2 - 0.5
            for ex, ey in (pts[0], pts[-1]):
                d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=col)
        # xoáy: vệt xoắn ốc sáng
        for k, (cx, cy, r, dr) in enumerate(self.vort):
            for arm in range(3):
                a0 = arm * 2.09 + dr * 0.18 * t
                for j in range(26):
                    rr = r * (0.12 + 0.8 * j / 26); a = a0 + dr * j * 0.32
                    x1, y1 = cx + rr * math.cos(a), cy + rr * math.sin(a)
                    a2 = a + dr * 0.25; rr2 = rr * 1.03
                    x2, y2 = cx + rr2 * math.cos(a2), cy + rr2 * math.sin(a2)
                    if not (0 <= int(y1) < self.H and 0 <= int(x1) < self.W) or not self.sky[int(y1), int(x1)]: continue
                    if not (0 <= int(y2) < self.H and 0 <= int(x2) < self.W) or not self.sky[int(y2), int(x2)]: continue
                    col = (170 + int(60 * (j % 3 == 0)), 205, 245) if j % 2 else (235, 225, 160)
                    d.line([(x1, y1), ((x1 + x2) / 2 + 2 * math.sin(j), (y1 + y2) / 2), (x2, y2)], fill=col, width=int((3 + 2 * ((j + arm) % 3)) * self.sx), joint='curve')
        # quầng sao bằng nét cọ ngắn
        for cx, cy, r in self.stars:
            for j in range(4, 0, -1):
                rr = r * (0.7 + 0.4 * j) * (1 + 0.07 * math.sin(t * 2.5 + cx * 0.01 + j))
                n = int(10 + rr / (6 * self.sx))
                for q in range(n):
                    a = q / n * 6.283 + j * 0.3 + 0.15 * math.sin(t + q)
                    a2 = a + 0.35
                    c = [(255, 220, 80), (250, 240, 170), (240, 200, 70), (255, 250, 210)][(q + j) % 4]
                    px, py = cx + rr * math.cos(a), cy + rr * math.sin(a)
                    if not (0 <= int(py) < self.H and 0 <= int(px) < self.W) or not (self.sky[int(py), int(px)] or math.hypot(px - cx, py - cy) < r * 1.2): continue
                    d.line([(cx + rr * math.cos(a), cy + rr * math.sin(a)), (cx + rr * math.cos(a2), cy + rr * math.sin(a2))], fill=c, width=int(6 * self.sx))
            d.ellipse([cx - r * 0.55, cy - r * 0.55, cx + r * 0.55, cy + r * 0.55], fill=(255, 246, 190))
        # viền mực kiểu nét cọ
        ink = Image.fromarray((self.ink * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8 * self.sx))
        im.paste(Image.new("RGB", im.size, self.ink_col), (0, 0), ink.point(lambda v: min(255, int(v * 1.3))))
        return im
