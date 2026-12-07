import sys, math, os
sys.path.insert(0, os.environ.get('BPVH_SCRIPTS', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'scripts')))
import lib
from lib import *

def court(net=True):
    out = rect(0, 0, 1280, 720, "#3E6A6B") + poly([(0, 330), (1280, 330), (1280, 720), (0, 720)], "#B5582E") \
        + poly([(160, 690), (360, 360), (920, 360), (1120, 690)], "#C96A3A", 4) + line(260, 525, 1020, 525, 4, "#F4EAD6") \
        + line(640, 360, 640, 690, 4, "#F4EAD6") + "".join(poly([(x, 330), (x + 30, 120), (x + 60, 330)], "#2E4A2E", 3) for x in range(0, 1280, 70))
    if net:
        out += rect(200, 470, 880, 60, "none", 4) + hatch(210, 470, 210, 530, 22, 40, 0, 0.6, 2)
    return out

def racket(x, y, s=1, r=0):
    return g(ell(0, -80, 40, 55, "#F4EAD6", 5) + hatch(-30, -120, -30, -40, 4, 20, 0, 0.5, 2) + rect(-6, -25, 12, 90, "#8A5A34", 4), f"translate({x},{y}) rotate({r}) scale({s})")

def ball(x, y, r=12):
    return circ(x, y + 10 * abs(math.sin(lib.T * 4 + x)), r, "#D9E04A", 3)

def manocanh(x, y, s=1, col="#C96A8A", label=None):
    out = poly([(-40, -260), (40, -260), (60, -160), (90, 0), (-90, 0), (-60, -160)], col) + rect(-8, 0, 16, 80, "#5A3E28", 3) \
        + poly([(-40, 80), (40, 80), (30, 92), (-30, 92)], "#5A3E28") + circ(0, -285, 26, "#E8DDBF", 4)
    if label:
        out += rect(-80, -150, 160, 34, "#F4EAD6", 3) + text(0, -126, label, 20, INK)
    return g(out, f"translate({x},{y}) scale({s})")

def sign(x, y, w, h, t, size=40, bg="#5A2E1E", col="#EBC45A"):
    return rect(x, y, w, h, bg, 5) + text(x + w / 2, y + h / 2 + size / 3, t, size, col, bold=True)

def ban_den(x, y, s=1):
    return g(poly([(-140, 0), (140, 0), (160, 30), (-160, 30)], "#5A2E1E") + lamp(-60, -10, 0.5) + line(10, -10, 130, -40, 8, "#8A5A34") + circ(130, -40, 12, "#5A2E1E", 4)
             + "".join(path(f"M{-60+dx} -80 C{-80+dx} -120,{-40+dx} -150,{-60+dx} {-190+10*math.sin(lib.T+dx)}", w=4, col="#D8D0C0", op=0.6) for dx in (0, 20)), f"translate({x},{y}) scale({s})")

def bed(x, y, w=520):
    return poly([(x, y), (x + w, y), (x + w + 20, y + 40), (x - 20, y + 40)], "#8A5A34") + rect(x - 20, y + 40, w + 40, 30, "#6B4428", 4) \
        + rect(x - 20, y - 140, 30, 180, "#6B4428", 4) + poly([(x + 10, y - 10), (x + w - 10, y - 10), (x + w, y + 2), (x, y + 2)], "#E8E4D8", 3)

def lying(x, y, who, expr="closed", s=0.6):
    return g(face(0, 0, s, who, expr), f"translate({x},{y}) rotate(-80)")

def quan_tai(x, y, s=1):
    return g(poly([(-200, 0), (200, 0), (220, -60), (180, -100), (-180, -100), (-220, -60)], "#5A2E1E") + poly([(-180, -100), (180, -100), (160, -120), (-160, -120)], "#8C3B2E")
             + text(0, -40, "奠", 40, "#EBC45A"), f"translate({x},{y}) scale({s})")

def long(x, y, s=1, col="#C0392B"):
    return g(line(0, 0, 0, 220, 6, "#5A3E28") + poly([(-90, 30), (0, -20), (90, 30)], col) + hatch(-80, 30, -60, 50, 8, 20, 0, 0.5, 2), f"translate({x},{y}) scale({s})")

def vong_hoa(x, y, r=80):
    return circ(x, y, r, "none", 26, 1, "#4E7A3E") + "".join(circ(x + r * math.cos(a), y + r * math.sin(a), 12, c, 3) for a, c in zip([i * 0.7 for i in range(9)], ["#F4EAD6", "#E06A8A", "#EBC45A"] * 3)) \
        + rect(x - 30, y + r - 10, 60, 90, "#F4EAD6", 3)

def ken(x, y, s=1, r=0):
    return g(poly([(0, -6), (120, -14), (150, -40), (150, 40), (120, 14), (0, 6)], "#EBC45A"), f"translate({x},{y}) rotate({r}) scale({s})")

def camera(x, y, s=1):
    flash = 0.9 if (lib.T * 2) % 2 < 0.15 else 0
    return g(rect(-50, -35, 100, 70, "#2B2620", 4) + circ(0, 0, 24, "#5A8FA8", 4) + rect(20, -50, 26, 15, "#2B2620", 3)
             + (circ(30, -60, 50, "#FFFFFF", 0, flash) if flash else ""), f"translate({x},{y}) scale({s})")

def mask(x, y, s=1, happy=True, col="#F4EAD6"):
    m = "M-40 30 Q0 70 40 30" if happy else "M-40 50 Q0 15 40 50"
    return g(poly([(-80, -80), (80, -80), (90, 10), (0, 110), (-90, 10)], col) + ell(-35, -20, 18, 10 if happy else 14, INK, 0) + ell(35, -20, 18, 10 if happy else 14, INK, 0)
             + path(m, w=8), f"translate({x},{y}) scale({s})")

def banknote(x, y, s=1, r=0):
    return g(rect(-90, -45, 180, 90, "#7FA88C", 4) + circ(0, 0, 26, "#5E8C6E", 3) + text(-55, -12, "5", 30, INK, bold=True) + text(60, 34, "5", 30, INK, bold=True),
             f"translate({x},{y}) rotate({r}) scale({s})")

def mirror(x, y, s=1, inner=""):
    return g(ell(0, 0, 170, 230, "#8A6A44", 10) + ell(0, 0, 150, 210, "#B9D4E0", 4) + g(inner, "") + rect(-14, 230, 28, 120, "#6B4428", 4), f"translate({x},{y}) scale({s})")

def loa(x, y, s=1, r=0):
    return g(poly([(0, -20), (0, 20), (140, 70), (140, -70)], "#B5823F") + rect(-30, -14, 30, 28, "#5A3E28", 3) + wave_lines_(160, 0), f"translate({x},{y}) rotate({r}) scale({s})")

def wave_lines_(x, y, n=3):
    return "".join(path(f"M{x+i*30} {y-30-i*10} Q{x+16+i*30} {y} {x+i*30} {y+30+i*10}", w=4, col="#EBC45A", op=0.8 - i * 0.2) for i in range(n))

def stage(curtain="#8C3B2E"):
    return rect(0, 0, 1280, 720, "#2B2620") + poly([(0, 0), (240, 0), (180, 720), (0, 720)], curtain) + poly([(1280, 0), (1040, 0), (1100, 720), (1280, 720)], curtain) \
        + poly([(100, 520), (1180, 520), (1280, 720), (0, 720)], "#5A3E28") + poly([(380, 0), (900, 0), (1000, 520), (280, 520)], "#EBC45A", 0, 0.15)

def crowd(n=8, y=720, s=0.8, expr="smile", whos=("dan1", "dan2", "tutan", "phu", "tuyet", "typn", "dan1", "bavanminh"), arms_up=False):
    out = ""
    for i in range(n):
        x = 80 + i * (1120 / max(1, n - 1))
        a = [(40, 40, 110, -120 - 20 * math.sin(lib.T * 6 + i))] if arms_up else None
        out += figure(x, y + (i % 2) * 20, s, whos[i % len(whos)], expr, "bust", flip=i % 2 == 1, arms=a)
    return out

def label(x, y, t, r=0, size=28):
    w = len(t) * size * 0.55 + 30
    return g(rect(-w / 2, -size, w, size * 1.7, "#F4EAD6", 4) + text(0, size * 0.3, t, size, INK, bold=True), f"translate({x},{y}) rotate({r})")

def tram(x, y, s=1):
    return g(rect(-200, -160, 400, 160, "#C9A063", 5) + rect(-180, -130, 360, 60, "#B9D4E0", 4) + line(-60, -130, -60, -70, 4) + line(60, -130, 60, -70, 4)
             + circ(-130, 0, 22, "#2B2620", 4) + circ(130, 0, 22, "#2B2620", 4) + line(0, -160, 40, -240, 4) + text(0, -20, "Hà Nội", 26, INK, bold=True), f"translate({x},{y}) scale({s})")

def card(lines, bg1="#8C3B2E", bg2="#1B1712", size=60, col="#F4EAD6"):
    out = bg_split(bg1, bg2, None, 0.55)
    n = len(lines); y0 = 360 - (n - 1) * (size + 24) / 2 + size / 3
    for i, l in enumerate(lines):
        out += text(640, y0 + i * (size + 24), l, size, col, bold=True)
    return out

def pho():
    return (rect(0, 0, 1280, 720, "#C99A63") + "".join(poly([(x, 560), (x + 10, yy), (x + w, yy - 20), (x + w + 10, 560)], c) for x, yy, w, c in
            [(0, 200, 220, "#8C3B2E"), (240, 140, 200, "#2F4B5C"), (460, 240, 180, "#B5823F"), (660, 120, 220, "#4B3A55"), (900, 180, 180, "#B4513A"), (1100, 150, 180, "#3E6A6B")])
            + rect(0, 560, 1280, 160, "#6B5E4A") + line(0, 620, 1280, 600, 4, "#2B2620"))
