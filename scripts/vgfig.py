"""Nhân vật kiểu Van Gogh: đường cong mềm, viền tối, mảng da có bóng xanh lục / sáng vàng
để lớp nét cọ (vangogh.Painter) lấy màu. Dùng cùng bảng nhân vật WHO trong lib.

vfig(x, y, s, who, expr, pose, flip, arms, nod)  — (x,y) = chân (stand/sit) hoặc đáy khung (bust)
vdog(x, y, s, flip, sad)
expr: neutral, smile, sad, cry, shock, talk, closed, angry
pose: stand, sit, bust
"""
import math
import lib
from lib import WHO, g, path, ell, circ

OUT = "#101622"          # viền (đủ tối để Painter coi là mực, sau đó tô lại màu xanh phổ)
FEMALE = ("bagiao", "cogai", "bahac", "dan2", "thino", "baco", "baba", "phodoan", "bavanminh", "tuyet", "dam")

def mix(c1, c2, k):
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]; b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02X%02X%02X" % tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))

import random
_CID = [0]
TEXTURE = True      # False: bỏ nét cọ vẽ sẵn (dùng cho các phong cách màu phẳng)
FACE = "full"       # "simple": mắt nét mực ngắn, không lòng trắng — hợp nét thô
def strokes_in(clip_d, cols, rng, n=60, box=(-70, -80, 70, 80), flow=None, w=(4, 7), L=(14, 26), op=0.85):
    """Nét cọ vẽ sẵn bên trong một hình (clipPath) — kiểu đắp màu theo khối của Van Gogh.
    flow(x,y) -> góc; mặc định ôm theo đường tròn quanh tâm hộp."""
    if not TEXTURE: return ""
    _CID[0] += 1; cid = f"vc{_CID[0]}"
    x0, y0, x1, y1 = box; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    out = [f'<clipPath id="{cid}"><path d="{clip_d}"/></clipPath><g clip-path="url(#{cid})">']
    for _ in range(n):
        x = rng.uniform(x0, x1); y = rng.uniform(y0, y1)
        a = flow(x, y) if flow else math.atan2(y - cy, x - cx) + math.pi / 2
        l = rng.uniform(*L); bx, by = math.cos(a) * l / 2, math.sin(a) * l / 2
        bend = rng.uniform(-0.3, 0.3) * l
        out.append(f'<path d="M{x-bx:.1f} {y-by:.1f} Q{x-by*bend/l*2:.1f} {y+bx*bend/l*2:.1f} {x+bx:.1f} {y+by:.1f}" stroke="{rng.choice(cols)}" '
                   f'stroke-width="{rng.uniform(*w):.1f}" stroke-linecap="round" fill="none" opacity="{op}"/>')
    out.append("</g>")
    return "".join(out)

def P(d, fill, w=6, op=1):
    return path(d, fill=fill, w=w, col=OUT, op=op)

def head(c, expr="neutral", nod=0, t=0.0, ph=0.0):
    sk = c["skin"]; sh = mix(sk, "#5E7E4E", 0.45); hi = mix(sk, "#F8DC8C", 0.5)
    hc = c.get("hc", "#2A2420"); out = []
    hair = c.get("hair", "short")
    if hair == "long":  # tóc sau gáy
        out.append(P("M-66 -20 C-78 40 -74 80 -62 96 L-40 60 L40 60 L62 96 C74 80 78 40 66 -20 Z", hc))
    if hair == "bun": out.append(P("M20 -74 C40 -120 100 -104 92 -60 C86 -36 50 -40 20 -74 Z", hc))
    out.append(ell(-60, 4, 11, 18, sk, 5)); out.append(ell(60, 4, 11, 18, sh, 5))
    out.append(P("M0 -80 C46 -80 64 -46 62 -4 C60 36 36 74 0 78 C-36 74 -60 36 -62 -4 C-64 -46 -46 -80 0 -80 Z", sk))
    out.append(path("M12 -78 C52 -70 64 -40 62 -4 C60 36 36 74 0 78 C30 50 40 4 12 -78 Z", fill=sh, w=0, op=0.7))
    rng = random.Random(hash(c["skin"] + hair) & 0xffff)
    FPATH = "M0 -80 C46 -80 64 -46 62 -4 C60 36 36 74 0 78 C-36 74 -60 36 -62 -4 C-64 -46 -46 -80 0 -80 Z"
    out.append(strokes_in(FPATH, [sk, sk, hi, hi, mix(sk, "#E07A4A", 0.35)], rng, 70, (-64, -80, 30, 78), w=(4, 6), L=(12, 22), op=0.9))
    out.append(strokes_in(FPATH, [sh, mix(sk, "#4E7A6A", 0.55), mix(sk, "#E07A4A", 0.3)], rng, 40, (14, -80, 64, 78), w=(4, 6), L=(12, 20), op=0.9))
    out.append(strokes_in(FPATH, [mix(sk, "#F8E6A0", 0.6)], rng, 14, (-40, -70, 20, -30), w=(4, 6), L=(14, 24), flow=lambda x, y: 0.1, op=0.8))
    out.append(ell(-32, 22, 14, 10, "#D9785A", 0, 0.45))
    out.append(path("M4 -14 C8 4 12 16 14 24", w=4, col=mix(sk, "#3A2418", 0.6)))
    out.append(path("M14 24 Q10 29 2 27", w=4, col=OUT))
    if c.get("ugly"):
        out.append(ell(4, 22, 14, 10, mix(sk, "#A0503A", 0.3), 4))
    # mắt
    closed = expr == "closed" or lib._blink(ph) > 0.5
    for sx in (-1, 1):
        ex = 24 * sx
        if FACE == "simple" and not closed:
            ry = 5 if expr == "shock" else 3
            out.append(path(f"M{ex-14} -8 Q{ex} {-10-ry*2.2} {ex+14} -9", w=6, col=OUT))
            out.append(ell(ex + 1, -6, 5, ry + 1, OUT, 0))
        elif closed:
            out.append(path(f"M{ex-14} -8 Q{ex} 0 {ex+14} -8", w=4, col=OUT))
        else:
            ry = 10 if expr == "shock" else 7
            out.append(path(f"M{ex-17} -8 Q{ex} {-8-ry*1.8} {ex+17} -8 Q{ex} {-8+ry*1.1} {ex-17} -8 Z", fill="#EAE2C8", w=2, col=mix(sk, "#3A2418", 0.6)))
            out.append(circ(ex, -10, 6.5, "#3E6A8E", 0)); out.append(circ(ex, -10, 3, OUT, 0)); out.append(circ(ex + 2, -12, 1.6, "#F4EAD6", 0))
            out.append(path(f"M{ex-18} -9 Q{ex} {-11-ry*1.9} {ex+18} -10", w=4, col=OUT))
            out.append(path(f"M{ex-14} {-17-ry*1.8} Q{ex} {-22-ry*1.8} {ex+14} {-17-ry*1.8}", w=2.5, col=mix(sk, "#6A4A3A", 0.5)))
        bt = {"angry": 8 * sx, "sad": -7 * sx, "cry": -9 * sx, "shock": 0}.get(expr, 0)
        out.append(path(f"M{ex-16} {-28 - (bt if sx < 0 else 0)} Q{ex} {-36} {ex+16} {-28 - (bt if sx > 0 else 0)}", w=6, col=mix(hc, "#6A4A3A", 0.3)))
    if c.get("wrinkle"):
        out += [path(f"M-26 {y} Q0 {y-5} 26 {y}", w=2.5, col=mix(sk, OUT, 0.5)) for y in (-52, -60)]
    if c.get("scar"):
        out.append(path("M34 -30 L50 10", w=5, col="#9A3A2A"))
    # miệng
    talk = expr == "talk" or expr == "shock"
    if expr == "smile": out.append(path("M-20 42 Q0 58 20 42", w=5, col="#7A2E24"))
    elif expr in ("sad", "cry"): out.append(path("M-17 52 Q0 42 17 52", w=5, col="#7A2E24"))
    elif expr == "angry": out.append(path("M-18 50 L18 46", w=5, col="#7A2E24"))
    elif talk:
        op_ = 12 if expr == "shock" else 4 + 7 * abs(math.sin(t * 11 + ph))
        out.append(ell(0, 47, 10, op_, "#5A2020", 4))
    else: out.append(path("M-17 46 Q0 50 17 46", w=5, col="#7A2E24"))
    if expr == "cry":
        for sx in (-1, 1):
            k = (t * 0.8 + (0.5 if sx > 0 else 0)) % 1
            out.append(path(f"M{24*sx} {-2+40*k} q-5 10 0 14 q5 -4 0 -14 Z", fill="#9FC8E8", w=2, col=OUT, op=1 - k * 0.6))
    if c.get("stubble"):
        out.append(path("M-44 30 C-36 66 36 66 44 30 C30 50 -30 50 -44 30 Z", fill=mix(sk, "#3A3A4A", 0.35), w=0, op=0.7))
    if c.get("mustache"):
        out.append(P("M-26 36 C-12 26 -2 32 0 34 C2 32 12 26 26 36 C14 38 4 40 0 38 C-4 40 -14 38 -26 36 Z", mix(hc, "#8A5A34", 0.5), 3))
    if c.get("beard"):
        out.append(P("M-50 30 C-46 70 -20 112 0 116 C20 112 46 70 50 30 C36 56 22 58 0 56 C-22 58 -36 56 -50 30 Z", "#D8D2C4", 5))
        out.append(strokes_in("M-50 30 C-46 70 -20 112 0 116 C20 112 46 70 50 30 C36 56 22 58 0 56 C-22 58 -36 56 -50 30 Z", ["#F4F0E4", "#B8B2A4", "#E0D8C0", "#9AA4B0"], rng, 40, (-50, 30, 50, 116), w=(3, 5), L=(14, 24), flow=lambda x, y: math.pi / 2 - x / 120, op=0.95))
    # tóc / mũ
    if hair in ("khan", "khan_brown", "red_khan", "khanxep"):
        col = {"khan": "#3A2E28", "khan_brown": "#6B4A30", "red_khan": "#A33A2A", "khanxep": "#2A2420"}[hair]
        out.append(P("M-66 -30 C-74 -96 74 -100 66 -30 C40 -48 -40 -48 -66 -30 Z", col))
        out.append(strokes_in("M-66 -30 C-74 -96 74 -100 66 -30 C40 -48 -40 -48 -66 -30 Z", [col, mix(col, "#F4EAD6", 0.25), mix(col, "#2E3D6A", 0.4)], rng, 40, (-70, -100, 70, -30), w=(4, 6), L=(18, 30), flow=lambda x, y: 0.15 * x / 60, op=0.95))
    elif hair == "strawhat":
        out.append(P("M-110 -50 C-110 -78 110 -82 112 -52 C112 -30 -110 -26 -110 -50 Z", "#E8C45A"))
        out.append(P("M-56 -56 C-60 -120 60 -124 58 -58 Z", "#E8C45A"))
        out.append(P("M-58 -62 C-20 -54 20 -54 58 -64 L58 -76 C20 -66 -20 -66 -58 -74 Z", "#3C5AA8", 4))
        out.append(path("M-30 -100 L-34 -78 M0 -104 L0 -78 M30 -100 L32 -78", w=3, col="#B8902E"))
    elif hair == "bald":
        out.append(strokes_in(FPATH, [mix(sk, "#FFF4D0", 0.6), mix(sk, "#8AA0C0", 0.3)], rng, 14, (-40, -82, 30, -56), w=(4, 6), L=(14, 22), flow=lambda x, y: 0.0, op=0.9))
    elif hair == "beret":
        out.append(P("M-70 -40 C-80 -100 60 -120 76 -50 C40 -62 -30 -58 -70 -40 Z", "#7A2E2E"))
    elif hair == "crown":
        out.append(P("M-50 -60 L-56 -120 L-28 -90 L0 -130 L28 -90 L56 -120 L50 -60 Z", "#E8B830"))
    elif hair == "kepi":
        out.append(P("M-58 -46 L-50 -110 L54 -110 L60 -46 Z", "#2E3D6A")); out.append(P("M-60 -46 L-90 -36 L60 -40 Z", "#1E2A4A", 4))
    else:
        HD = "M-64 -20 C-70 -98 70 -104 64 -26 C52 -64 -24 -74 -64 -20 Z"
        out.append(P(HD, hc))
        out.append(strokes_in(HD, [hc, mix(hc, "#F4EAD6", 0.2), mix(hc, "#2E3D6A", 0.5)], rng, 40, (-70, -104, 70, -20), w=(4, 6), L=(16, 28), flow=lambda x, y: math.atan2(y + 20, x) + math.pi / 2, op=0.95))
        if hair == "bob": out.append(P("M-64 -20 C-72 20 -66 50 -50 56 L-46 -10 Z", hc, 5))
    return g("".join(out), f"rotate({nod})")

def limb(x1, y1, x2, y2, col, w=34, bend=18, hand=None):
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2; dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy) + 1e-6
    cx, cy = mx - dy / L * bend, my + dx / L * bend
    d = f"M{x1} {y1} Q{cx} {cy} {x2} {y2}"
    s = (f'<path d="{d}" fill="none" stroke="{OUT}" stroke-width="{w+10}" stroke-linecap="round"/>'
         f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')
    if hand: s += ell(x2, y2, 15, 13, hand, 5)
    return s

def vfig(x, y, s=1, who="lao", expr="neutral", pose="stand", flip=False, arms=None, nod=0, op=1):
    c = WHO[who]; sh, sh2, sk = c["shirt"], c["shirt2"], c["skin"]
    t = lib.T; ph = (x * 0.013 + y * 0.007) % 6.283; out = []
    fem = who in FEMALE
    pants = mix(sh, "#2C3A64", 0.6); dark = mix(sh, "#101622", 0.35)
    if pose == "stand":
        neck = (0, -345)
        if fem: out.append(P("M-74 -150 C-92 -90 -104 -36 -112 0 L112 0 C104 -36 92 -90 74 -150 Z", mix(sh, "#2E2722", 0.6)))
        else:
            out.append(P("M-70 -150 C-74 -96 -70 -44 -62 -6 L-16 -6 C-12 -52 -6 -84 0 -98 C6 -84 12 -52 16 -6 L62 -6 C70 -44 74 -96 70 -150 Z", pants))
            out += [P(f"M{sx*-66} -10 C{sx*-72} 2 {sx*-20} 6 {sx*-12} -4 Z", "#2A2018", 5) for sx in (1, -1)]
        out.append(P("M-52 -342 C-88 -332 -98 -306 -96 -250 L-84 -138 C-40 -124 40 -124 84 -138 L96 -250 C98 -306 88 -332 52 -342 C26 -326 -26 -326 -52 -342 Z", sh))
        out.append(path("M14 -330 C50 -330 92 -320 94 -250 L84 -138 C62 -130 40 -128 30 -128 C46 -200 40 -280 14 -330 Z", fill=sh2, w=0, op=0.9))
        out.append(path("M0 -330 L0 -132", w=4, col=dark))
        sho = [(-86, -310), (86, -310)]
    elif pose == "sit":
        neck = (0, -275)
        out.append(P("M-70 -100 C-40 -112 110 -112 124 -96 L128 -46 C90 -36 -40 -36 -72 -46 Z", pants if not fem else mix(sh, "#2E2722", 0.6)))
        out.append(P("M88 -50 L126 -50 C128 -30 124 -10 120 0 L92 0 C90 -16 88 -32 88 -50 Z", pants if not fem else mix(sh, "#2E2722", 0.6)))
        out.append(P("M-52 -272 C-86 -262 -94 -236 -90 -190 L-80 -92 C-40 -82 40 -82 82 -92 L92 -190 C94 -236 86 -262 52 -272 C26 -258 -26 -258 -52 -272 Z", sh))
        out.append(path("M14 -262 C50 -262 90 -250 90 -190 L82 -92 C62 -86 40 -84 30 -84 C46 -150 40 -220 14 -262 Z", fill=sh2, w=0, op=0.9))
        sho = [(-84, -242), (84, -242)]
    else:  # bust
        neck = (0, -230)
        out.append(P("M-150 6 C-150 -110 -120 -190 -50 -222 C-20 -210 20 -210 50 -222 C120 -190 150 -110 150 6 Z", sh))
        out.append(path("M20 -214 C80 -208 140 -150 146 6 L50 6 C60 -80 50 -160 20 -214 Z", fill=sh2, w=0, op=0.9))
        out.append(path("M-60 -200 C-50 -120 -46 -60 -40 6 M60 -200 C50 -120 46 -60 40 6", w=5, col=dark))
        sho = None
    rng = random.Random(hash(who + pose) & 0xffff)
    cols = [sh, sh2, mix(sh, "#2E4A8A", 0.35), mix(sh, "#F4EAD6", 0.2), mix(sh, "#4E7A4E", 0.3)]
    BODY = {"stand": "M-52 -342 C-88 -332 -98 -306 -96 -250 L-84 -138 C-40 -124 40 -124 84 -138 L96 -250 C98 -306 88 -332 52 -342 C26 -326 -26 -326 -52 -342 Z",
            "sit": "M-52 -272 C-86 -262 -94 -236 -90 -190 L-80 -92 C-40 -82 40 -82 82 -92 L92 -190 C94 -236 86 -262 52 -272 C26 -258 -26 -258 -52 -272 Z",
            "bust": "M-150 6 C-150 -110 -120 -190 -50 -222 C-20 -210 20 -210 50 -222 C120 -190 150 -110 150 6 Z"}[pose]
    bb = {"stand": (-100, -345, 100, -125), "sit": (-95, -275, 95, -80), "bust": (-150, -225, 150, 6)}[pose]
    nstroke = 110 if pose == "bust" else 70
    out.append(strokes_in(BODY, cols, rng, nstroke, bb, w=(5, 8), L=(20, 36), flow=lambda x, y: math.pi / 2 + x / 260 + 0.25 * math.sin(y / 30), op=0.8))
    out.append(path(BODY, fill="none", w=6, col=OUT))
    if pose == "stand" and not fem:
        LEG = "M-70 -150 C-74 -96 -70 -44 -62 -6 L-16 -6 C-12 -52 -6 -84 0 -98 C6 -84 12 -52 16 -6 L62 -6 C70 -44 74 -96 70 -150 Z"
        out.insert(2, strokes_in(LEG, [pants, mix(pants, "#6A8AC0", 0.35), mix(pants, "#101622", 0.3)], rng, 40, (-75, -150, 75, -6), w=(5, 7), L=(20, 34), flow=lambda x, y: math.pi / 2, op=0.85))
    # cổ áo + cổ
    nk = neck
    hs = 1.35 if pose == "bust" else 0.82
    out.append(P(f"M{nk[0]-20} {nk[1]+4} L{nk[0]-18} {nk[1]-30*hs} L{nk[0]+18} {nk[1]-30*hs} L{nk[0]+20} {nk[1]+4} Z", mix(sk, "#5E7E4E", 0.25), 5))
    if c.get("tie"):
        out.append(P(f"M{nk[0]-26} {nk[1]} L{nk[0]+26} {nk[1]} L{nk[0]} {nk[1]+40} Z", "#F0F0EC", 4))
        out.append(P(f"M{nk[0]-8} {nk[1]+8} L{nk[0]+8} {nk[1]+8} L{nk[0]+12} {nk[1]+90} L{nk[0]} {nk[1]+104} L{nk[0]-12} {nk[1]+90} Z", "#A33A2A", 4))
    else:
        out.append(P(f"M{nk[0]-24} {nk[1]-2} L{nk[0]} {nk[1]+34} L{nk[0]+24} {nk[1]-2} Z", mix(sk, "#5E7E4E", 0.15), 4))
    if c.get("tattoo"):
        out.append(path(f"M{nk[0]-10} {nk[1]+6} q10 10 0 22 q-8 8 4 18", w=4, col="#2E4A7A"))
    # tay
    if sho:
        if arms is None:
            sw = 4 * math.sin(t * 1.3 + ph)
            out.append(limb(sho[0][0], sho[0][1], sho[0][0] - 12 + sw, sho[0][1] + 150, sh, bend=-14, hand=sk))
            out.append(limb(sho[1][0], sho[1][1], sho[1][0] + 12 - sw, sho[1][1] + 150, sh2, bend=14, hand=sk))
        else:
            for a in arms:
                out.append(limb(nk[0] + a[0], nk[1] + a[1], nk[0] + a[2], nk[1] + a[3], sh, hand=sk))
    hy = nk[1] - (92 if pose == "bust" else 105) * hs
    out.append(g(head(c, expr, nod, t, ph), f"translate({nk[0]},{hy}) scale({hs},{hs*1.1})"))
    br = 1 + 0.012 * math.sin(t * 2.0 + ph)
    sx = -s if flip else s
    return g("".join(out), f"translate({x},{y}) scale({sx},{s*br})", op)

def vdog(x, y, s=1, flip=False, sad=False, col="#D89A34"):
    t = lib.T; ph = (x * 0.013 + y * 0.007) % 6.283
    tail = (8 if sad else 26) * math.sin(t * (3 if sad else 12) + ph)
    dk = mix(col, "#5E3A10", 0.35); lt = mix(col, "#F8E0A0", 0.4)
    out = [g(P("M196 40 C230 20 250 -10 262 -30 C262 -10 246 30 214 60 Z", col, 5), f"rotate({tail} 200 45)")]
    out += [P(f"M{lx} 90 C{lx-6} 140 {lx-12} 176 {lx-16} 196 C{lx-10} 206 {lx+20} 206 {lx+22} 196 C{lx+22} 160 {lx+30} 130 {lx+38} 92 Z", dk, 5) for lx in (46, 166)]
    out.append(P("M-10 40 C0 -10 120 -30 200 10 C240 40 230 110 180 124 C120 140 40 136 10 118 C-20 100 -24 70 -10 40 Z", col))
    out.append(path("M120 -12 C200 0 236 60 190 120 C170 80 150 30 120 -12 Z", fill=dk, w=0, op=0.7))
    out += [P(f"M{lx} 96 C{lx-4} 140 {lx-6} 176 {lx-8} 196 C{lx-2} 208 {lx+30} 208 {lx+32} 198 C{lx+30} 168 {lx+32} 132 {lx+40} 98 Z", col, 5) for lx in (10, 126)]
    dn = 4 * math.sin(t * 1.1 + ph) + (14 if sad else 0)
    hd = [P("M-4 -64 C-30 -100 -24 -140 0 -136 C14 -116 18 -90 22 -70 Z" if not sad else "M-4 -60 C-40 -60 -50 -20 -34 -4 C-14 -24 0 -40 12 -54 Z", dk, 5),
          P("M-60 -50 C-60 -90 20 -96 50 -60 C70 -30 60 20 30 30 C0 40 -40 30 -60 10 C-90 0 -94 -30 -60 -50 Z", lt),
          P("M-94 -10 C-96 -24 -80 -30 -70 -24 C-66 -10 -78 0 -94 -10 Z", "#2A2018", 4),
          path("M-60 12 Q-40 22 -24 12", w=4, col=OUT),
          P("M-20 -40 C-12 -52 4 -50 6 -38 C2 -28 -16 -28 -20 -40 Z", "#EFE6CC", 3), circ(-6, -38, 5, "#24346E", 0)]
    out.append(g("".join(hd), f"rotate({dn} 30 30)"))
    return g("".join(out), f"translate({x},{y}) scale({-s if flip else s},{s})")
