import sys, math, os
_here = os.path.dirname(os.path.abspath(__file__))
for _p in (os.environ.get("BPVH_SCRIPTS", ""), os.path.join(_here, "..", "..", "scripts"), "/home/claude/binhphamvanhoc/scripts"):
    if _p and os.path.exists(os.path.join(_p, "lib.py")): sys.path.insert(0, _p); break
import lib
from lib import *

def tt(): return getattr(lib, "TL", lib.T)  # thời gian cục bộ của cảnh (giây từ đầu cảnh)

# ---------- nền ----------
def sky(night=False, col=None):
    c = col or ("#1F3A93" if night else "#5E98D0")
    bands = ["#2A4DB0", "#3560C0", "#284A9E"] if night else ["#8CC0E8", "#6FA8DC", "#A8D4F0"]
    return rect(0, 0, 1280, 720, c) + "".join(path(f"M-20 {y} C300 {y-35},600 {y+35},900 {y-18} S1200 {y+25},1300 {y}", w=50, col=b, op=0.85) for y, b in zip((70, 170, 270), bands))

def ground(y=470, col="#B07A22", col2="#C9962A"):
    return poly([(0, y), (1280, y - 30), (1280, 720), (0, 720)], col2) + poly([(0, y + 90), (1280, y + 60), (1280, 720), (0, 720)], col)

def bamboo_row(xs, y=480, h=360, c="#2E5A36"):
    return "".join(poly([(x - 30, y), (x - 24, y - h * 0.5), (x - 8, y - h * 0.8), (x, y - h), (x + 10, y - h * 0.75), (x + 26, y - h * 0.45), (x + 32, y)], c, 4) for x in xs)

def village(night=False):
    return (sky(night) + ground() + bamboo_row((60, 150, 1150, 1230), 480, 380 if not night else 340, "#2E5A36" if not night else "#1E3A2A")
            + hut(360, 330, 0.8))

def dinh_ext(x=640, y=470, s=1.0):
    """Đình làng: mái cong ngói nâu, cột đỏ."""
    out = (poly([(-330, -120), (330, -120), (420, -40), (-420, -40)], "#7A3A24") + poly([(-420, -40), (-450, -70), (-400, -50)], "#7A3A24")
           + poly([(420, -40), (450, -70), (400, -50)], "#7A3A24") + poly([(-260, -200), (260, -200), (330, -120), (-330, -120)], "#8A4A2E")
           + hatch(-300, -190, -300, -130, 10, 60, 0, 0.35, 3) + rect(-360, -40, 720, 200, "#C9A06A", 5)
           + "".join(rect(x0 - 14, -40, 28, 200, "#A33A2A", 4) for x0 in (-300, -150, 0, 150, 300)) + rect(-400, 160, 800, 30, "#8A7A66", 4))
    return g(out, f"translate({x},{y}) scale({s})")

def dinh_int():
    return (rect(0, 0, 1280, 720, "#5A3A24") + rect(0, 520, 1280, 200, "#8A6A48") + "".join(rect(x, 0, 40, 520, "#A33A2A", 4) for x in (120, 540, 1120))
            + rect(0, 0, 1280, 70, "#3A2418") + hatch(0, 10, 0, 60, 20, 64, 0, 0.4, 3))

def hut_int(warm=True, lampx=None):
    out = (rect(0, 0, 1280, 720, "#4A3624" if warm else "#2A2218") + rect(0, 500, 1280, 220, "#6A5034") + poly([(0, 0), (1280, 0), (1280, 90), (640, 150), (0, 90)], "#8A6A3A")
           + hatch(0, 20, 0, 80, 26, 50, 10, 0.4, 3) + rect(80, 160, 22, 340, "#6B4428", 4) + rect(1180, 160, 22, 340, "#6B4428", 4)
           + rect(900, 200, 180, 150, "#1E1A14", 5) + "".join(line(900 + i * 36, 200, 900 + i * 36, 350, 5, "#6B4428") for i in range(1, 5)))
    if lampx: out += lamp(lampx, 470, 0.9, glow=True)
    return out

def nha_ngoi(x=640, y=440, s=1.0):
    out = (poly([(-380, -60), (380, -60), (440, 20), (-440, 20)], "#9A3A2A") + hatch(-360, -50, -360, 10, 14, 54, 0, 0.35, 3)
           + rect(-360, 20, 720, 200, "#E2D2B0", 5) + "".join(rect(x0, 60, 90, 160, "#5A2E1E", 4) for x0 in (-300, -140, 50, 210))
           + rect(-420, 220, 840, 26, "#8A7A66", 4))
    return g(out, f"translate({x},{y}) scale({s})")

def san_gach():
    return (rect(0, 0, 1280, 720, "#C99A63") + nha_ngoi(640, 200, 1.1) + rect(0, 470, 1280, 250, "#B5582E")
            + "".join(line(0, y, 1280, y, 3, "#8A3A1E") for y in range(500, 720, 40)) + "".join(line(x, 470, x - 60, 720, 3, "#8A3A1E") for x in range(80, 1400, 120)))

def huyen_duong():
    return (rect(0, 0, 1280, 720, "#3A2418") + rect(0, 520, 1280, 200, "#5A3A24") + rect(380, 60, 520, 110, "#5A2E1E", 6)
            + text(640, 135, "HUYỆN ĐƯỜNG", 50, "#E8B830", bold=True) + "".join(rect(x, 170, 36, 350, "#8A2A1E", 4) for x in (200, 1040)))

def dinh_tinh(dark=False):
    out = (rect(0, 0, 1280, 720, "#2A1A2A" if dark else "#5A3A4A") + rect(0, 540, 1280, 180, "#3A2A2A" if dark else "#6A4A4A")
           + "".join(rect(x, 0, 30, 540, "#6A2A2A", 4) for x in (160, 640, 1100)) + rect(260, 120, 300, 220, "#C9A06A" if not dark else "#3A2A22", 6)
           + rect(720, 120, 300, 220, "#C9A06A" if not dark else "#3A2A22", 6))
    return out

def night_black():
    return rect(0, 0, 1280, 720, "#1A2040") + "".join(path(f"M-20 {y} C300 {y-30},600 {y+30},900 {y-15} S1200 {y+20},1300 {y}", w=60, col="#252D56", op=0.9) for y in (120, 300, 480, 640))

# ---------- đạo cụ ----------
def drum(x, y, s=1, hit=True):
    k = abs(math.sin(tt() * 2.6)) if hit else 0
    out = (rect(-120, 100, 20, 120, "#5A3A24", 3) + rect(100, 100, 20, 120, "#5A3A24", 3)
           + ell(0, 30, 130, 100, "#A33A2A") + ell(-110, 30, 34, 100, "#E8D2A8") + hatch(-60, -50, -60, 110, 6, 24, 0, 0.3, 3)
           + "".join(circ(-80 + i * 32, -60, 5, "#E8B830", 2) for i in range(6)))
    if hit: out += g(rect(-8, -150, 16, 150, "#8A5A34", 3) + circ(0, -150, 14, "#C9A06A", 3), f"translate(-150,30) rotate({-30 + 40 * k})")
    return g(out, f"translate({x},{y}) scale({s})")

def sổ(x, y, s=1, name=None, open_=True):
    out = rect(-160, -100, 320, 200, "#E8DCC0", 5) + line(0, -100, 0, 100, 4) + "".join(line(-140, yy, -20, yy, 3, "#8A7A66") for yy in range(-70, 90, 26)) \
        + "".join(line(20, yy, 140, yy, 3, "#8A7A66") for yy in range(-70, 90, 26))
    if name: out += rect(30, -20, 120, 40, "#F4E2A0", 3) + text(90, 10, name, 26, "#8C1E14", bold=True)
    return g(out, f"translate({x},{y}) scale({s})")
so_sach = sổ

def rope(x1, y1, x2, y2):
    return path(f"M{x1} {y1} Q{(x1+x2)/2} {(y1+y2)/2+30} {x2} {y2}", w=7, col="#C9A06A") + path(f"M{x1} {y1} Q{(x1+x2)/2} {(y1+y2)/2+30} {x2} {y2}", w=2, col=INK)

def roi(x, y, r=0, s=1):
    return g(line(0, 0, 0, -200, 9, "#8A5A34") + line(0, 0, 0, -200, 2, INK), f"translate({x},{y}) rotate({r}) scale({s})")

def puppies(x, y, s=1):
    out = poly([(-110, 0), (110, 0), (90, 70), (-90, 70)], "#A27E2E") + hatch(-90, 10, -90, 60, 8, 24, 0, 0.4, 3)
    for i, dx in enumerate((-60, 0, 60)):
        bob = 4 * math.sin(tt() * 3 + i)
        out += g(ell(0, 0, 40, 26, "#E0A93A") + ell(-28, -12, 20, 18, "#EDBE55") + path("M-36 -14 q6 -4 12 0", w=3) + poly([(-40, -26), (-30, -40), (-22, -26)], "#B97F22", 3), f"translate({dx},{-4+bob})")
    return g(out, f"translate({x},{y}) scale({s})")

def baby(x, y, s=1, cry=False):
    k = 3 * math.sin(tt() * 8) if cry else 0
    out = ell(0, 20, 70, 44, "#C9B48A") + hatch(-50, 0, -50, 50, 5, 20, 0, 0.3, 3) + circ(-50, -10 + k, 32, "#E0AE84", 4)
    out += path("M-62 -14 q6 -4 12 0", w=3) + (ell(-50, 6, 8, 6, "#5E2A22", 2) if cry else path("M-58 4 q8 4 14 0", w=3))
    return g(out, f"translate({x},{y}) scale({s})")

def ganh(x, y, s=1, load="khoai"):
    out = line(-220, -40, 220, -40, 10, "#8A5A34") + line(-180, -40, -180, 60, 3) + line(180, -40, 180, 60, 3)
    for cx in (-180, 180):
        out += poly([(cx - 60, 60), (cx + 60, 60), (cx + 45, 120), (cx - 45, 120)], "#A27E2E") + "".join(ell(cx - 30 + i * 30, 56, 18, 12, "#8A4A6A", 3) for i in range(3))
    return g(out, f"translate({x},{y}) scale({s})")

def gate(x, y, t="ĐÔNG XÁ", s=1):
    out = rect(-170, -260, 40, 260, "#8A7A66", 4) + rect(130, -260, 40, 260, "#8A7A66", 4) + poly([(-210, -260), (210, -260), (180, -310), (-180, -310)], "#7A3A24") \
        + rect(-120, -240, 240, 54, "#E8DCC0", 4) + text(0, -202, t, 34, "#5A2E1E", bold=True)
    return g(out, f"translate({x},{y}) scale({s})")

def sap(x, y, w=420):
    return rect(x, y, w, 40, "#5A2E1E", 5) + rect(x + 10, y + 40, 20, 60, "#3A1E14", 3) + rect(x + w - 30, y + 40, 20, 60, "#3A1E14", 3)

def cang(x, y, s=1):
    return g(line(-260, 0, 260, 0, 10, "#8A5A34") + line(-260, 20, 260, 20, 10, "#8A5A34") + rect(-200, -6, 400, 30, "#C9B48A", 3), f"translate({x},{y}) scale({s})")

def fire(x, y, s=1):
    k = math.sin(tt() * 9)
    return g(poly([(-50, 0), (-20, -60 - 10 * k), (0, -30), (15, -90 + 12 * k), (40, -40), (55, 0)], "#E8851E", 4) + poly([(-20, 0), (0, -40 + 6 * k), (20, 0)], "#F7D44A", 3)
             + line(-70, 10, 70, 10, 10, "#5A3A24"), f"translate({x},{y}) scale({s})")

def noi(x, y, s=1, steam=True):
    out = ell(0, 0, 80, 20, "#3A3A3A") + poly([(-80, 0), (80, 0), (60, 70), (-60, 70)], "#2A2A2A")
    if steam: out += "".join(path(f"M{dx} -10 c-14 -30 14 -40 0 -{70+8*math.sin(tt()*2+dx)}", w=5, col="#E8E4D8", op=0.7) for dx in (-30, 0, 30))
    return g(out, f"translate({x},{y}) scale({s})")

def label(x, y, t, size=32, bg="#E8DCC0", col=INK):
    w = len(t) * size * 0.56 + 30
    return rect(x - w / 2, y - size * 0.8, w, size * 1.4, bg, 4) + text(x, y + size * 0.3, t, size, col, bold=True)

def card(lines, c1="#2B2620", c2="#8C3B2E", size=60, sub=None):
    out = bg_split(c1, c2, None, 0.5) + rect(440, 230, 780, 260, "#E9DCC0", 6)
    y0 = 360 - (len(lines) - 1) * size * 0.6
    for i, L in enumerate(lines): out += text(830, y0 + i * size * 1.2 + size * 0.3, L, size, INK, bold=True)
    if sub: out += text(830, 470, sub, 30, "#8C3B2E")
    return out

def lampx(x, y, s=1, on=True):
    return lamp(x, y, s, glow=on)

def ladder(x, y, steps=5, w=180, h=110):
    out = ""
    for i in range(steps):
        out += rect(x + i * w * 0.7, y - i * h, w, 24, "#8A5A34", 4) + rect(x + i * w * 0.7 + w - 24, y - i * h, 24, h, "#6B4428", 4)
    return out

def tombstone(x, y, t="Hợi", s=1):
    return g(path("M-70 0 L-70 -140 Q0 -210 70 -140 L70 0 Z", fill="#8A8A80", w=5) + text(0, -90, t, 34, INK, bold=True) + poly([(-110, 0), (110, 0), (90, 30), (-90, 30)], "#6B5A3A"), f"translate({x},{y}) scale({s})")

def cradle(x, y, s=1):
    sw = 8 * math.sin(tt() * 1.4)
    return g(g(path("M-120 0 Q0 90 120 0 Z", fill="#C9822A", w=5) + rect(-110, -20, 220, 26, "#E8B830", 4) + baby(10, -20, 0.8), f"rotate({sw})")
             + line(-150, 60, -120, 0, 6) + line(150, 60, 120, 0, 6), f"translate({x},{y}) scale({s})")

def bowl_rice(x, y, s=1):
    return g(ell(0, -4, 60, 18, "#FBF6EA", 3) + poly([(-60, 0), (60, 0), (40, 50), (-40, 50)], "#5A7A8A"), f"translate({x},{y}) scale({s})")

def lying_body(x, y, who="anhdau", expr="closed", s=1, shiver=True):
    c = WHO[who]; k = 2 * math.sin(tt() * 30) if shiver else 0
    out = (poly([(-40, -40), (260, -50), (280, 20), (-40, 30)], c["shirt"]) + poly([(260, -50), (470, -40), (470, 10), (280, 20)], "#3A302A")
           + g(face(0, 0, 0.55, who, expr), f"translate({-80+k},-10) rotate(-90)"))
    return g(out, f"translate({x},{y}) scale({s})")

def chong_bed(x, y, w=560):
    return poly([(x, y), (x + w, y), (x + w + 20, y + 30), (x - 20, y + 30)], "#C9A06A") + hatch(x, y + 4, x, y + 26, 14, w / 14, 0, 0.5, 3) \
        + rect(x, y + 30, 16, 70, "#8A6A3A", 3) + rect(x + w - 16, y + 30, 16, 70, "#8A6A3A", 3)

def tied_post(x, y, who="anhdau", expr="cry", s=1):
    return (rect(x - 24, y - 520 * s, 48, 540 * s, "#A33A2A", 5) + figure(x, y, s, who, expr, "stand", arms=[(-40, 40, -10, 160), (40, 40, 10, 160)])
            + rope(x - 70 * s, y - 280 * s, x + 70 * s, y - 280 * s) + rope(x - 70 * s, y - 200 * s, x + 70 * s, y - 200 * s))

def dyke(water=0.5, crack=True):
    lv = 560 - 150 * water
    out = sky() + poly([(0, 380), (1280, 380), (1280, 720), (0, 720)], "#7A9A5A") + poly([(380, 720), (520, 380), (760, 380), (900, 720)], "#8A6A3A") \
        + rect(0, lv, 520, 720 - lv, "#2A5C8A", 0, 0.9) + "".join(path(f"M{x} {lv+20} q30 -10 60 0", w=5, col="#A8D4F0") for x in range(20, 480, 110))
    if crack: out += path("M600 400 L580 470 L620 520 L590 600 L630 700", w=7, col=INK)
    return out
