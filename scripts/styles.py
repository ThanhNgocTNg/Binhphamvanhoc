"""Các phong cách hậu kỳ trên ảnh nền phẳng (vẽ bằng lib/vgfig, viền tối):
  dongho(img)    – tranh khắc gỗ Đông Hồ: màu dân gian, giấy điệp, lệch bản in, nét mực khắc thô
  sonmai(img)    – sơn mài: nền đen/son, vàng kim thếp ô, vỏ trứng rạn, nét viền thô
  bieuhien(img)  – biểu hiện (Expressionism): màu gắt, hình méo nhẹ, nét quệt xiên, viền mực dày
  vg_tho(img, vortices, stars) – Van Gogh nét to + viền bút lông khô
Mọi hàm nhận/trả PIL RGB cùng kích thước. seed cố định để các khung liên tiếp không nhấp nháy;
truyền t để nét viền "thở" nhẹ khi làm animation.
"""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi

_NC = {}
def _noise(shape, scale, seed):
    key = (shape, round(scale, 3), seed)
    if key not in _NC:
        _NC[key] = _noise_(shape, scale, seed)
        if len(_NC) > 64: _NC.pop(next(iter(_NC)))
    return _NC[key]
def _noise_(shape, scale, seed):
    rng = np.random.default_rng(seed)
    h, w = shape; sh = (max(2, int(h / scale)) + 2, max(2, int(w / scale)) + 2)
    n = rng.standard_normal(sh)
    z = ndi.zoom(n, (h / (sh[0] - 2), w / (sh[1] - 2)), order=3)[:h, :w]
    return (z - z.mean()) / (z.std() + 1e-6)

def ink_mask(img, thr=40):
    a = np.asarray(img).astype(int)
    return a.max(axis=2) < thr

def rough_ink(mask, seed=1, wmin=1.0, wmax=5.0, wob=3.0, dry=0.35, t=0.0):
    """Biến viền sạch thành nét bút lông thô: lệch, dày mỏng không đều, xơ khô ở rìa."""
    h, w = mask.shape; k = w / 1920
    dx = _noise((h, w), 60 * k, seed) * wob * k + 0.6 * k * math.sin(t * 2.0)
    dy = _noise((h, w), 60 * k, seed + 1) * wob * k
    yy, xx = np.mgrid[0:h, 0:w]
    m = ndi.map_coordinates(mask.astype(float), [yy + dy, xx + dx], order=1) > 0.5
    skel_d = ndi.distance_transform_edt(~m)
    width = (wmin + (wmax - wmin) * (0.5 + 0.5 * np.tanh(_noise((h, w), 90 * k, seed + 2)))) * k
    out = (skel_d <= width) | m
    if dry > 0:
        fib = _noise((h, w), 2.2 * k, seed + 3) + 0.6 * _noise((h, w), 8 * k, seed + 4)
        edge = skel_d > width * 0.45
        out &= ~(edge & (fib > 1.6 - dry * 2))
    return out

def quantize(img, pal, blur=0):
    a = np.asarray(img.filter(ImageFilter.GaussianBlur(blur)) if blur else img).astype(float)
    P = np.array([[int(c[i:i + 2], 16) for i in (1, 3, 5)] for c in pal], float)
    # khoảng cách có trọng số độ sáng để giữ khối sáng tối
    lum = lambda x: x[..., 0] * 0.3 + x[..., 1] * 0.59 + x[..., 2] * 0.11
    idx = np.zeros(a.shape[:2], int); lp = lum(P)
    for y0 in range(0, a.shape[0], 120):
        b = a[y0:y0 + 120]
        d = ((b[:, :, None, :] - P[None, None]) ** 2).sum(-1) + 2.0 * (lum(b)[:, :, None] - lp[None, None]) ** 2
        idx[y0:y0 + 120] = d.argmin(-1)
    return P[idx].astype(np.uint8), idx

def paper(shape, base="#EDE0C0", seed=9, amt=14):
    h, w = shape
    c = np.array([int(base[i:i + 2], 16) for i in (1, 3, 5)], float)
    n = _noise((h, w), 3, seed) * 0.5 + _noise((h, w), 40, seed + 1) * 0.35
    fib = np.clip(_noise((h, w), 1.5, seed + 2), 1.8, 9) - 1.8
    a = c[None, None] + (n * amt - fib * 25)[..., None]
    return np.clip(a, 0, 255)

def _shift(a, dx, dy):
    return np.roll(np.roll(a, dy, 0), dx, 1)

# ---------------------------------------------------------------- Đông Hồ
DONGHO = ["#EDE0C0", "#B8402E", "#E0A830", "#2F4A6E", "#4E7A44", "#3E5A34", "#7A4A2A", "#E0AE84", "#1A1410"]
def dongho(img, seed=1, t=0.0):
    h, w = img.size[1], img.size[0]; k = w / 1920
    ink = ink_mask(img)
    arr = np.asarray(img).astype(int)
    blue = (arr[..., 2] > arr[..., 0] + 25) & ~ink
    lab, n = ndi.label(blue)
    top = set(np.unique(lab[0])) - {0}
    sky = np.isin(lab, list(top))
    col, idx = quantize(img, DONGHO, blur=2 * k)
    idx[sky] = 0; col[sky] = [237, 224, 192]
    pap = paper((h, w), "#EDE0C0", seed + 7)
    # giấy điệp: lấp lánh vỏ sò
    spark = (_noise((h, w), 1.2 * k, seed + 8) > 2.3)
    pap[spark] = np.minimum(255, pap[spark] + 40)
    a = pap.copy()
    colf = col.astype(float)
    grain = _noise((h, w), 4 * k, seed + 9)[..., None] * 10 + _noise((h, w), 30 * k, seed + 10)[..., None] * 6
    painted = idx != 0
    # in màu: lệch bản 5px, mép màu loang nhẹ, mực thấm theo giấy (nhân)
    off = int(5 * k)
    pm = _shift(painted, off, int(3 * k)); cm = _shift(colf + grain, off, int(3 * k))
    pm = ndi.binary_opening(pm, iterations=1)
    a[pm] = a[pm] * 0.25 + cm[pm] * 0.75 * (a[pm] / 235)
    # vệt bàn chải quét màu (ngang)
    streak = _noise((h, w), 6 * k, seed + 11) * 0.6 + np.sin(np.arange(h)[:, None] / (2.5 * k)) * 0.4
    a[pm] *= (1 - 0.05 * np.clip(streak[pm], -1, 1))[..., None]
    r = rough_ink(ink, seed, 1.5, 6.0, 2.5, 0.5, t)
    a[r] = a[r] * 0.12 + np.array([26, 20, 16]) * 0.88
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

# ---------------------------------------------------------------- Sơn mài
SONMAI = ["#120C0A", "#8E1E14", "#4A1E10", "#C9962E", "#E8C66A", "#C8C4B8", "#E8DCC0", "#1E3A4A", "#6A2A18", "#C08048", "#2E4A30"]
def sonmai(img, seed=1, t=0.0):
    h, w = img.size[1], img.size[0]; k = w / 1920
    ink = ink_mask(img)
    col, idx = quantize(img, SONMAI, blur=2 * k)
    a = col.astype(float)
    # vàng thếp: ô vuông lá vàng + rạn
    gold = np.isin(idx, [3, 4])
    cell = int(48 * k); yy, xx = np.mgrid[0:h, 0:w]
    gx, gy = (xx // cell), (yy // cell)
    rng = np.random.default_rng(seed)
    tone = rng.uniform(-22, 22, (gy.max() + 1, gx.max() + 1))[gy, gx]
    seam = ((xx % cell) < 2 * k) | ((yy % cell) < 2 * k)
    a[gold] += tone[gold][:, None] * np.array([1, 0.85, 0.4])
    a[gold & seam] *= 0.8
    # vỏ trứng: ô Voronoi rạn
    egg = np.isin(idx, [5, 6])
    pts = rng.uniform(0, 1, (900, 2)) * [w, h]
    from scipy.spatial import cKDTree
    d, j = cKDTree(pts).query(np.stack([xx.ravel(), yy.ravel()], 1), k=2)
    crack = ((d[:, 1] - d[:, 0]) < 2.4 * k).reshape(h, w)
    shade = rng.uniform(-18, 10, len(pts))[j[:, 0]].reshape(h, w)
    a[egg] += shade[egg][:, None]
    a[egg & crack] = [40, 26, 20]
    # mài: lớp màu loang mờ dưới nền son/đen
    cloud = _noise((h, w), 120 * k, seed + 5)
    dark = np.isin(idx, [0, 2, 8, 1])
    a[dark] *= (1 + 0.12 * cloud[dark])[:, None]
    # bóng sơn: dải sáng chéo + tối góc
    gl = np.exp(-(((xx - yy * 1.2) / w - 0.15) ** 2) / 0.02) * 22
    vig = 1 - 0.35 * (((xx / w - 0.5) ** 2 + (yy / h - 0.5) ** 2) * 2.2)
    a = a * vig[..., None] + gl[..., None]
    r = rough_ink(ink, seed, 1.2, 4.5, 2.0, 0.25, t)
    a[r] = [20, 12, 8]
    # viền vàng mảnh bên trong nét (kiểu chấm son vàng)
    rim = ndi.binary_dilation(r, iterations=int(2 * k) + 1) & ~r & (_noise((h, w), 30 * k, seed + 6) > 0.4)
    a[rim] = a[rim] * 0.4 + np.array([200, 150, 60]) * 0.6
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

# ---------------------------------------------------------------- Biểu hiện
BIEUHIEN = ["#16141A", "#E8541E", "#2E8B57", "#F2D21E", "#3050C0", "#C02040", "#F0E8D8", "#7A3AA0", "#8AB040"]
def bieuhien(img, seed=1, t=0.0):
    h, w = img.size[1], img.size[0]; k = w / 1920
    # méo hình nhẹ toàn khung
    yy, xx = np.mgrid[0:h, 0:w]
    dx = _noise((h, w), 260 * k, seed + 20) * 9 * k; dy = _noise((h, w), 260 * k, seed + 21) * 9 * k
    a0 = np.asarray(img).astype(float)
    warp = np.stack([ndi.map_coordinates(a0[..., c], [yy + dy, xx + dx], order=1) for c in range(3)], -1)
    img2 = Image.fromarray(warp.astype(np.uint8))
    ink = ink_mask(img2)
    # đẩy màu gắt: tăng bão hòa trước khi lượng tử
    hsv = np.asarray(img2.convert("HSV")).astype(float); hsv[..., 1] = np.minimum(255, hsv[..., 1] * 1.6 + 30)
    sat = Image.fromarray(hsv.astype(np.uint8), "HSV").convert("RGB")
    col, idx = quantize(sat, BIEUHIEN, blur=3 * k)
    im = Image.fromarray(col); d = ImageDraw.Draw(im)
    rng = np.random.default_rng(seed)
    P = np.array([[int(c[i:i + 2], 16) for i in (1, 3, 5)] for c in BIEUHIEN])
    ang0 = 1.05
    for _ in range(int(9000 * k * k)):
        x, y = rng.uniform(0, w), rng.uniform(0, h)
        i = idx[int(y), int(x)]
        if ink[int(y), int(x)]: continue
        base = P[i].astype(float)
        c = np.clip(base + rng.choice([-1, 1]) * rng.uniform(25, 60) + rng.uniform(-20, 20, 3), 0, 255).astype(int)
        L = rng.uniform(22, 60) * k; a = ang0 + rng.uniform(-0.35, 0.35) + (0.5 if (int(x / (300 * k)) % 2) else 0)
        x2, y2 = x + L * math.cos(a), y + L * math.sin(a)
        if not (0 <= x2 < w and 0 <= y2 < h) or idx[int(y2), int(x2)] != i: continue
        d.line([(x, y), (x2, y2)], fill=tuple(c), width=int(rng.uniform(3, 7) * k))
    a = np.asarray(im).astype(float)
    r = rough_ink(ink, seed, 2.5, 8.0, 4.0, 0.3, t)
    a[r] = [18, 16, 22]
    return Image.fromarray(a.astype(np.uint8))

# ---------------------------------------------------------------- Van Gogh thô
def vg_tho(img, vortices=(), stars=(), seed=3, t=0.0):
    import vangogh
    ink = ink_mask(img)
    p = vangogh.Painter(img, vortices, stars, seed=seed, spacing=11, length=(20, 36), width=(8, 12), ink_col=(30, 42, 96))
    out = np.asarray(p.frame(t)).astype(float)
    r = rough_ink(ink, seed, 2.0, 7.0, 3.0, 0.45, t)
    out[r] = out[r] * 0.1 + np.array([22, 26, 58]) * 0.9
    return Image.fromarray(out.astype(np.uint8))

STYLES = {"dongho": dongho, "sonmai": sonmai, "bieuhien": bieuhien}

# ---------------------------------------------------------------- Tròn (nét tay mềm, giấy vân cọ)
ROUND_CSS = '<style>*{stroke-linejoin:round;stroke-linecap:round}</style>'
def grade(col, mute=0.14, gain=1.0, contrast=1.0, tint=(18, 12, 0), vignette=0.0, keep_red=False, red_boost=1.0, lift=0.0,
          split=None, curve=0.0):
    """Chỉnh tông màu theo tác phẩm. col: mảng float HxWx3.
    split=(màu_vùng_tối, màu_vùng_sáng, độ_mạnh): tách tông — vùng tối ngả lạnh, vùng sáng ngả ấm (không phủ đen).
    curve: đường cong S tăng tương phản mềm."""
    h, w = col.shape[:2]
    grey = col.mean(-1, keepdims=True)
    red = None
    if keep_red:
        r, g_, b = col[..., 0], col[..., 1], col[..., 2]
        red = np.clip(((r - np.maximum(g_, b)) - 40) / 60, 0, 1)[..., None]
        orig = col.copy()
    col = col * (1 - mute) + (grey * 0.9 + np.array(tint)) * mute
    col = (col - 128) * contrast + 128
    col = col * gain + lift
    if split:
        sh, hi, k = split
        L = np.clip(col.mean(-1, keepdims=True) / 255, 0, 1)
        col = col + (np.array(sh) - col) * ((1 - L) ** 2) * k
        col = col + (np.array(hi) - col) * (L ** 3) * k * 0.6
    if curve:
        x = np.clip(col / 255, 0, 1); s = x * x * (3 - 2 * x)
        col = (x * (1 - curve) + s * curve) * 255
    if vignette:
        yy, xx = np.mgrid[0:h, 0:w]
        v = 1 - vignette * np.clip(((xx / w - 0.5) ** 2 + (yy / h - 0.5) ** 2) * 2.6, 0, 1)
        col = col * v[..., None]
    if red is not None:
        rr = orig.copy(); rr[..., 0] = np.clip(rr[..., 0] * red_boost, 0, 255); rr[..., 1:] *= 0.85
        col = col * (1 - red) + rr * red
    return col

def tron(img, seed=1, t=0.0, mute=0.14, **gr):
    """Dùng kèm ROUND=… (lib bo tròn góc ở SVG). Ở đây: tông trầm ấm, vệt cọ chéo mềm + hạt giấy ở mảng lớn,
    viền mực rung nhẹ như vẽ tay. Chi tiết nhỏ (miệng, mắt) giữ nguyên."""
    h, w = img.size[1], img.size[0]; k = w / 1920
    A = np.asarray(img).astype(float)
    ink = ink_mask(img, 42)
    grey = A.mean(-1, keepdims=True)
    col = A.copy()
    # vệt cọ: nhiễu kéo dài theo hướng hơi chéo, nhẹ (cache theo kích thước + seed)
    yy, xx = np.mgrid[0:h, 0:w]
    ck = ("streak", h, w, seed)
    if ck not in _NC:
        u = (xx * 0.94 + yy * 0.34); v = (-xx * 0.34 + yy * 0.94)
        base = _noise((h, w), 6 * k, seed + 31)
        st = ndi.map_coordinates(base, [np.clip(v * 0.15 + h * 0.4, 0, h - 1), np.clip(u * 0.04 % w, 0, w - 1)], order=1, mode="wrap")
        _NC[ck] = ndi.gaussian_filter(st, (1.2 * k, 6 * k))
    streak = _NC[ck]
    grain = _noise((h, w), 1.3 * k, seed + 32)
    edges = ndi.sobel(grey[..., 0], 0) ** 2 + ndi.sobel(grey[..., 0], 1) ** 2
    flat = ndi.uniform_filter((edges < 40).astype(float), 31 * k)
    col = col * (1 + (0.05 * streak * (0.3 + 0.7 * flat) + 0.02 * grain))[..., None]
    # viền rung nhẹ
    dx = _noise((h, w), 90 * k, seed + 33) * 1.1 * k + 0.3 * k * math.sin(t * 2.2)
    dy = _noise((h, w), 90 * k, seed + 34) * 1.1 * k
    soft = ndi.gaussian_filter(ink.astype(float), 1.1 * k)
    wob = ndi.map_coordinates(soft, [yy + dy, xx + dx], order=1) > 0.45
    under = ink & ~wob
    if under.any():
        _, (iy, ix) = ndi.distance_transform_edt(ink, return_indices=True)
        col[under] = col[iy[under], ix[under]]
    col[wob] = col[wob] * 0.15 + np.array([30, 26, 24]) * 0.85
    col = grade(col, mute=mute, **gr)
    return Image.fromarray(np.clip(col, 0, 255).astype(np.uint8))
STYLES["tron"] = tron

# Tông màu gợi ý theo tác phẩm (đặt GRADE = {...} trong script.py của từng tập)
GRADES = {
    "u_toi_trinh_tham": dict(mute=0.5, gain=0.80, lift=6, contrast=1.08, tint=(-8, -2, 14), vignette=0.5, keep_red=True, red_boost=1.2),
    "dat_nau_hien_thuc": dict(mute=0.32, gain=0.92, contrast=1.05, tint=(26, 12, -10), vignette=0.25),
    "sepia_xot_xa": dict(mute=0.42, gain=0.95, contrast=1.0, tint=(30, 16, -6), vignette=0.3),
    "xam_lanh_ngot_ngat": dict(mute=0.45, gain=0.9, contrast=1.05, tint=(-4, 2, 10), vignette=0.3),
    "chieu_do_bi_kich": dict(mute=0.3, gain=0.88, contrast=1.1, tint=(20, 0, -6), vignette=0.35, keep_red=True),
    "tuoi_trao_phung": dict(mute=0.08, gain=1.0, contrast=1.05, tint=(10, 6, 0), vignette=0.1),
}
