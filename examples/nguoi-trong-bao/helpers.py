import sys, math, os
_here = os.path.dirname(os.path.abspath(__file__))
for _p in (os.environ.get("BPVH_SCRIPTS", ""), os.path.join(_here, "..", "..", "scripts"), "/home/claude/binhphamvanhoc/scripts"):
    if _p and os.path.exists(os.path.join(_p, "lib.py")): sys.path.insert(0, _p); break
import lib
from lib import *

def tt(): return getattr(lib, "TL", lib.T)  # thời gian cục bộ của cảnh

GREY = "#8A8C90"

# ---------- nền ----------
def sky(night=False, col=None):
    c = col or ("#1F3A93" if night else "#5E98D0")
    bands = ["#2A4DB0", "#3560C0", "#284A9E"] if night else ["#8CC0E8", "#6FA8DC", "#A8D4F0"]
    return rect(0, 0, 1280, 720, c) + "".join(path(f"M-20 {y} C300 {y-35},600 {y+35},900 {y-18} S1200 {y+25},1300 {y}", w=50, col=b, op=0.85) for y, b in zip((70, 170, 270), bands))

def onion_church(x, y, s=1, col="#3E7A6E"):
    out = (rect(-70, -160, 140, 160, "#E9DCC0", 5) + rect(-24, -60, 48, 60, "#5A3A24", 4)
           + rect(-40, -260, 80, 100, "#E9DCC0", 5) + path("M-50 -260 C-60 -320 0 -330 0 -380 C0 -330 60 -320 50 -260 Z", fill=col, w=5)
           + line(0, -380, 0, -420, 5) + line(-14, -405, 14, -405, 5))
    return g(out, f"translate({x},{y}) scale({s})")

def ru_house(x, y, w=200, h=170, col="#C9A06A", roof="#7A3A24", s=1, curtain=False):
    out = (rect(0, -h, w, h, col, 5) + poly([(-20, -h), (w / 2, -h - 90), (w + 20, -h)], roof)
           + "".join(rect(wx, -h + 40, 46, 56, "#F4E2A0" if not curtain else "#6A5A6A", 4) for wx in (24, w - 70))
           + rect(w / 2 - 22, -70, 44, 70, "#5A3A24", 4))
    return g(out, f"translate({x},{y}) scale({s})")

def street(night=False, curtain=False):
    return (sky(night) + onion_church(1080, 470, 1.0) + ru_house(40, 470, 230, 180, "#D9B26A", curtain=curtain) + ru_house(300, 470, 200, 160, "#A8C0B0", "#5A3A4A", curtain=curtain)
            + ru_house(780, 470, 200, 150, "#E2C0A0", "#4A3A2A", curtain=curtain) + rect(0, 470, 1280, 250, "#B0A08A")
            + "".join(line(0, y, 1280, y, 2, "#8A7A66") for y in (540, 620)))

def birches(xs, y=520, h=360):
    out = ""
    for x in xs:
        out += rect(x - 9, y - h, 18, h, "#F0ECE0", 4) + "".join(line(x - 8, y - h + k, x + 2, y - h + k, 4) for k in range(30, int(h), 46))
        out += ell(x, y - h + 10, 70, 60, "#7AA046", 4) + ell(x - 30, y - h + 60, 50, 40, "#8AB050", 3)
    return out

def birch_road():
    return sky() + poly([(0, 430), (1280, 410), (1280, 720), (0, 720)], "#8AAA5A") + poly([(420, 720), (600, 430), (700, 430), (900, 720)], "#C9A878") + birches((120, 300, 1000, 1180), 520, 380)

def school():
    return (sky() + rect(0, 520, 1280, 200, "#B0A08A") + rect(240, 180, 800, 340, "#E9DCC0", 6) + poly([(200, 180), (640, 80), (1080, 180)], "#8C3B2E")
            + "".join(rect(x, 220, 34, 300, "#F4EADC", 4) for x in (300, 420, 540, 700, 820, 940)) + rect(590, 380, 100, 140, "#5A3A24", 5)
            + text(640, 160, "TRƯỜNG TRUNG HỌC", 30, INK, bold=True))

def barn(night=True, moon=True):
    out = (rect(0, 0, 1280, 720, "#3A2A1E") + poly([(0, 0), (1280, 0), (1280, 120), (640, 200), (0, 120)], "#4A3624")
           + "".join(line(x, 0, x + 60, 720, 6, "#2A1E14") for x in range(-40, 1300, 160))
           + rect(880, 180, 280, 380, "#1E2440" if night else "#E8C47A", 6) + poly([(0, 560), (1280, 540), (1280, 720), (0, 720)], "#C9A44A")
           + hatch(0, 580, 1280, 560, 40, 0, 40, 0.4, 3))
    if moon and night: out += circ(1060, 280, 46, "#F2D060", 4) + "".join(circ(x, y, 4, "#F4EAD6", 0) for x, y in [(920, 230), (980, 400), (1120, 450), (940, 500)])
    return out

def room(col="#8A6A5A", floor="#6A4A34", lamp_on=False):
    out = rect(0, 0, 1280, 720, col) + rect(0, 520, 1280, 200, floor) + hatch(0, 0, 0, 520, 60, 22, 0, 0.12, 3)
    if lamp_on: out += lamp(1120, 480, 0.8, glow=True)
    return out

def box_room():
    return (rect(0, 0, 1280, 720, "#3A3640") + poly([(260, 80), (1020, 80), (1120, 640), (160, 640)], "#5A5260") + poly([(260, 80), (1020, 80), (900, 180), (380, 180)], "#4A4450")
            + rect(380, 180, 520, 380, "#6A6070", 5))

def staircase():
    out = rect(0, 0, 1280, 720, "#8A6A4A") + rect(0, 600, 1280, 120, "#5A3A24")
    for i in range(7):
        out += rect(200 + i * 90, 600 - (i + 1) * 70, 200, 70, "#A27E5A", 4)
    out += line(200, 200, 830, -160, 8, "#5A3A24") + rect(830, 100, 260, 20, "#5A3A24", 4) + rect(960, 120, 170, 300, "#3A2A1E", 5)
    return out

# ---------- đạo cụ ----------
def umbrella(x, y, s=1, open_=False, cased=True, r=0):
    if open_:
        out = path("M-150 0 Q-150 -110 0 -120 Q150 -110 150 0 Q112 -20 75 0 Q37 -20 0 0 Q-37 -20 -75 0 Q-112 -20 -150 0 Z", fill="#1E1E26", w=5) + line(0, -120, 0, 140, 6) + path("M0 140 q0 24 -22 18", w=6)
    else:
        out = poly([(-10, -170), (10, -170), (18, 60), (-18, 60)], "#1E1E26") + path("M0 60 q0 30 -26 24", w=6)
        if cased: out += poly([(-24, -140), (24, -140), (28, 40), (-28, 40)], GREY) + line(-24, -90, 24, -90, 3) + line(-26, -20, 26, -20, 3)
    return g(out, f"translate({x},{y}) rotate({r}) scale({s})")

def watch(x, y, s=1, cased=True):
    k = tt() * 1.2
    out = circ(0, 0, 60, "#E8C45A") + circ(0, 0, 48, "#F4EADC", 4) + line(0, 0, 30 * math.sin(k), -30 * math.cos(k), 4) + line(0, 0, 0, -38, 3) + circ(0, -70, 12, "#E8C45A", 4)
    if cased: out = poly([(-80, -84), (80, -84), (86, 80), (-86, 80)], GREY) + g(out, "scale(0.85)", 0.35) + line(-80, -30, 80, -30, 3)
    return g(out, f"translate({x},{y}) scale({s})")

def penknife(x, y, s=1, cased=True, slide=0.0):
    out = g(rect(-70, -14, 100, 28, "#8A5A34", 4) + poly([(30, -10), (110, -4), (30, 10)], "#C9C3B0"), f"translate({-160*slide},0)")
    if cased: out += rect(-90, -26, 140, 52, GREY, 5)
    return g(out, f"translate({x},{y}) scale({s})")

def galoshes(x, y, s=1):
    return g(path("M-70 0 L-70 -50 Q-60 -70 -20 -66 L40 -40 Q70 -30 70 0 Z", fill="#14141C", w=4) + path("M10 0 L10 -46 Q20 -66 60 -62 L120 -36 Q150 -26 150 0 Z", fill="#1E1E26", w=4), f"translate({x},{y}) scale({s})")

def sack(x, y, w=260, h=420, op=0.9, col=GREY):
    return g(path(f"M{-w/2} 0 L{-w/2+10} {-h+60} Q0 {-h-30} {w/2-10} {-h+60} L{w/2} 0 Z", fill=col, w=6) + path(f"M{-w/2+20} {-h+70} Q0 {-h+40} {w/2-20} {-h+70}", w=4) + hatch(-w / 2 + 30, -h + 100, -w / 2 + 30, -20, 6, w / 7, 0, 0.18, 3), f"translate({x},{y})", op)

def coffin(x, y, s=1, lid=0.0, who="belikov"):
    out = poly([(-300, -60), (300, -60), (340, 0), (300, 60), (-300, 60), (-340, 0)], "#5A3A24") + poly([(-280, -44), (280, -44), (316, 0), (280, 44), (-280, 44), (-316, 0)], "#E9DCC0")
    out += g(face(0, 0, 0.5, who, "smile"), "translate(-200,-6) rotate(-90)") + poly([(-140, -40), (260, -40), (260, 40), (-140, 40)], "#3A3A46")
    if lid > 0: out += g(poly([(-300, -60), (300, -60), (340, 0), (300, 60), (-300, 60), (-340, 0)], "#6B4428"), f"translate(0,{-200*(1-lid)})", min(1, lid * 1.5))
    return g(out, f"translate({x},{y}) scale({s})")

def candle(x, y, s=1):
    k = math.sin(tt() * 9)
    return g(rect(-10, -80, 20, 80, "#F4EADC", 3) + poly([(-8, -80), (0, -110 - 6 * k), (8, -80)], "#F2B030", 2), f"translate({x},{y}) scale({s})")

def bicycle(x, y, s=1, who=None, spin=True):
    a = tt() * 8 if spin else 0
    out = ""
    for cx in (-90, 90):
        out += circ(cx, 0, 62, "none", 6) + "".join(line(cx, 0, cx + 58 * math.cos(a + k), 58 * math.sin(a + k), 2) for k in (0, 1.05, 2.1, 3.14, 4.2, 5.2))
    out += path("M-90 0 L-20 -80 L60 -80 L90 0 M-20 -80 L0 0 L60 -80 M60 -80 L70 -120 M50 -122 L95 -118 M-30 -90 L0 -96", w=7, col="#8C1E14")
    if who: out += figure(-10, -60, 0.55, who, "smile", "sit", arms=[(40, 40, 130, 30)])
    return g(out, f"translate({x},{y}) scale({s})")

def speech(x, y, t, size=34, w=None, col="#F4EADC"):
    w = w or len(t) * size * 0.55 + 60
    return path(f"M{x-w/2} {y-size} h{w} v{size*1.8} h{-w*0.6} l-30 34 l6 -34 h{-w*0.4+24} Z", fill=col, w=5) + text(x, y + size * 0.3, t, size, INK, bold=True)

def label(x, y, t, size=32, bg="#E8DCC0", col=INK):
    w = len(t) * size * 0.56 + 30
    return rect(x - w / 2, y - size * 0.8, w, size * 1.4, bg, 4) + text(x, y + size * 0.3, t, size, col, bold=True)

def card(lines, c1="#2B2620", c2="#5A5E6A", size=60, sub=None):
    out = bg_split(c1, c2, None, 0.5) + rect(440, 230, 780, 260, "#E9DCC0", 6)
    y0 = 360 - (len(lines) - 1) * size * 0.6
    for i, L in enumerate(lines): out += text(830, y0 + i * size * 1.2 + size * 0.3, L, size, INK, bold=True)
    if sub: out += text(830, 470, sub, 30, "#8C3B2E")
    return out

def sunflower(x, y, s=1):
    return g(line(0, 0, 0, 160, 8, "#4E7A3A") + "".join(ell(42 * math.cos(a), 42 * math.sin(a), 30, 14, "#F2C230", 3) for a in [i * 0.785 for i in range(8)])
             + circ(0, 0, 30, "#6A3A1A", 4), f"translate({x},{y}) scale({s}) rotate({8*math.sin(tt()*1.5+x)})")

def scales2(x, y, s=1):
    return scales(x, y, s, 14 * math.sin(tt() * 1.6))

def frame_pic(x, y, w, h, inner, col="#6B4428", op=1):
    return g(rect(-w / 2, -h / 2, w, h, col, 6) + rect(-w / 2 + 14, -h / 2 + 14, w - 28, h - 28, "#E9DCC0", 3) + inner, f"translate({x},{y})", op)

def carriage(x, y, s=1, who="belikov"):
    k = tt() * 6
    out = (figure(-60, -40, 0.5, who, "worry", "sit") + path("M-180 -40 Q-170 -230 40 -220 L60 -40 Z", fill="#2A2A30", w=5) + rect(-200, -60, 300, 50, "#5A3A24", 5)
           + "".join(circ(cx, 0, 50, "none", 6) + line(cx - 50 * math.cos(k), -50 * math.sin(k), cx + 50 * math.cos(k), 50 * math.sin(k), 3) for cx in (-150, 60))
           + line(100, -40, 230, -60, 6) + g(ell(0, 0, 90, 46, "#6A4A30") + rect(40, -110, 40, 90, "#6A4A30", 4) + ell(70, -120, 36, 22, "#6A4A30") + line(-60, 30, -70, 110, 10, "#6A4A30") + line(50, 30, 60 + 10 * math.sin(k), 110, 10, "#6A4A30"), "translate(300,-60)"))
    return g(out, f"translate({x},{y}) scale({s})")

def drum(x, y, s=1, hit=True):
    k = abs(math.sin(tt() * 2.6)) if hit else 0
    out = (rect(-120, 100, 20, 120, "#5A3A24", 3) + rect(100, 100, 20, 120, "#5A3A24", 3)
           + ell(0, 30, 130, 100, "#A33A2A") + ell(-110, 30, 34, 100, "#E8D2A8") + hatch(-60, -50, -60, 110, 6, 24, 0, 0.3, 3)
           + "".join(circ(-80 + i * 32, -60, 5, "#E8B830", 2) for i in range(6)))
    if hit: out += g(rect(-8, -150, 16, 150, "#8A5A34", 3) + circ(0, -150, 14, "#C9A06A", 3), f"translate(-150,30) rotate({-30 + 40 * k})")
    return g(out, f"translate({x},{y}) scale({s})")

