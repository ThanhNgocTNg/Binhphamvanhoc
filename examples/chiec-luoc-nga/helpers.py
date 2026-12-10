import sys, math, os
_here = os.path.dirname(os.path.abspath(__file__))
for _p in (os.environ.get("BPVH_SCRIPTS", ""), os.path.join(_here, "..", "..", "scripts"), "/home/claude/binhphamvanhoc/scripts"):
    if _p and os.path.exists(os.path.join(_p, "lib.py")): sys.path.insert(0, _p); break
import lib
from lib import *

def tt(): return getattr(lib, "TL", lib.T)  # thời gian cục bộ của cảnh

# Ngày/đêm theo tình tiết (câu đầu của cảnh -> "day" | "dawn" | "night"); mặc định "day".
TOD_MAP = {}   # Lão Hạc: mặc định ngày; cảnh đêm/chiều đặt trong scenes qua TOD_MAP sau khi có shots

TOD_DEFAULT = "day"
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

_LF = {}
def _tw(t, size):
    """Đo đúng bề rộng chữ (DejaVu Serif đậm) để hộp nhãn luôn bao trọn chữ."""
    from PIL import ImageFont
    if size not in _LF: _LF[size] = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", size)
    return _LF[size].getlength(t)
def label(x, y, t, size=32, bg="#E8DCC0", col=INK):
    w = _tw(t, size) + size * 1.1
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


# ================= LÀNG VŨ ĐẠI (nét tròn minh họa, giấy cũ) =================
import minhhoa as _M
SH = _M.shape; ST = _M.stroke
def sky_v(tod=None):
    tod = tod or TOD()
    top, bot = {"day": ("#C9D6CC", "#EADFC4"), "dusk": ("#B87A5A", "#E8B47A"), "night": ("#1A2232", "#2C3446"), "dawn": ("#A8B4C4", "#EAC8A0")}[tod]
    return (f'<defs><linearGradient id="skv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient></defs>'
            + '<rect x="0" y="0" width="1280" height="720" fill="url(#skv)"/>')
def ground(y=560, col=None, tod=None):
    tod = tod or TOD(); col = col or {"day": "#A48A62", "dusk": "#8A6A4A", "night": "#2E2E30", "dawn": "#8E7A62"}[tod]
    return SH([(-20, y + 10), (300, y - 6), (700, y + 6), (1300, y - 4), (1300, 740), (-20, 740)], col, 0) + ST([(0, y + 30), (1280, y + 24)], 2, None, 0.15)
def tre(x, base, h=340, n=7, tod=None):
    """Bụi tre: thân cong mảnh, ngọn rủ, lá là những chùm nét nhỏ (không phải khối tròn)."""
    tod = tod or TOD(); c = {"night": "#26342C", "dusk": "#4A5A34"}.get(tod, "#5E7A44"); lc = _M._mix(c, "#FFFFFF", 0.18)
    stalk = "#7A8A4A" if tod != "night" else "#3A4434"
    o = ""
    for i in range(n):
        bx = x + i * 16 - n * 8; lean = (i - n / 2) * 26 + 8 * math.sin(tt() * 0.8 + i)
        top = (bx + lean * 1.6, base - h - (i % 3) * 30)
        o += ST([(bx, base), (bx + lean * 0.3, base - h * 0.55), top], 5, stalk)
        for k in range(7):   # lá dọc thân phía trên
            t = 0.45 + k * 0.08; px = bx + lean * 1.6 * t * t; py = base - (h + (i % 3) * 30) * t
            sd = -1 if (k + i) % 2 else 1
            o += lib.poly([(px, py), (px + sd * 34, py + 6), (px + sd * 46, py + 16), (px + sd * 20, py + 8)], c if k % 2 else lc, 2)
    return o
def _mix_(c, a): return _M._mix(c, "#FFFFFF", a)
def nha_tranh(x, y, s=1.0, lit=False, door=0.0, tod=None):
    """Nhà tranh vách đất, mái rạ dày, hiên cột tre. (x,y) = chân tường giữa."""
    tod = tod or TOD(); wall = {"night": "#4A4034", "dusk": "#9A7650"}.get(tod, "#BC9C70"); roof = {"night": "#3E3624", "dusk": "#8A6A3A"}.get(tod, "#A8884C")
    o = lib.poly([(-230, 0), (-230, -186), (230, -186), (230, 0)], wall)
    o += "".join(ST([(-220, -60 - i * 40), (220, -64 - i * 40)], 2, None, 0.18) for i in range(3))
    o += lib.rect(-50, -170, 100, 170, "#1E1812" if not lit else "#5A3A1E", 3)
    if lit: o += glow(0, -90, 90, "#FFC870", 0.55)
    if door: o += lib.poly([(-50, -170), (-50 + 100 * (1 - door), -176), (-50 + 100 * (1 - door), 4), (-50, 0)], "#6A5034", 3)
    o += lib.rect(130, -140, 70, 60, "#2A2218" if not lit else "#C89A50", 3) + "".join(lib.line(140 + i * 17, -140, 140 + i * 17, -80, 3, lib.INK) for i in range(4))
    o += lib.poly([(-310, -160), (-150, -340), (150, -340), (310, -160)], roof)
    o += lib.poly([(-150, -340), (150, -340), (138, -356), (-138, -356)], _M._mix(roof, "#000000", 0.2))
    o += "".join(ST([(-290 + i * 36, -166), (-140 + i * 24 + (i % 3) * 4, -334)], 2, _M._mix(roof, "#000000", 0.3), 0.55) for i in range(17))
    o += ST([(-300, -168), (300, -168)], 4, _M._mix(roof, "#000000", 0.35))
    for px in (-270, 270): o += lib.rect(px - 7, -168, 14, 168, "#8A7040", 2)
    return lib.g(o, f"translate({x},{y}) scale({s})")
def chong(x, y, w=260, s=1.0):
    o = SH([(-w / 2, -70), (w / 2, -70), (w / 2, -56), (-w / 2, -56)], "#B89A5A", 3)
    o += "".join(lib.line(-w / 2 + 8 + i * (w - 16) / 10, -68, -w / 2 + 8 + i * (w - 16) / 10, -58, 2, lib.INK) for i in range(11))
    for lx in (-w / 2 + 14, w / 2 - 14): o += lib.line(lx, -56, lx, 0, 7, "#8A7040")
    return lib.g(o, f"translate({x},{y}) scale({s})")
def rao(x1, x2, y, h=110, tod=None):
    tod = tod or TOD(); c = "#9A8452" if tod != "night" else "#4A4434"
    o = ST([(x1, y - h * 0.4), (x2, y - h * 0.42)], 6, c) + ST([(x1, y - h * 0.8), (x2, y - h * 0.82)], 6, c)
    return o + "".join(ST([(xx, y), (xx + 3, y - h - (xx * 7) % 18)], 7, c) for xx in range(int(x1), int(x2), 34))
def ao(x, y, w=420, tod=None):
    tod = tod or TOD(); c = {"night": "#22303A", "dusk": "#6A7A7A"}.get(tod, "#7A9A9A")
    return SH([(x - w / 2, y), (x - w * 0.3, y - 40), (x + w * 0.3, y - 44), (x + w / 2, y - 4), (x + w * 0.3, y + 34), (x - w * 0.3, y + 30)], c, 3) + "".join(ST([(x - 80 + i * 60 + 10 * math.sin(tt() + i), y - 6 + i * 6), (x - 40 + i * 60 + 10 * math.sin(tt() + i), y - 6 + i * 6)], 2, "#E8EEF0", 0.5) for i in range(3))
def chuoi(x, y, s=1.0, broken=False, tod=None):
    tod = tod or TOD(); c = "#6A8A3E" if tod != "night" else "#2E3A2A"; trunk = "#8A9A5A" if tod != "night" else "#3A4030"
    o = SH([(-14, 0), (14, 0), (10, -200), (-10, -200)], trunk, 3)
    sw = 6 * math.sin(tt() * 1.3)
    leaves = [(-1, -60), (1, -40), (-1, 10), (1, 30)] if not broken else [(-1, 120), (1, 150)]
    for k, (sd, ang) in enumerate(leaves):
        o += f'<g transform="rotate({ang + sw} 0 -200)">' + SH([(0, -200), (sd * 60, -250), (sd * 160, -236), (sd * 190, -210), (sd * 120, -200)], c, 3) + ST([(0, -200), (sd * 185, -212)], 2, None, 0.5) + '</g>'
    return lib.g(o, f"translate({x},{y}) scale({s})")
def vuon(y=600, tod=None, ruined=False):
    tod = tod or TOD(); c = "#7A8A4A" if tod != "night" else "#2E3428"
    o = ""
    for r in range(3):
        for i in range(10):
            cx = 80 + i * 124 + r * 30; cy = y + r * 40
            o += SH([(cx - 30, cy), (cx, cy - (8 if ruined else 30)), (cx + 30, cy)], c if not ruined else "#8A7A4A", 2.5)
    return o
def den_dau(x, y, s=1.0, on=True):
    o = SH([(-22, 0), (22, 0), (16, -30), (-16, -30)], "#6A5A3A", 3) + SH([(-12, -30), (12, -30), (16, -70), (0, -84), (-16, -70)], "#E8E2D0", 3, op=0.6)
    if on: o += lib.ell(0, -54, 5 + 1.5 * math.sin(tt() * 9), 10, "#FFB040", 0) + glow(0, -54, 70, "#FFC870", 0.5)
    return lib.g(o, f"translate({x},{y}) scale({s})")
def bat(x, y, s=1.0, food=None):
    o = SH([(-34, -26), (34, -26), (24, 0), (-24, 0)], "#E8E2D2", 3) + ST([(-30, -14), (30, -14)], 3, "#4A6A9A", 0.8)
    if food == "rau": o += SH([(-30, -26), (-10, -40), (14, -38), (30, -26)], "#5E8A3A", 2.5)
    if food == "com": o += SH([(-30, -26), (-6, -42), (20, -40), (30, -26)], "#F6F2E8", 2.5)
    if food == "chuoi": o += SH([(-26, -26), (-14, -44), (16, -44), (26, -26)], "#C8B88A", 2.5)
    return lib.g(o, f"translate({x},{y}) scale({s})")
def am_che(x, y, s=1.0):
    return lib.g(SH([(-36, 0), (-44, -40), (-20, -66), (20, -66), (44, -40), (36, 0)], "#8A6A4A", 3) + ST([(44, -40), (76, -58)], 6, "#8A6A4A") + lib.ell(0, -66, 18, 6, "#6A5034", 2.5), f"translate({x},{y}) scale({s})")
def goi_vai(x, y, s=1.0):
    return lib.g(SH([(-34, 0), (-40, -30), (-6, -48), (30, -40), (38, -6)], "#8E3A2A", 3) + SH([(-8, -46), (0, -64), (10, -46)], "#8E3A2A", 2.5) + ST([(-20, -30), (20, -28)], 2, None, 0.5), f"translate({x},{y}) scale({s})")
def bep(x, y, s=1.0, fire=True):
    o = "".join(SH([(px - 26, 0), (px + 26, 0), (px + 18, -40), (px - 18, -40)], "#5A4A3A", 3) for px in (-50, 0, 50))
    if fire:
        f = 1 + 0.15 * math.sin(tt() * 11)
        o += SH([(-40, -36), (-10, -36 - 70 * f), (0, -50), (16, -36 - 90 * f), (40, -36)], "#E8862A", 3) + SH([(-16, -36), (4, -36 - 44 * f), (20, -36)], "#F6D24A", 0) + glow(0, -70, 160, "#FFA040", 0.45)
    o += SH([(-60, -40), (60, -40), (50, -90), (-50, -90)], "#2A2622", 3)
    return lib.g(o, f"translate({x},{y}) scale({s})")
def trang(x, y, r=46):
    return glow(x, y, r * 2.6, "#F4E6B0", 0.35) + lib.circ(x, y, r, "#F2E4B0", 3)
def bg_lang(tod=None, house_x=None, house_s=0.9, lit=False, bamboo=True):
    tod = tod or TOD()
    o = sky_v(tod)
    if tod == "night": o += trang(1080, 120)
    if bamboo: o += tre(140, 470, 300, tod=tod) + tre(1150, 470, 260, tod=tod)
    o += ground(460, tod=tod)
    if house_x is not None: o += nha_tranh(house_x, 470, house_s, lit=lit, tod=tod)
    return o
def interior(tod=None, lamp=True):
    tod = tod or TOD(); wall = "#5A4634" if tod == "night" else "#8A6E50"
    o = lib.rect(0, 0, 1280, 720, wall) + "".join(ST([(0, 120 + i * 90), (1280, 116 + i * 90)], 2, None, 0.15) for i in range(5))
    o += SH([(-10, 0), (1290, 0), (1290, 70), (-10, 90)], "#4A3A22", 3) + "".join(ST([(i * 70, 0), (i * 70 + 30, 80)], 2, None, 0.4) for i in range(20))
    o += lib.rect(0, 560, 1280, 160, "#4A3C2E" if tod == "night" else "#6E5A44")
    return o

# ================= LÀNG ĐÔNG XÁ (Tắt đèn) =================
def dinh(x, y, s=1.0, tod=None):
    """Đình làng: mái ngói cong vút đầu đao, cột lim, nền cao."""
    tod = tod or TOD(); roof = "#5A3A2E" if tod != "night" else "#2A1E1A"; wall = "#8A6A4E" if tod != "night" else "#3A2E24"
    o = lib.poly([(-420, 0), (420, 0), (400, -40), (-400, -40)], "#8A7A66")
    for px in (-330, -170, 0, 170, 330): o += lib.rect(px - 14, -300, 28, 260, "#6A3A22", 3)
    o += lib.rect(-360, -300, 720, 12, wall)
    o += lib.poly([(-470, -290), (-300, -440), (300, -440), (470, -290)], roof)
    o += SH([(-480, -300), (-520, -340), (-470, -300)], roof, 3) + SH([(480, -300), (520, -340), (470, -300)], roof, 3)   # đầu đao
    o += "".join(ST([(-440 + i * 40, -296), (-290 + i * 26, -434)], 2, "#3A2418", 0.5) for i in range(23))
    o += lib.rect(-300, -452, 600, 14, "#3A2418", 2)
    return lib.g(o, f"translate({x},{y}) scale({s})")
def trong(x, y, s=1.0, hit=False):
    """Trống cái trên giá; hit=True rung khi đánh."""
    sh_ = 3 * math.sin(tt() * 30) if hit else 0
    o = lib.rect(-80, -20, 12, 20, "#5A3A22") + lib.rect(68, -20, 12, 20, "#5A3A22")
    o += lib.ell(sh_, -100, 90, 80, "#8A2A1E", 4) + lib.ell(sh_ - 30, -100, 50, 72, "#E8D8B0", 3) + "".join(lib.circ(sh_ - 70 + i * 20, -168 + abs(i - 3) * 6, 3, "#C8A040", 0) for i in range(7))
    if hit: o += "".join(ST([(-140 - i * 16, -150 + i * 30), (-170 - i * 20, -160 + i * 34)], 3, "#F2E4B0", 0.7) for i in range(3))
    return lib.g(o, f"translate({x},{y}) scale({s})")
def sap(x, y, w=300):
    return lib.rect(x - w / 2, y - 70, w, 22, "#4A2A1A", 4) + lib.rect(x - w / 2 + 10, y - 48, 16, 48, "#3A2014") + lib.rect(x + w / 2 - 26, y - 48, 16, 48, "#3A2014")
def nha_ngoi(x, y, s=1.0, tod=None):
    """Nhà gạch mái ngói của nhà giàu (Nghị Quế): tường vôi, cửa bức bàn, mái ngói đỏ."""
    tod = tod or TOD(); wall = "#E2D6BC" if tod != "night" else "#5A5446"; roof = "#9A4A32" if tod != "night" else "#3A2420"
    o = lib.rect(-300, -230, 600, 230, wall) + "".join(lib.rect(-240 + i * 120, -190, 90, 190, "#6A3A22", 3) for i in range(5))
    o += lib.poly([(-350, -220), (-260, -340), (260, -340), (350, -220)], roof) + "".join(ST([(-330 + i * 30, -226), (-250 + i * 22, -334)], 2, "#5A2A1E", 0.5) for i in range(23))
    return lib.g(o, f"translate({x},{y}) scale({s})")
def cong_gach(x, y, s=1.0):
    o = lib.rect(-170, -260, 60, 260, "#B8A88A", 3) + lib.rect(110, -260, 60, 260, "#B8A88A", 3) + lib.poly([(-200, -260), (200, -260), (170, -300), (-170, -300)], "#7A3A2A")
    return lib.g(o, f"translate({x},{y}) scale({s})")
def san_gach(y=520, tod=None):
    tod = tod or TOD(); c = "#B87A5A" if tod != "night" else "#4A3A34"
    o = lib.rect(0, y, 1280, 720 - y, c, 0)
    return o + "".join(ST([(0, y + 30 + i * 40), (1280, y + 30 + i * 40)], 2, "#8A5A40", 0.5) for i in range(6)) + "".join(ST([(i * 80 + (k % 2) * 40, y + 30 + k * 40), (i * 80 + (k % 2) * 40, y + 70 + k * 40)], 2, "#8A5A40", 0.4) for i in range(17) for k in range(5))
def ro_cho(x, y, s=1.0, n=4):
    """Rổ tre đựng ổ chó con mới đẻ, mắt nhắm."""
    o = SH([(-80, -50), (80, -50), (64, 0), (-64, 0)], "#B89A5A", 3) + "".join(ST([(-70 + i * 20, -48), (-56 + i * 16, -2)], 1.5, "#8A6A3A", 0.6) for i in range(8))
    for i in range(n):
        cx = -48 + i * 32; o += lib.ell(cx, -54, 18, 13, ["#D9A441", "#E8E2D2", "#3A3230", "#C88A3A"][i % 4], 2.5) + ST([(cx + 4, -58), (cx + 10, -58)], 2)
    return lib.g(o, f"translate({x},{y}) scale({s})")
def chua_ty_ban(): pass
def bong_den(x, y, s=1.0, on=True):   # đèn dầu treo/đặt (dùng lại den_dau)
    return den_dau(x, y, s, on)
def cang(x, y, s=1.0):   # cáng tre khiêng người
    return lib.g(ST([(-220, 0), (220, 0)], 8, "#9A7A44") + ST([(-220, 24), (220, 24)], 8, "#9A7A44") + "".join(ST([(-180 + i * 60, 0), (-180 + i * 60, 24)], 4, "#8A6A3A") for i in range(7)), f"translate({x},{y}) scale({s})")

# ================= NỘI THẤT (cảnh trong nhà phải đúng là trong nhà) =================
def trong_nha_tranh(tod=None, lamp=False, door=True, bep_=True):
    """Bên trong túp lều tranh: vách đất trộn rơm, cột tre, kèo tre đỡ mái rạ nhìn từ trong, nền đất nện,
    cửa liếp mở ra sân (ánh sáng ngoài trời), cửa sổ chấn song tre, chum nước, nồi đất, góc bếp rơm."""
    tod = tod or TOD(); night = tod == "night"
    wall = "#5A4632" if night else "#9C7C58"; floor = "#3E3226" if night else "#7A6248"; post = "#6A5434" if night else "#A88A58"
    o = lib.rect(0, 0, 1280, 720, wall)
    o += "".join(ST([(0, 150 + i * 70 + (i % 2) * 8), (1280, 146 + i * 70)], 2, None, 0.12) for i in range(6))         # vết trát vách
    o += "".join(ST([(40 + (i * 97) % 1200, 200 + (i * 61) % 300), (60 + (i * 97) % 1200, 206 + (i * 61) % 300)], 2, "#C8A870", 0.35) for i in range(24))  # sợi rơm
    # mái rạ + kèo tre nhìn từ trong
    o += lib.poly([(0, 0), (1280, 0), (1280, 120), (640, 40), (0, 120)], "#6A5432" if not night else "#2E2418")
    o += "".join(ST([(i * 64, 0), (i * 64 + 10, 120 - abs(i * 64 - 640) * 0.12)], 2, "#4A3A22", 0.5) for i in range(21))
    o += ST([(0, 120), (640, 40), (1280, 120)], 10, post) + ST([(0, 150), (1280, 150)], 9, post)
    for px in (90, 1190): o += lib.rect(px - 12, 120, 24, 460, post, 3)
    # nền đất
    o += lib.rect(0, 560, 1280, 160, floor) + "".join(ST([(i * 90, 600 + (i % 3) * 30), (i * 90 + 40, 602 + (i % 3) * 30)], 2, None, 0.15) for i in range(15))
    # cửa liếp mở ra sân
    if door:
        sky = {"night": "#1A2232", "dusk": "#E0A070", "dawn": "#D8C0A0"}.get(tod, "#E8E0C8")
        o += lib.rect(960, 230, 170, 330, sky, 3) + (lib.rect(960, 470, 170, 90, "#A48A62" if not night else "#2A2A2C", 0) if True else "")
        if not night: o += glow(1045, 400, 240, "#FFF0C8", 0.35)
        o += lib.poly([(1130, 230), (1200, 214), (1200, 576), (1130, 560)], "#8A7040") + "".join(ST([(1140 + i * 12, 226 - i * 3), (1140 + i * 12, 566 + i * 2)], 2, "#5A4628", 0.6) for i in range(5))
    # cửa sổ chấn song
    o += lib.rect(300, 230, 150, 110, "#1A2232" if night else "#E8E0C8", 3) + "".join(lib.rect(312 + i * 30, 230, 10, 110, post, 2) for i in range(5))
    # chum, nồi đất
    o += SH([(150, 560), (140, 500), (160, 460), (230, 460), (250, 500), (240, 560)], "#6A4A32", 3.5) + lib.ell(195, 462, 36, 10, "#3A2A1E", 2.5)
    o += SH([(820, 560), (812, 528), (870, 520), (880, 560)], "#7A5A3A", 3)
    if bep_: o += bep(260, 660, 0.6, fire=not night or lamp)
    if lamp: o += den_dau(470, 470, 0.85) + glow(470, 420, 420, "#FFC870", 0.28)
    return o
def trong_nha_giau(tod=None, kind="nghi"):
    """Gian giữa nhà giàu, vẽ cụ thể:
    - nền gạch Bát Tràng, bốn cột lim, xà ngang chạm, mái ngói nhìn từ trong (rui, mè);
    - vách sau là dãy cửa bức bàn chạm ô hộc; giữa là ban thờ gia tiên: hoành phi sơn son thếp vàng, đôi câu đối, lư hương, đôi hạc đồng, đèn nến;
    - kind="nghi": nhà Nghị Quế ở làng — tủ chè, bình trà, ống nhổ bằng đồng cạnh sập, điếu ống, chậu cau cảnh, đồng hồ quả lắc (của nhà giàu mới);
    - kind="cuco": dinh quan cụ trên tỉnh — đèn treo pha lê, sập khảm xà cừ, bình phong, câu đối dài, tranh tứ bình, rèm che lối vào buồng trong."""
    tod = tod or TOD(); night = tod == "night"
    o = lib.rect(0, 0, 1280, 720, "#6A3E2A")
    # mái ngói từ trong: rui dọc, mè ngang
    o += lib.rect(0, 0, 1280, 64, "#3A2218") + "".join(ST([(i * 48, 0), (i * 48, 64)], 3, "#2A160E", 0.7) for i in range(28)) + "".join(ST([(0, 14 + k * 16), (1280, 14 + k * 16)], 2, "#5A3424", 0.6) for k in range(3))
    o += lib.rect(0, 64, 1280, 26, "#4A2A1C", 3) + "".join(lib.circ(40 + i * 80, 77, 5, "#C8A040", 0) for i in range(16))      # xà chạm
    # vách sau: cửa bức bàn
    for i in range(8):
        x0 = 20 + i * 158
        o += lib.rect(x0, 110, 150, 450, "#5A3020", 3) + lib.rect(x0 + 14, 126, 122, 150, "#6A3A26", 2) + lib.rect(x0 + 14, 296, 122, 120, "#6A3A26", 2) + lib.rect(x0 + 14, 432, 122, 110, "#6A3A26", 2)
        o += "".join(ST([(x0 + 30 + k * 30, 136), (x0 + 30 + k * 30, 266)], 2, "#3A1E12", 0.6) for k in range(4))
    # ban thờ giữa
    o += lib.rect(420, 140, 440, 70, "#8A1E1A", 4) + lib.rect(426, 146, 428, 58, "none", 2) + text(640, 190, "PHÚC · ĐỨC · LƯU · QUANG", 22, "#E8C050", bold=True)
    o += lib.rect(380, 150, 30, 320, "#8A1E1A", 3) + lib.rect(870, 150, 30, 320, "#8A1E1A", 3) + "".join(lib.rect(386, 166 + k * 50, 18, 30, "#E8C050", 0, 0.8) + lib.rect(876, 166 + k * 50, 18, 30, "#E8C050", 0, 0.8) for k in range(6))
    o += lib.rect(470, 380, 340, 30, "#4A2414", 4) + lib.rect(490, 410, 300, 110, "#3A1E10", 3)
    o += SH([(610, 380), (600, 350), (640, 336), (680, 350), (670, 380)], "#B08A3A", 3) + "".join(ST([(628 + k * 10, 338), (626 + k * 12, 300)], 2, "#B83A2A") for k in range(3))   # lư hương
    for hx in (520, 760): o += ST([(hx, 380), (hx, 320)], 4, "#8A7A4A") + SH([(hx - 10, 322), (hx + 4, 290), (hx + 18, 300), (hx + 6, 326)], "#8A7A4A", 2.5)          # đôi hạc
    for nx in (560, 720): o += lib.rect(nx - 6, 340, 12, 40, "#E8D8B0", 2) + (lib.ell(nx, 334, 4, 8, "#FFB040", 0) + glow(nx, 334, 40, "#FFC870", 0.5) if not night else "")
    if kind == "nghi":
        o += lib.rect(940, 300, 220, 220, "#2E1A12", 4) + lib.rect(956, 316, 188, 70, "#4A2A1C", 2) + lib.rect(956, 400, 188, 100, "#4A2A1C", 2)        # tủ chè
        o += SH([(1010, 300), (1004, 270), (1030, 258), (1056, 270), (1050, 300)], "#3A6A8A", 3) + lib.ell(1100, 296, 30, 8, "#C8C0A8", 2)            # bình, khay chén
        o += lib.rect(130, 200, 90, 220, "#3A2016", 4) + lib.circ(175, 260, 34, "#E8DCC0", 3) + ST([(175, 260), (175, 238)], 3) + ST([(175, 260), (192, 266)], 3) + ST([(175, 300), (175 + 14 * math.sin(tt() * 3), 390)], 3, "#C8A040")   # đồng hồ quả lắc
        o += SH([(250, 560), (240, 520), (290, 510), (300, 560)], "#B08A3A", 3)                                                                     # ống nhổ đồng
        o += SH([(1180, 560), (1170, 500), (1220, 500), (1210, 560)], "#6A4A3A", 3) + "".join(ST([(1195, 500), (1180 + k * 14, 430 - k * 10)], 3, "#5A7A3A") for k in range(3))  # chậu cau cảnh
    else:
        o += ST([(640, 90), (640, 120)], 2, "#C8A040") + SH([(600, 120), (680, 120), (664, 160), (616, 160)], "#E8E2D2", 3, op=0.85) + "".join(lib.circ(608 + k * 16, 166, 4, "#DCE8F0", 1.5) for k in range(5))  # đèn treo pha lê
        if not night: o += glow(640, 150, 160, "#FFF0C0", 0.4)
        o += lib.rect(940, 220, 280, 300, "#2A1A12", 4) + "".join(lib.rect(950 + k * 68, 232, 60, 276, ["#7A8A6A", "#8A6A5A", "#6A7A8A", "#8A8A5A"][k], 2) for k in range(4))   # tranh tứ bình
        o += lib.rect(40, 130, 220, 430, "#8A1E1A", 0, 0.85) + "".join(ST([(60 + k * 40, 130), (64 + k * 40, 560)], 3, "#6A1612", 0.6) for k in range(5))                  # rèm buồng trong
    o += lib.rect(0, 560, 1280, 160, "#9A5A3E") + "".join(ST([(0, 580 + k * 34), (1280, 580 + k * 34)], 2, "#6A3A28", 0.5) for k in range(5)) + "".join(ST([(i * 70 + (k % 2) * 35, 580 + k * 34), (i * 70 + (k % 2) * 35, 614 + k * 34)], 2, "#6A3A28", 0.4) for i in range(19) for k in range(4))
    for cx in (340, 940): o += lib.rect(cx - 16, 90, 32, 470, "#2E1A10", 3) + lib.rect(cx - 24, 540, 48, 22, "#5A5048", 2)     # cột lim, chân tảng đá
    if night: o += lib.rect(0, 0, 1280, 720, "#000000", 0, 0.45)
    return o
def buong_ngu(tod="night", lamp=False):
    """Buồng người ở trong dinh quan cụ: vách gỗ, giường tre trải chiếu, màn vải buông, cửa buồng then cài, rương gỗ, đèn dầu đặt trên rương."""
    o = lib.rect(0, 0, 1280, 720, "#3A2A20") + "".join(ST([(i * 80, 0), (i * 80, 560)], 2, "#2A1E16", 0.6) for i in range(17))
    o += lib.rect(0, 560, 1280, 160, "#4A3226") + lib.rect(140, 470, 560, 30, "#8A6A3A", 3) + "".join(lib.rect(150 + k * 520, 500, 20, 60, "#6A4A2A") for k in range(2))   # giường tre
    o += lib.poly([(140, 120), (700, 120), (720, 470), (120, 470)], "#E8E2D2") + lib.rect(0, 0, 1280, 720, "#000000", 0, 0.0)
    o = o.replace('fill="#E8E2D2"', 'fill="#E8E2D2" fill-opacity="0.35"')
    o += lib.rect(960, 160, 200, 400, "#5A3A24", 4) + lib.rect(1050, 340, 50, 12, "#C8A040", 2)                                                          # cửa buồng, then cài
    o += lib.rect(780, 470, 140, 90, "#5A3A22", 3) + den_dau(850, 470, 0.7, lamp)
    o += lib.rect(0, 0, 1280, 720, "#000000", 0, 0.3 if not lamp else 0.1)
    return o
def sap_gu(x, y, w=420):
    return lib.rect(x - w / 2, y - 74, w, 26, "#2A160E", 4) + lib.rect(x - w / 2, y - 48, w, 30, "#3A2014", 3) + "".join(lib.circ(x - w / 2 + 30 + i * (w - 60) / 6, y - 33, 6, "#C8A040", 0) for i in range(7)) + lib.rect(x - w / 2 + 8, y - 18, 20, 18, "#2A160E") + lib.rect(x + w / 2 - 28, y - 18, 20, 18, "#2A160E")
def cong_duong(tod=None):
    """Huyện đường: sảnh lớn, biển 'HUYỆN ĐƯỜNG', án thư phủ vải đỏ, lọng, giá gươm giáo, nền gạch."""
    o = lib.rect(0, 0, 1280, 720, "#5A3424") + lib.rect(0, 0, 1280, 60, "#2E1A12") + "".join(lib.rect(120 + i * 360, 0, 36, 560, "#2E1A12", 3) for i in range(4))
    o += lib.rect(470, 80, 340, 70, "#1E1A16", 4) + text(640, 128, "HUYỆN ĐƯỜNG", 30, "#E8C050", bold=True)
    o += ST([(1080, 560), (1080, 220)], 6, "#4A3020") + SH([(1000, 240), (1080, 190), (1160, 240)], "#C8A040", 3)
    o += "".join(ST([(200 + i * 24, 560), (200 + i * 24, 260)], 4, "#6A6A72") + SH([(190 + i * 24, 262), (200 + i * 24, 230), (210 + i * 24, 262)], "#9A9AA2", 2) for i in range(4))
    o += lib.rect(0, 560, 1280, 160, "#8A5A40") + "".join(ST([(0, 590 + i * 34), (1280, 590 + i * 34)], 2, "#5A3A28", 0.5) for i in range(4))
    return o

# =================== CHIẾC LƯỢC NGÀ: sông nước Nam Bộ, căn cứ rừng ===================
def dua_nuoc(x, y, s=1.0, tod=None):
    """Bụi dừa nước ven sông: tàu lá kép mọc thẳng từ mặt nước, cong vồng, lá chét nhỏ hai bên."""
    tod = tod or TOD(); c = {"night": "#22302A", "dusk": "#4E5A34"}.get(tod, "#5A7A3E"); lc = _M._mix(c, "#FFFFFF", 0.2)
    o = ""
    for i, ang in enumerate((-62, -40, -18, 4, 24, 46, 66)):
        a = math.radians(ang - 90 + 3 * math.sin(tt() * 0.9 + i)); L = 230 - abs(ang) * 0.9
        tip = (L * math.cos(a) * 1.15, L * math.sin(a)); mid = (tip[0] * 0.45, tip[1] * 0.62 - 20)
        o += ST([(0, 0), mid, tip], 5, "#6A6A3A" if tod != "night" else "#2E3428")
        for k in range(1, 9):
            t = k / 9; px = mid[0] * 2 * t * (1 - t) + tip[0] * t * t; py = mid[1] * 2 * t * (1 - t) + tip[1] * t * t
            for sd in (-1, 1):
                o += lib.poly([(px, py), (px + sd * 26 - tip[0] * 0.05, py + 18), (px + sd * 8, py + 8)], c if (k + i) % 2 else lc, 1.6)
    return lib.g(o, f"translate({x},{y}) scale({s})")
def dua(x, y, s=1.0, lean=14, tod=None):
    """Cây dừa: thân cong có ngấn, tán lá lông chim rủ."""
    tod = tod or TOD(); c = {"night": "#22302A", "dusk": "#4E5A34"}.get(tod, "#5E7E40"); tr = "#8A7450" if tod != "night" else "#3A3428"
    top = (lean * 3, -420)
    o = SH([(-14, 0), (14, 0), (top[0] + 9, top[1]), (top[0] - 9, top[1])], tr, 3.5) + "".join(ST([(top[0] * k / 12 - 12, -k * 35), (top[0] * k / 12 + 12, -k * 35 - 4)], 2, None, 0.5) for k in range(12))
    for i in range(8):
        a = i * 45 + 8 * math.sin(tt() * 0.8 + i); r = math.radians(a)
        tip = (top[0] + 170 * math.cos(r), top[1] + 60 + 70 * abs(math.sin(r)) + (30 if math.sin(r) < 0 else 60))
        mid = (top[0] + 90 * math.cos(r), top[1] - 30)
        o += ST([top, mid, tip], 5, c)
        for k in range(1, 7):
            t = k / 7; px = top[0] * (1 - t) ** 2 + mid[0] * 2 * t * (1 - t) + tip[0] * t * t; py = top[1] * (1 - t) ** 2 + mid[1] * 2 * t * (1 - t) + tip[1] * t * t
            o += ST([(px, py), (px + 6, py + 34)], 4, c, 0.9) + ST([(px, py), (px - 10, py + 30)], 4, _M._mix(c, "#FFFFFF", 0.15), 0.9)
    o += "".join(lib.circ(top[0] + dx, top[1] + 14, 13, "#6A5A2A", 2.5) for dx in (-16, 4, 22))
    return lib.g(o, f"translate({x},{y}) scale({s})")
def song(y=470, tod=None, far=True):
    """Trời + dòng sông Nam Bộ rộng, bờ xa có dải dừa nước, mặt nước gợn sóng lăn tăn."""
    tod = tod or TOD()
    wcol = {"day": "#8AA49A", "dusk": "#C0906A", "night": "#1E2A36", "dawn": "#9AA8B0"}[tod]; wdk = _M._mix(wcol, "#000000", 0.18)
    o = sky_v(tod)
    if far:
        o += SH([(-20, y), (1300, y - 10), (1300, y - 40), (-20, y - 34)], {"night": "#1E2820", "dusk": "#5A5A38"}.get(tod, "#6A7A4A"), 0)
        o += "".join(dua_nuoc(40 + i * 120 + (i % 3) * 20, y - 20, 0.32 + (i % 2) * 0.08, tod) for i in range(11))
    o += lib.rect(0, y, 1280, 720 - y, wcol) + lib.rect(0, y, 1280, 30, wdk, 0, 0.5)
    o += "".join(ST([(((i * 173) % 1300) - 40 + 20 * math.sin(tt() * 0.6 + i), y + 40 + (i * 37) % (680 - y)), (((i * 173) % 1300) + 30 + 20 * math.sin(tt() * 0.6 + i), y + 40 + (i * 37) % (680 - y))], 2.5, "#F2F0E4" if tod != "night" else "#5A6A80", 0.45) for i in range(26))
    return o
def bo_song(x1, x2, y, tod=None):
    """Bờ đất bên này: dải đất thoai thoải xuống nước."""
    tod = tod or TOD(); col = {"day": "#A48A62", "dusk": "#8A6A4A", "night": "#2E2E30", "dawn": "#8E7A62"}[tod]
    return SH([(x1, y - 10), (x2 - 60, y - 16), (x2 + 40, y + 60), (x2 + 60, 740), (x1, 740)], col, 3) + SH([(x1, y + 20), (x2 - 40, y + 14), (x2 + 10, y + 50), (x1, y + 60)], _M._mix(col, "#5A7A3A", 0.35), 0, 0.6)
def ben(x, y, s=1.0, tod=None):
    """Bến nước: cầu ván nhỏ trên cọc đóng xuống sông."""
    tod = tod or TOD(); w = "#8A6A44" if tod != "night" else "#3A3028"
    o = lib.rect(-10, -14, 230, 18, w, 3) + "".join(lib.line(-10 + k * 23, -14, -10 + k * 23, 4, 2, lib.INK) for k in range(10))
    o += "".join(lib.rect(px, 4, 12, 90, _M._mix(w, "#000000", 0.25), 2.5) for px in (10, 100, 200))
    return lib.g(o, f"translate({x},{y}) scale({s})")
def xuong(x, y, s=1.0, flip=False, tod=None, front=False):
    """Xuồng ba lá: thân gỗ mảnh, mũi cong. front=True chỉ vẽ mạn trước (đè lên chân người ngồi/đứng trong xuồng)."""
    tod = tod or TOD(); w = "#5A4430" if tod != "night" else "#2A2420"; lt = _M._mix(w, "#FFFFFF", 0.2)
    bob = 3 * math.sin(tt() * 1.6)
    body = SH([(-210, -40), (-150, -8), (150, -8), (220, -46), (200, -22), (160, 12), (-160, 12), (-196, -18)], w, 4)
    rim = ST([(-210, -40), (-150, -20), (150, -20), (220, -46)], 4, lt)
    o = (body + rim) if front else (SH([(-200, -40), (210, -44), (150, -26), (-150, -24)], _M._mix(w, "#000000", 0.35), 3))
    if front: o += "".join(ST([(-120 + k * 60, 16), (-90 + k * 60, 16)], 2, "#F2F0E4", 0.5) for k in range(5))
    return lib.g(o, f"translate({x},{y + bob}) scale({-s if flip else s},{s})")
def nha_la(x, y, s=1.0, tod=None, lit=False):
    """Nhà lá Nam Bộ: mái lá dừa nước thấp, dày, vách lá dừng bằng lá, cột gỗ, hiên trước rộng, cửa mở."""
    tod = tod or TOD(); night = tod == "night"
    wall = {"night": "#3A3428", "dusk": "#8A7448"}.get(tod, "#A8905E"); roof = {"night": "#33301F", "dusk": "#7A6A3E"}.get(tod, "#8E7E4E")
    o = lib.poly([(-250, 0), (-250, -170), (250, -170), (250, 0)], wall)
    o += "".join(ST([(-246 + k * 22, -168), (-244 + k * 22, -4)], 2, _M._mix(wall, "#000000", 0.3), 0.45) for k in range(23))   # vách lá dựng
    o += lib.rect(-60, -150, 110, 150, "#5A3A1E" if lit else "#1E1812", 3) + (glow(-5, -80, 90, "#FFC870", 0.55) if lit else "")
    o += lib.rect(110, -130, 80, 56, "#2A2218" if not lit else "#C89A50", 3)
    o += lib.poly([(-330, -150), (-200, -300), (200, -300), (330, -150)], roof)
    o += "".join(ST([(-320 + i * 30, -152), (-196 + i * 19, -296)], 2.2, _M._mix(roof, "#000000", 0.3), 0.6) for i in range(22))
    o += ST([(-334, -150), (334, -150)], 5, _M._mix(roof, "#000000", 0.35))
    for px in (-300, 300): o += lib.rect(px - 7, -152, 14, 152, "#6A5434", 2)
    return lib.g(o, f"translate({x},{y}) scale({s})")
def trong_nha_la(tod=None, lamp=False, photo=True):
    """Trong nhà lá Nam Bộ: vách lá, cột gỗ, kèo tre, nền đất; bộ ván gỗ kê giữa; bàn thờ nhỏ, khung ảnh ba má treo vách; cửa mở ra sông."""
    tod = tod or TOD(); night = tod == "night"
    wall = "#4A3E2A" if night else "#A08A5C"; floor = "#3A3024" if night else "#7E6648"; post = "#5A4630" if night else "#8A6E44"
    o = lib.rect(0, 0, 1280, 720, wall) + "".join(ST([(k * 26, 90), (k * 26 + 3, 560)], 2, _M._mix(wall, "#000000", 0.3), 0.4) for k in range(50))
    o += lib.poly([(0, 0), (1280, 0), (1280, 100), (640, 30), (0, 100)], "#5A4A2E" if not night else "#2A2418") + "".join(ST([(i * 64, 0), (i * 64 + 8, 100 - abs(i * 64 - 640) * 0.1)], 2, "#3A2E1A", 0.5) for i in range(21))
    o += ST([(0, 100), (640, 30), (1280, 100)], 10, post) + ST([(0, 128), (1280, 128)], 9, post)
    for px in (70, 1210): o += lib.rect(px - 12, 100, 24, 470, post, 3)
    o += lib.rect(0, 560, 1280, 160, floor)
    sky = {"night": "#1A2232", "dusk": "#E0A070"}.get(tod, "#DCE2D0"); wat = {"night": "#1E2A36", "dusk": "#C0906A"}.get(tod, "#8AA49A")
    o += lib.rect(960, 220, 190, 340, sky, 3) + lib.rect(960, 430, 190, 130, wat, 0) + dua_nuoc(1060, 440, 0.35, tod) + (glow(1055, 380, 240, "#FFF0C8", 0.3) if not night else "")
    if photo:   # bàn thờ nhỏ + khung ảnh hai vợ chồng chụp chung
        o += lib.rect(420, 330, 260, 24, "#4A2E1C", 3) + lib.rect(440, 354, 220, 130, "#3A2416", 3)
        o += lib.rect(500, 190, 100, 120, "#3A2416", 4) + lib.rect(510, 200, 80, 100, "#C8B89A", 0)
        o += lib.circ(534, 232, 12, "#8A7A62", 0) + lib.circ(566, 230, 12, "#8A7A62", 0) + lib.rect(522, 246, 24, 50, "#4A4038", 0) + lib.rect(554, 244, 24, 52, "#2E2E30", 0)
        o += SH([(530, 330), (526, 314), (550, 310), (552, 330)], "#B08A3A", 2.5) + "".join(ST([(538 + k * 5, 312), (536 + k * 6, 290)], 1.6, "#B83A2A") for k in range(3))
    if lamp: o += den_dau(300, 470, 0.85) + glow(300, 420, 420, "#FFC870", 0.3)
    if night: o += lib.rect(0, 0, 1280, 720, "#000000", 0, 0.18)
    return o
def bo_van(x, y, w=420, s=1.0):
    """Bộ ván gỗ (phản) Nam Bộ: ba tấm ván dày ghép, chân gỗ vuông; mặt ván cao 64 (dùng sit_cross đặt y-64 / sit_bench y)."""
    o = lib.rect(-w / 2, -64, w, 18, "#7A5A38", 3) + "".join(ST([(-w / 2 + k * w / 3, -64), (-w / 2 + k * w / 3, -46)], 2, None, 0.6) for k in range(1, 3))
    o += lib.rect(-w / 2, -46, w, 10, "#5A4028", 2) + "".join(lib.rect(px - 8, -36, 16, 36, "#4A3420", 2) for px in (-w / 2 + 16, w / 2 - 16))
    return lib.g(o, f"translate({x},{y}) scale({s})")
def mam_com(x, y, s=1.0):
    """Mâm cơm đặt trên bộ ván: nồi cơm, dĩa cá kho, tô canh, chén đũa."""
    o = lib.ell(0, 0, 120, 20, "#8A6A3A", 3.5) + SH([(-90, -4), (-84, -40), (-40, -42), (-34, -4)], "#4A4A50", 3) + lib.ell(-62, -42, 28, 7, "#2A2A30", 2.5)
    o += lib.ell(10, -10, 36, 10, "#E8E2D2", 3) + "".join(lib.ell(-2 + k * 14, -14, 8, 5, "#C88A3A", 1.5) for k in range(2))
    o += SH([(56, -8), (52, -30), (96, -30), (92, -8)], "#E8E2D2", 3) + ST([(40, -4), (70, -20)], 2.5, "#8A6A3A")
    return lib.g(o, f"translate({x},{y}) scale({s})")
def rung(tod=None, dense=True):
    """Rừng căn cứ miền Đông: thân cây cao thẳng, dây leo, tán lá dày, nền lá mục, nắng xuyên vệt."""
    tod = tod or TOD(); night = tod == "night"
    o = lib.rect(0, 0, 1280, 720, {"night": "#141C18", "dusk": "#4A4A30"}.get(tod, "#5A6E4A"))
    for i in range(14):
        tx = (i * 97) % 1280; w = 26 + (i * 13) % 30; col = _M._mix("#5A4A34" if not night else "#2A2620", "#6A7A5A", (i % 3) * 0.15)
        o += SH([(tx - w / 2, 720), (tx + w / 2, 720), (tx + w * 0.3, 0), (tx - w * 0.3, 0)], col, 3, op=0.7 + (i % 2) * 0.3)
    o += "".join(lib.ell((i * 151) % 1280, 40 + (i * 29) % 160, 130, 70, _M._mix("#3E5A30" if not night else "#1A2618", "#000000", (i % 3) * 0.1), 3) for i in range(16))
    o += "".join(ST([((i * 211) % 1280, 0), ((i * 211) % 1280 + 30, 200), ((i * 211) % 1280 - 10, 380)], 3, "#4A5A2E", 0.8) for i in range(6))
    if not night: o += "".join(lib.poly([(200 + i * 300, 0), (260 + i * 300, 0), (420 + i * 300, 720), (300 + i * 300, 720)], "#FFF4C8", 0, 0.1) for i in range(4))
    o += lib.rect(0, 560, 1280, 160, "#5A4A30" if not night else "#221E18") + "".join(lib.ell((i * 89) % 1280, 590 + (i * 31) % 120, 18, 6, "#8A6A3A" if not night else "#3A3024", 0, 0.7) for i in range(30))
    return o
def lan(x, y, s=1.0, tod=None):
    """Lán dã chiến: mái lá trên khung cây, sạp tre kê thấp."""
    tod = tod or TOD(); r = "#6A6A3A" if tod != "night" else "#2A2A1E"
    o = "".join(lib.rect(px - 7, -260, 14, 260, "#5A4630", 2) for px in (-220, 220))
    o += lib.poly([(-280, -250), (0, -330), (280, -250), (250, -230), (-250, -230)], r) + "".join(ST([(-260 + k * 30, -244), (-4 + k * 1, -322)], 2, _M._mix(r, "#000000", 0.3), 0.5) for k in range(18))
    return lib.g(o, f"translate({x},{y}) scale({s})")
def may_bay(x, y, s=1.0):
    """Bóng máy bay chiến đấu xa (không phù hiệu)."""
    o = SH([(-90, 0), (60, -6), (96, 0), (60, 8), (-90, 6)], "#5A5E66", 3) + SH([(-10, 0), (30, 0), (-30, 50), (-50, 50)], "#4A4E56", 3) + SH([(-80, 0), (-60, 0), (-90, -30), (-100, -30)], "#4A4E56", 3)
    return lib.g(o, f"translate({x},{y}) scale({s})")
def khoi(x, y, s=1.0, op=0.6):
    return "".join(lib.circ(x + k * 30 * s + 6 * math.sin(tt() + k), y - k * 40 * s - tt() * 8 % 30, (40 + k * 12) * s, "#8A867C", 0, op * (1 - k * 0.15)) for k in range(5))
def luoc_to(x, y, s=1.0, chu=True):
    """Chiếc lược ngà cận cảnh: sống lược bản rộng hơi cong, chữ khắc trên sống; hàng răng ngắn, dày, đều."""
    o = SH([(-250, -50), (-120, -74), (120, -74), (250, -50), (256, 26), (-256, 26)], "#EEE4C8", 5)
    o += "".join(SH([(-244 + k * 15.4, 24), (-236 + k * 15.4, 24), (-237 + k * 15.4, 138), (-243 + k * 15.4, 138)], "#EAE0C2", 2.2) for k in range(32))
    o += ST([(-236, 14), (236, 14)], 2, "#B8A878", 0.8) + ST([(-236, -40), (0, -60), (236, -40)], 2, "#B8A878", 0.6) + glow(-80, -20, 170, "#FFF8D8", 0.3)
    if chu: o += lib.text(0, -6, "Yêu nhớ tặng Thu con của ba", 27, "#6A5434", bold=True, font="DejaVu Serif")
    return lib.g(o, f"translate({x},{y}) scale({s})")
