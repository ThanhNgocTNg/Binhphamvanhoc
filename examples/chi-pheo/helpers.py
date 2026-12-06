import sys, math
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'scripts'))
import lib
from lib import *

def lo_gach(x, y, s=1):
    return g(poly([(-160, 0), (-120, -170), (120, -170), (160, 0)], "#8C3B2E") + poly([(-60, 0), (-60, -80), (0, -120), (60, -80), (60, 0)], "#1B1712")
             + hatch(-140, -30, 140, -30, 5, 0, -30, 0.35, 3) + poly([(-30, -170), (-20, -230), (20, -230), (30, -170)], "#6B2B22"),
             f"translate({x},{y}) scale({s})")

def chuoi(x, y, h=300, sw=0):
    sw = sw + 2 * math.sin(lib.T * 1.1 + x * 0.01)
    leaves = "".join(g(poly([(0, 0), (lx, ly), (lx * 0.9, ly + 30)], "#5E8C3E", 4), f"rotate({sw*2} 0 0)") for lx, ly in [(-160, -40), (150, -60), (-120, -120), (110, -140), (0, -170)])
    return g(poly([(-14, 0), (14, 0), (10, -h), (-10, -h)], "#7A8A4A") + g(leaves, f"translate(0,{-h})"), f"translate({x},{y}) rotate({sw} 0 0)")

def chai(x, y, s=1, r=0):
    return g(poly([(-16, 0), (16, 0), (18, -70), (8, -90), (8, -120), (-8, -120), (-8, -90), (-18, -70)], "#6E8C6A") + rect(-9, -130, 18, 12, "#8C3B2E", 3), f"translate({x},{y}) rotate({r}) scale({s})")

def dao(x, y, s=1, r=0):
    return g(poly([(-10, 0), (10, 0), (8, 70), (-8, 70)], "#5E3A22") + poly([(-12, 0), (12, 0), (4, -150), (-2, -160)], "#C9C9C9"), f"translate({x},{y}) rotate({r}) scale({s})")

def dia_thit(x, y, s=1):
    return g(ell(0, 0, 80, 18, "#F4EAD6") + "".join(poly([(dx - 18, -4), (dx + 14, -10), (dx + 18, 4), (dx - 14, 10)], "#9E4A3A", 3) for dx in (-40, 0, 40)), f"translate({x},{y}) scale({s})")

def sap(x, y, w=520):
    return poly([(x, y), (x + w, y), (x + w + 30, y + 50), (x - 30, y + 50)], "#5A2E1E") + rect(x - 30, y + 50, w + 60, 26, "#3E1E14", 4) \
        + "".join(rect(x - 20 + i * (w / 2), y + 76, 26, 60, "#3E1E14", 4) for i in range(3))

def bars(x0=0, x1=1280):
    return "".join(rect(x, 0, 22, 720, "#2B2620", 4) for x in range(x0 + 40, x1, 110)) + rect(0, 60, 1280, 20, "#2B2620", 4) + rect(0, 640, 1280, 20, "#2B2620", 4)

def chain(x1, y1, x2, y2, n=10):
    return "".join(ell(x1 + (x2 - x1) * i / n, y1 + (y2 - y1) * i / n, 14, 9, "none", 4) for i in range(n + 1))

def steam(x, y, h=120):
    return "".join(path(f"M{x+dx} {y} C{x+dx-20} {y-h*0.3},{x+dx+20} {y-h*0.6},{x+dx} {y-h}", col="#F4EAD6", w=4, op=0.7 - 0.2 * abs(math.sin(lib.T * 2 + dx))) for dx in (-20, 0, 20))

def chao(x, y, s=1):
    return g(bowl(0, 0, 1.0, "com") + poly([(-20, -10), (0, -22), (14, -8)], "#6F8F3E", 3) + steam(0, -16, 110), f"translate({x},{y}) scale({s})")

def cua_dong(x, y, w=150, h=220, eyes=False):
    out = poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], "#5A3E28") + line(x + w / 2, y, x + w / 2, y + h, 4)
    if eyes:
        out += ell(x + w / 2, y + h * 0.4, 16, 6, "#F4EAD6", 3) + circ(x + w / 2, y + h * 0.4, 4, INK, 0)
    return out

def nha(x, y, s=1, lit=False):
    return hut(x, y, s, lit=lit)

def card(lines, bg1="#8C3B2E", bg2="#1B1712", size=60, col="#F4EAD6"):
    out = bg_split(bg1, bg2, None, 0.55)
    n = len(lines); y0 = 360 - (n - 1) * (size + 24) / 2 + size / 3
    for i, l in enumerate(lines):
        out += text(640, y0 + i * (size + 24), l, size, col, bold=True)
    return out

def wave_lines(x, y, n=4):
    return "".join(path(f"M{x+i*40} {y-30-i*10} Q{x+20+i*40} {y} {x+i*40} {y+30+i*10}", w=4, col="#EBC45A", op=0.8 - i * 0.15) for i in range(n))
