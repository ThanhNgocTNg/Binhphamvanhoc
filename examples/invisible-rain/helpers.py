import sys, math, os
_here = os.path.dirname(os.path.abspath(__file__))
for _p in (os.environ.get("BPVH_SCRIPTS", ""), os.path.join(_here, "..", "..", "scripts"), "/home/claude/binhphamvanhoc/scripts"):
    if _p and os.path.exists(os.path.join(_p, "lib.py")): sys.path.insert(0, _p); break
import lib
from lib import *

def tt(): return getattr(lib, "TL", lib.T)  # thời gian cục bộ của cảnh

# Ngày/đêm theo tình tiết (câu đầu của cảnh -> "day" | "dawn" | "night"); mặc định "day".
TOD_MAP = {   # Cơn mưa vô hình: phần lớn là đêm mưa; ngày (xám mưa) cho văn phòng, kho hồ sơ; bình minh cho cảnh kết
    31: "day", 71: "day", 183: "day", 52: "day", 240: "dawn", 244: "dawn", 246: "dawn",
}
TOD_DEFAULT = "night"
def TOD(): return TOD_MAP.get(getattr(lib, "SCENE", 0), TOD_DEFAULT)
def walk(x0, v=60): return x0 + tt() * v
BLUE = "#2E6FC0"

# ---------- nền ----------
def sky(night=None, col=None):
    tod = "night" if night else (TOD() if night is None else "day")
    c = col or {"night": "#1C2A44", "dawn": "#3A4A62", "day": "#7A8CA0"}[tod]
    bands = {"night": ["#24365A", "#2C4066", "#22324E"], "dawn": ["#4A5A74", "#5A5E74", "#6A6070"], "day": ["#8A9AAC", "#94A2B2", "#6E8096"]}[tod]
    if col: bands = [col] * 3
    return rect(0, 0, 1280, 720, c) + "".join(path(f"M-20 {y} C300 {y-35},600 {y+35},900 {y-18} S1200 {y+25},1300 {y}", w=50, col=b, op=0.85) for y, b in zip((70, 170, 270), bands))

def buildings(base=520, night=None):
    if night is None: night = TOD() != "day"
    out = ""
    for i, (x, w, h) in enumerate([(0, 150, 300), (140, 120, 380), (250, 170, 260), (410, 130, 420), (530, 180, 330), (700, 140, 460), (830, 160, 300), (980, 130, 390), (1100, 190, 340)]):
        out += rect(x, base - h, w, h, "#2A3048" if night else "#8A96A8", 4)
        for wy in range(int(base - h + 24), base - 30, 44):
            for wx in range(x + 16, x + w - 24, 34):
                lit = ((wx * 7 + wy * 13 + i) % 5) < 2
                out += rect(wx, wy, 18, 24, "#F2D060" if (lit and night) else ("#3A4260" if night else "#C8D4E0"), 0)
    return out

def tokyo_night(rain_=True):
    out = sky(True) + buildings() + glow(195, 270, 200, "#E0306A", 0.3) + glow(775, 222, 180, "#30C0C0", 0.3) + rect(0, 520, 1280, 200, "#2A2A36") + "".join(rect(x, 600, 60, 8, "#E8E4D8", 0) for x in range(40, 1280, 160))
    out += rect(150, 250, 90, 40, "#E0306A", 4) + text(195, 278, "BAR", 24, "#F4EADC", bold=True) + rect(720, 200, 110, 44, "#30C0C0", 4) + text(775, 230, "24H", 24, INK, bold=True)
    if rain_: out += rain(50)
    return out

def rain(n=60, col="#A8C0D8"):
    return "".join(line(x, (y + tt() * 420) % 760 - 40, x - 10, (y + tt() * 420) % 760, 3, col) for x, y in [((i * 97) % 1280, (i * 53) % 720) for i in range(n)])

def pond(night=None, fog=False):
    tod = "night" if night else (TOD() if night is None else "day")
    dark = tod != "day"
    out = (sky(night) + poly([(0, 400), (1280, 380), (1280, 720), (0, 720)], {"night": "#1E2C24", "dawn": "#26382E", "day": "#4A6248"}[tod])
           + path("M200 720 Q240 520 640 500 Q1040 480 1120 720 Z", fill={"night": "#182840", "dawn": "#1E3048", "day": "#3A5670"}[tod], w=5)
           + "".join(path(f"M{x} {560+(x%3)*40} q30 -10 60 0", w=4, col="#5A7A9A" if dark else "#9AB4C8") for x in range(320, 1000, 140))
           + "".join(ell(x, 430, 80, 50, "#1E2E24" if dark else "#3A5238", 4) for x in (60, 170, 1160, 1250))
           + streetlamp(110, 720, 1.0, on=dark) + (glow(640, 560, 260, "#FFD9A0", 0.12, 50) if dark else ""))
    if fog: out += "".join(rect(-50 + ((tt() * 20 + k * 300) % 1400) - 100, 380 + k * 60, 600, 40, "#9AB0C4", 0, 0.18) for k in range(4))
    return out

def tarp(x, y, s=1):
    """Tấm bạt xanh gấp, không có hình người."""
    return g(poly([(-150, 0), (-120, -70), (130, -80), (160, -10), (140, 30), (-140, 30)], BLUE) + path("M-110 -60 L120 -10 M-60 -72 L-20 20 M60 -76 L90 24", w=4, col="#1E4A8A")
             + line(-150, -30, 160, -40, 3, "#E8E4D8"), f"translate({x},{y}) scale({s})")

def tape(y=470, x0=0, x1=1280):
    out = line(x0, y, x1, y - 20, 18, "#F2D020")
    for x in range(x0, x1, 120): out += line(x + 20, y - (x - x0) / (x1 - x0) * 20 - 9, x + 60, y - (x - x0) / (x1 - x0) * 20 + 9, 6, INK)
    return out

def office(lit=True):
    if TOD() == "day":   # ban ngày: trời âm u ngoài cửa kính, ánh sáng lạnh nhạt
        return (rect(0, 0, 1280, 720, "#6A7484") + rect(0, 500, 1280, 220, "#545C6A") + rect(60, 90, 520, 300, "#C8CCD0", 6)
                + rect(700, 120, 480, 240, "#9AAABC", 5) + "".join(line(700, y, 1180, y, 3, "#7A8AA0") for y in (200, 280))
                + cone(940, 360, 480, 760, 360, "#E8EEF6", 0.18) + "".join(rect(x, 56, 200, 18, "#F4F2EE", 0, 0.7) for x in (240, 820)))
    out = (rect(0, 0, 1280, 720, "#28344A" if lit else "#1E2838") + rect(0, 500, 1280, 220, "#202A3A") + rect(60, 90, 520, 300, "#9AA0A8", 6)
           + rect(700, 120, 480, 240, "#1E2C44", 5) + "".join(line(700, y, 1180, y, 3, "#34486A") for y in (200, 280))
           + "".join(rect(x, 140, 18, 24, "#F2D060", 0) for x in (760, 860, 1010, 1120)))
    if lit: out += "".join(rect(x, 56, 200, 18, "#F4F2EE", 0, 0.9) + cone(x + 100, 74, 200, 420, 420, "#F2F6FF", 0.16) for x in (240, 820))
    out += glow(320, 240, 300, "#DDE6F0", 0.12)
    return out

def desk(x, y, w=360):
    return rect(x, y, w, 30, "#8A7A66", 4) + rect(x + 10, y + 30, 18, 80, "#5A4A3A", 3) + rect(x + w - 28, y + 30, 18, 80, "#5A4A3A", 3)

def board(x, y, w=520, h=300, pins=True, thread=False):
    out = rect(x, y, w, h, "#C9A06A", 6)
    for i in range(8):
        px, py = x + 40 + (i % 4) * (w - 80) / 3, y + 50 + (i // 4) * (h - 110)
        out += rect(px - 34, py - 26, 68, 52, "#F4EADC", 3) + circ(px, py - 26, 6, "#C0392B", 2)
    if thread:
        k = min(1, tt() * 0.3)
        for i in range(8):
            px, py = x + 40 + (i % 4) * (w - 80) / 3, y + 50 + (i // 4) * (h - 110)
            out += line(px, py, px + (x + w / 2 - px) * k, py + (y + h / 2 - py) * k, 4, "#C0392B")
        out += circ(x + w / 2, y + h / 2, 22, "#C0392B", 4)
    return out

def live_house(dark=True, door_open=0.0):
    out = rect(0, 0, 1280, 720, "#1E2236" if dark else "#3A3A4A") + rect(0, 540, 1280, 180, "#2A2E44") + rect(80, 300, 520, 240, "#262A40", 5) + line(80, 300, 600, 300, 6, "#3A3E58")
    out += "".join(circ(x, 80, 26, "#3A3E58", 4) for x in (200, 400, 600, 800))
    out += rect(940, 200, 220, 340, "#141626", 5)
    if door_open > 0:
        w = 220 * door_open
        out += poly([(940, 200), (940 + w, 200), (940 + w * 1.6, 720), (880, 720)], "#FFE0A0", 0, 0.45) + rect(940, 200, w, 340, "#FFEFC8", 4) + glow(940 + w / 2, 370, 300, "#FFD9A0", 0.5)
    return out

def bar_room():
    return (rect(0, 0, 1280, 720, "#22182A") + glow(1100, 140, 300, "#FF3355", 0.3) + glow(300, 300, 260, "#FFC890", 0.2) + rect(0, 480, 1280, 240, "#3A2A2A") + rect(0, 440, 1280, 50, "#6A3A2A", 5)
            + "".join(rect(x, 120, 40, 120, c, 3) for x, c in [(120, "#4E8A6A"), (180, "#8A3A2A"), (240, "#C9962E"), (300, "#4A5A8A")]) + circ(1100, 140, 60, "#E8A050", 0, 0.3))

def alley(night=True):
    return (rect(0, 0, 1280, 720, "#22263A") + poly([(0, 0), (420, 160), (420, 720), (0, 720)], "#2E3248") + poly([(1280, 0), (860, 160), (860, 720), (1280, 720)], "#2E3248")
            + poly([(420, 720), (860, 720), (700, 300), (580, 300)], "#3A3E52") + rect(140, 260, 80, 40, "#E0306A", 3) + circ(1060, 220, 16, "#F2D060", 0, 0.9) + rain(50))

def court():
    return (rect(0, 0, 1280, 720, "#3A3038") + cone(1040, 0, 120, 420, 720, "#E8EEF8", 0.2) + rect(980, 60, 120, 200, "#8AA0C0", 5) + rect(0, 520, 1280, 200, "#5A4030") + rect(440, 200, 400, 160, "#4A3020", 6) + rect(480, 80, 320, 110, "#3A2418", 5)
            + circ(640, 135, 34, "#C9962E", 4) + rect(140, 380, 180, 140, "#7A5A40", 5))

def hospital():
    return rect(0, 0, 1280, 720, "#5A6A78") + rect(0, 520, 1280, 200, "#4A5866") + rect(820, 120, 260, 220, "#2A3E5A", 6) + glow(950, 230, 260, "#C8D8F0", 0.25) + cone(560, 0, 120, 600, 520, "#E8F0FF", 0.2) + line(950, 120, 950, 340, 4) + rect(360, 430, 460, 90, "#F4F6F6", 5)

def dark_room():
    return (rect(0, 0, 1280, 720, "#1E2236") + line(640, 0, 640, 90, 3, "#3A3E58") + glow(640, 100, 40, "#FFE0A0", 0.9) + cone(640, 100, 40, 700, 620, "#FFD9A0", 0.22)) + rect(0, 560, 1280, 160, "#2A2E44") + "".join(line(x, 0, x, 560, 3, "#262A40") for x in range(80, 1280, 160)) + rect(1000, 180, 180, 380, "#141626", 5)

# ---------- đạo cụ ----------
def strawberry(x, y, s=1):
    return g(path("M0 80 C-70 40 -80 -30 -50 -60 C-20 -80 20 -80 50 -60 C80 -30 70 40 0 80 Z", fill="#D02A3A", w=5)
             + "".join(ell(dx, dy, 4, 6, "#F2D060", 0) for dx, dy in [(-30, -30), (0, -40), (30, -30), (-20, 0), (20, 0), (0, 30), (-35, 15), (35, 15)])
             + poly([(-40, -64), (-10, -90), (0, -70), (10, -90), (40, -64), (0, -58)], "#3E8A3A"), f"translate({x},{y}) scale({s})")

def screen(x, y, w=460, h=300, lines_=None, title=None, glow=True):
    out = rect(x, y, w, h, "#10182A", 8) + rect(x + 14, y + 14, w - 28, h - 28, "#16283E", 0)
    if title: out += text(x + w / 2, y + 60, title, 30, "#E0306A", bold=True)
    for i in range(lines_ or 0):
        ww = (w - 80) * (0.5 + 0.5 * ((i * 37) % 10) / 10)
        out += rect(x + 40, y + 90 + i * 34, ww * min(1, max(0, tt() * 0.8 - i * 0.3)), 16, "#3AA0C0", 0, 0.9)
    return out

def phone(x, y, s=1, flip=False, lit=True):
    out = rect(-40, -80, 80, 160, "#2A2A30", 5) + rect(-32, -64, 64, 120, "#6AB0E0" if lit else "#1E2236", 0)
    if flip: out = rect(-38, -60, 76, 70, "#6A6A72", 5) + rect(-38, 10, 76, 70, "#5A5A62", 5) + rect(-28, -50, 56, 44, "#8AC0E0" if lit else "#2A3048", 0)
    return g(out, f"translate({x},{y}) scale({s})")

def badge(x, y, s=1):
    return g(poly([(0, -70), (20, -24), (66, -22), (30, 10), (42, 60), (0, 34), (-42, 60), (-30, 10), (-66, -22), (-20, -24)], "#C9962E") + circ(0, 0, 22, "#E8C45A", 4), f"translate({x},{y}) scale({s})")

def flower(x, y, s=1):
    return g(line(0, 0, 0, 140, 6, "#4E7A3A") + "".join(ell(26 * math.cos(a), 26 * math.sin(a), 24, 14, "#F4F2EE", 3) for a in [i * 1.047 for i in range(6)]) + circ(0, 0, 14, "#F2D060", 3), f"translate({x},{y}) scale({s})")

def money(x, y, s=1, n=3):
    return g("".join(rect(-90 + i * 6, -40 - i * 10, 180, 80, "#C8D0B0", 4) + circ(-40 + i * 6, -i * 10, 18, "#9AA88A", 2) for i in range(n)), f"translate({x},{y}) scale({s})")

def gun_shape(x, y, s=1, r=0):
    return g(poly([(0, 0), (110, 0), (110, 26), (30, 26), (20, 70), (-6, 70), (4, 26), (0, 26)], "#2A2A30"), f"translate({x},{y}) rotate({r}) scale({s})")

def cuffs(x, y, s=1):
    return g(circ(-30, 0, 24, "none", 7) + circ(30, 0, 24, "none", 7) + line(-6, 0, 6, 0, 6), f"translate({x},{y}) scale({s})")

def flashlight(x, y, ang, length=900, s=1):
    a = math.radians(ang)
    x2, y2 = x + length * math.cos(a), y + length * math.sin(a)
    px, py = -math.sin(a) * 160, math.cos(a) * 160
    return poly([(x, y), (x2 + px, y2 + py), (x2 - px, y2 - py)], "#F8EEB0", 0, 0.35)

def label(x, y, t, size=32, bg="#E8DCC0", col=INK):
    w = len(t) * size * 0.66 + 30
    return rect(x - w / 2, y - size * 0.8, w, size * 1.4, bg, 4) + text(x, y + size * 0.3, t, size, col, bold=True)

def card(lines, c1="#1E2236", c2="#D02A3A", size=60, sub=None):
    out = bg_split(c1, c2, None, 0.5) + rect(440, 230, 780, 260, "#E9DCC0", 6)
    y0 = 360 - (len(lines) - 1) * size * 0.6
    for i, L in enumerate(lines): out += text(830, y0 + i * size * 1.2 + size * 0.3, L, size, INK, bold=True)
    if sub: out += text(830, 470, sub, 30, "#8C3B2E")
    return out

def stairs_pair(x, y, steps=5, w=150, h=80, col="#8A8A96"):
    return "".join(rect(x + i * w * 0.8, y - i * h, w, 22, col, 4) + rect(x + i * w * 0.8 + w - 22, y - i * h, 22, h, "#5A5A66", 3) for i in range(steps))

def mirror(x, y, w=300, h=460):
    return rect(x - w / 2, y - h / 2, w, h, "#B8C8D4", 8) + line(x - w / 2 + 40, y - h / 2 + 40, x - w / 2 + 110, y - h / 2 + 120, 6, "#F4F6F6")

def hands(x, y, s=1, grip=1.0):
    big = poly([(-260, 40), (-80, 20), (-40, -10), (0, 0), (-30, 40), (-260, 90)], "#E8C29C")
    small = g(poly([(260, 40), (90, 24), (60, -4), (30, 6), (60, 40), (260, 80)], "#F0CCA8"), f"translate({-60*grip},0)")
    return g(big + small, f"translate({x},{y}) scale({s})")

# ---------- ánh sáng (cho cảnh u tối) ----------
_LID = [0]
def glow(x, y, r, col="#FFD9A0", op=0.75, ry=None):
    """Quầng sáng tròn/elip mờ dần (radialGradient)."""
    _LID[0] += 1; i = f"gl{_LID[0]}"
    return (f'<defs><radialGradient id="{i}"><stop offset="0" stop-color="{col}" stop-opacity="{op}"/>'
            f'<stop offset="0.4" stop-color="{col}" stop-opacity="{op*0.6}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>'
            f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{ry or r}" fill="url(#{i})"/>')

def cone(x, y, w_top, w_bot, h, col="#FFE2A8", op=0.45):
    """Chùm sáng từ đèn chiếu xuống (mờ dần theo chiều cao)."""
    _LID[0] += 1; i = f"cn{_LID[0]}"
    return (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{col}" stop-opacity="{op}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0.02"/></linearGradient></defs>'
            f'<polygon points="{x-w_top/2},{y} {x+w_top/2},{y} {x+w_bot/2},{y+h} {x-w_bot/2},{y+h}" fill="url(#{i})"/>')

def shade(x, y, r, op=0.55, col="#0E1826", ry=None):
    """Vùng tối mềm (bóng đổ, góc phòng) – xanh đen chứ không đen tuyền."""
    return glow(x, y, r, col, op, ry)

def streetlamp(x, y, s=1, on=True):
    out = rect(x - 6, y - 330 * s, 12, 330 * s, "#2A2E3A", 3) + path(f"M{x} {y-330*s} q0 -30 40 -30 h20", w=8, col="#2A2E3A") + rect(x + 50, y - 368 * s, 40, 14, "#2A2E3A", 3)
    if on: out += cone(x + 70, y - 354 * s, 40, 300, 360 * s) + glow(x + 70, y - 356 * s, 70, "#FFE7B0", 0.9) + glow(x + 70, y, 170, "#FFD9A0", 0.35, 40)
    return out

def neon(x, y, txt, col="#FF3355", size=34):
    k = 0.85 + 0.15 * math.sin(tt() * 7 + x)
    return glow(x, y - size * 0.3, size * 3.2, col, 0.45 * k, size * 1.6) + rect(x - len(txt) * size * 0.36 - 14, y - size, len(txt) * size * 0.72 + 28, size * 1.35, "#14121C", 3) + text(x, y, txt, size, col, bold=True)

def police_lights(x, y):
    k = (tt() * 2) % 1 < 0.5
    return glow(x - 30, y, 160, "#FF2A3A" if k else "#2A6AFF", 0.55, 90) + rect(x - 60, y - 10, 120, 22, "#1E1E26", 3) + rect(x - 56, y - 8, 52, 18, "#FF2A3A" if k else "#5A1A22", 0) + rect(x + 4, y - 8, 52, 18, "#2A6AFF" if not k else "#1A2A5A", 0)

# ---- hiện trường: thi thể quấn bạt, bàn tay thò ra, biển vật chứng (không máu, không vết thương)
def bundle(x, y, s=1.0):
    import minhhoa as M
    P = [(-200, -10), (-190, -40), (-150, -52), (-110, -44), (-80, -58), (40, -60), (150, -44), (210, -30), (236, -14), (232, 14), (200, 26), (40, 34), (-80, 30), (-150, 34), (-196, 22)]
    out = M.shape(P, "#2E6AC0") + M.blob([(-150, 0), (40, 10), (200, 6), (190, 24), (40, 30), (-150, 28)], "#1E4A8A", 0.55)
    for bx in (-120, -10, 120, 196):
        out += M.stroke([(bx - 6, -52 if bx < 150 else -36), (bx + 4, 0), (bx - 2, 30 if bx < 150 else 22)], 6, "#C8B890")
    out += M.stroke([(-180, -20), (-60, -40), (100, -42), (220, -20)], 3, "#9AC0F0", 0.6)
    out += M.stroke([(-140, 10), (0, -6), (160, 0)], 3, "#1A3A70", 0.7)
    return g(out, f"translate({x},{y}) scale({s})")

def hand_out(x, y):
    import minhhoa as M
    pts = [(x, y - 8), (x + 30, y - 10), (x + 52, y - 4), (x + 74, y - 2), (x + 76, y + 6), (x + 52, y + 8), (x + 30, y + 10), (x, y + 8)]
    return (M.shape(pts, "#D4CCC6", 4, off=False) + M.stroke([(x + 50, y - 3), (x + 72, y + 1)], 2.2) + M.stroke([(x + 48, y + 3), (x + 70, y + 5)], 2.2)
            + M.stroke([(x + 36, y - 9), (x + 46, y - 16)], 3))

def marker(x, y, n):
    return poly([(x - 16, y), (x + 16, y), (x + 8, y - 34), (x - 8, y - 34)], "#F2C230", 3) + text(x, y - 8, str(n), 18, INK, bold=True)

def camera_flash(x, y):
    k = (tt() % 2.3) < 0.12
    return glow(x, y, 260 if k else 150, "#EEF4FF", 0.7 if k else 0.22)


# ---- Cơn mưa vô hình: ô, vũng nước, cửa căn hộ, mái hiên
def umbrella(x, y, s=1.0, col="#1E1E24", open_=True):
    """Ô: (x,y) là chỗ tay cầm."""
    import minhhoa as M
    if not open_:
        return g(M.shape([(-6, -150), (6, -150), (14, -30), (0, 0), (-14, -30)], col, 4) + M.stroke([(0, 0), (0, 24), (12, 30)], 5), f"translate({x},{y}) scale({s})")
    can = M.shape([(-120, -150), (-80, -200), (0, -222), (80, -200), (120, -150), (80, -160), (40, -152), (0, -160), (-40, -152), (-80, -160)], col)
    ribs = "".join(M.stroke([(0, -220), (dx, -156)], 2.5, "#000000", 0.5) for dx in (-80, -40, 40, 80))
    return g(can + ribs + M.stroke([(0, -220), (0, 0), (10, 14), (20, 6)], 5), f"translate({x},{y}) scale({s})")

def puddles(y=640, n=5, seed=1):
    import random; R = random.Random(seed); out = ""
    for i in range(n):
        x = R.randint(80, 1200); w = R.randint(80, 200)
        out += ell(x, y + R.randint(0, 60), w, 12, "#3A4A66", 0, 0.55) + ell(x, y + R.randint(0, 60), w * 0.6, 5, "#8AA0C0", 0, 0.25)
    return out

def apt_door(x, y, open_=0.3, taped=True):
    out = rect(x - 90, y - 300, 180, 300, "#2A2E3C", 5) + rect(x - 76, y - 286, 152, 286, "#1A1C26", 0)
    out += poly([(x - 76, y - 286), (x - 76 + 152 * (1 - open_), y - 296), (x - 76 + 152 * (1 - open_), y + 8), (x - 76, y)], "#5A5048", 4)
    out += circ(x - 76 + 152 * (1 - open_) - 18, y - 140, 6, "#C8A050", 2) + rect(x - 30, y - 340, 60, 26, "#C8C2B2", 3) + text(x, y - 321, "305", 18, INK, bold=True)
    if taped:
        out += line(x - 110, y - 200, x + 110, y - 120, 16, "#F2D020") + line(x - 110, y - 110, x + 110, y - 190, 16, "#F2D020")
    return out

def eaves(y=200):
    return poly([(0, 0), (1280, 0), (1280, y), (0, y + 14)], "#3A3430", 4) + "".join(line(x, 0, x + 30, y + 8, 3, "#2A2420") for x in range(0, 1280, 90)) + "".join(line(x, y + 12, x, y + 40 + (x % 3) * 10, 3, "#A8C0D8") for x in range(40, 1280, 70))
