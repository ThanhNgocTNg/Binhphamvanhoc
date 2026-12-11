import os
import math, random
INK = "#1B1712"
W, H = 1280, 720
PAPER = "#E9DCC0"
SW = 5  # stroke width
T = 0.0
def _ph(x, y): return (x * 0.013 + y * 0.007) % 6.283
def _blink(ph):
    u = (T + ph) % 3.3
    return max(0.0, 1 - abs(u - 0.1) / 0.1) if u < 0.2 else 0.0

def g(body, tf="", op=1, extra=""):
    o = f' opacity="{op}"' if op != 1 else ""
    t = f' transform="{tf}"' if tf else ""
    return f'<g{t}{o}{extra}>{body}</g>'

FIG = os.environ.get("FIG", "minhhoa")  # "minhhoa": nhân vật kiểu tranh minh họa cổ điển (minhhoa.py)
ROUND = float(os.environ.get("ROUND", "0") or 0)  # >0: bo tròn góc đa giác/hình chữ nhật (bán kính tối đa, đơn vị viewBox)

def _round_d(pts, r):
    n = len(pts); seg = []
    for i in range(n):
        a, p, b = pts[i - 1], pts[i], pts[(i + 1) % n]
        la = math.hypot(a[0] - p[0], a[1] - p[1]) or 1; lb = math.hypot(b[0] - p[0], b[1] - p[1]) or 1
        ka = min(r / la, 0.45); kb = min(r / lb, 0.45)
        seg.append(((p[0] + (a[0] - p[0]) * ka, p[1] + (a[1] - p[1]) * ka), p, (p[0] + (b[0] - p[0]) * kb, p[1] + (b[1] - p[1]) * kb)))
    d = f"M{seg[0][0][0]:.1f} {seg[0][0][1]:.1f}"
    for p1, p, p2 in seg:
        d += f" L{p1[0]:.1f} {p1[1]:.1f} Q{p[0]:.1f} {p[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}"
    return d + " Z"

def poly(pts, fill, sw=SW, op=1, stroke=INK):
    o = f' opacity="{op}"' if op != 1 else ""
    if ROUND and len(pts) >= 3:
        return f'<path d="{_round_d(pts, ROUND)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"{o}/>'
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"{o}/>'

def rect(x, y, w, h, fill, sw=0, op=1, stroke=INK):
    o = f' opacity="{op}"' if op != 1 else ""
    rx = f' rx="{min(ROUND * 0.6, abs(w) / 4, abs(h) / 4):.1f}"' if ROUND and (w < 1200 or h < 700) else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}"{rx} fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{o}/>'

def circ(x, y, r, fill, sw=SW, op=1, stroke=INK):
    o = f' opacity="{op}"' if op != 1 else ""
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{o}/>'

def ell(x, y, rx, ry, fill, sw=SW, op=1):
    o = f' opacity="{op}"' if op != 1 else ""
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" stroke-width="{sw}"{o}/>'

def line(x1, y1, x2, y2, w=4, col=INK, op=1):
    o = f' opacity="{op}"' if op != 1 else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"{o}/>'

def path(d, fill="none", w=4, col=INK, op=1):
    o = f' opacity="{op}"' if op != 1 else ""
    return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{o}/>'

def text(x, y, s, size=40, fill="#F4EAD6", anchor="middle", bold=False, font="DejaVu Serif"):
    b = ' font-weight="bold"' if bold else ""
    s = s.replace("&", "&amp;").replace("<", "&lt;")
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{b}>{s}</text>'

def hatch(x1, y1, x2, y2, n, dx, dy, op=0.3, w=3, col=INK):
    return g("".join(line(x1 + i * dx, y1 + i * dy, x2 + i * dx, y2 + i * dy, w, col) for i in range(n)), op=op)

def svg(body, bg=PAPER):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="2560" height="1440" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{bg}"/>{body}</svg>'

# ---------------- characters ----------------
WHO = {
    "lao":   dict(skin="#D9A877", dark="#B9804F", light="#E8C29A", hair="khan", goatee=True, mustache=True, thin_mustache=True, mc="#E6DECE", hc="#D8D2C4", shirt="#5E4A3A", shirt2="#7A6250", wrinkle=True),
    "chidau":   dict(skin="#D8A67C", dark="#C2926A", light="#F0CAA2", hair="bun", female=True, lipstick=False, shirt="#6E4A34", shirt2="#7E5A44"),
    "anhdau":   dict(skin="#B8A07E", dark="#98805E", light="#CCB898", hair="short", stubble=True, wrinkle=True, shirt="#5E5244", shirt2="#6E6254"),
    "caity":    dict(skin="#D2AA84", dark="#C6986E", light="#F4D0A8", hair="bob", female=True, shirt="#8A6A50", shirt2="#9A7A60"),
    "thangdan": dict(skin="#D0A680", dark="#C2926A", light="#F2CAA4", hair="short", shirt="#7A6A54", shirt2="#8A7A64"),
    "nghique":  dict(skin="#EEC6A2", dark="#C4946C", light="#F2CCA8", hair="short", mustache=True, shirt="#1E1C22", shirt2="#2E2C32"),
    "banghi":   dict(skin="#F0CCA8", dark="#C89C74", light="#F6D4B0", hair="bun", female=True, lipstick=True, shirt="#4A2E3E", shirt2="#5A3E4E"),
    "lytruong": dict(skin="#D6A67C", dark="#B6865C", light="#E8BE96", hair="short", mustache=True, thin_mustache=True, shirt="#24222A", shirt2="#34323A"),
    "caile":    dict(skin="#CE9C70", dark="#AE7C50", light="#E2B48A", hair="short", mustache=True, thin_mustache=True, shirt="#2A3448", shirt2="#3A4458"),
    "nguoinha": dict(skin="#BE8A5E", dark="#9E6A3E", light="#D2A27A", hair="short", stubble=True, shirt="#2A2620", shirt2="#3A3630"),
    "quanphu":  dict(skin="#F0C8A4", dark="#CA9E76", light="#F6D6B2", hair="short", mustache=True, shirt="#3A2448", shirt2="#4A3458"),
    "cuco":     dict(skin="#DEB48E", dark="#BE946E", light="#EECAA6", hair="short", goatee=True, mustache=True, thin_mustache=True, mc="#F2EEE4", bc="#F4F0E8", wrinkle=True, shirt="#5A4A3A", shirt2="#6A5A4A"),
    "balao":    dict(skin="#D4A67E", dark="#B4865E", light="#E6BE98", hair="bun", female=True, wrinkle=True, shirt="#6A5A4A", shirt2="#7A6A5A"),
    "ngotatto": dict(skin="#D8AA82", dark="#B88A62", light="#EAC29C", hair="short", mustache=True, thin_mustache=True, goatee=True, mc="#2A2420", bc="#2A2420", shirt="#2A2626", shirt2="#3A3636"),
    "danong": dict(skin="#C8946A", dark="#A8744A", light="#DCAE84", hair="short", shirt="#6A5E4A", shirt2="#7A6E5A"),
    "danba":  dict(skin="#DCAA80", dark="#BC8A60", light="#ECC29C", hair="bun", female=True, shirt="#7A5A44", shirt2="#8A6A54"),
    "pholy":  dict(skin="#DEAE84", dark="#BE8E64", light="#EEC6A0", hair="short", mustache=True, shirt="#1E1C22", shirt2="#2E2C32"),
    "chure":  dict(skin="#E0B088", dark="#C09068", light="#F0C8A2", hair="short", shirt="#2A2A3A", shirt2="#3A3A4A"),
    "namcao": dict(skin="#DCAE86", dark="#BC8E66", light="#ECC6A0", hair="short", shirt="#E8E2D2", shirt2="#F2EEE4"),
    "cobe":   dict(skin="#E2B48A", dark="#C2946A", light="#F2CCA4", hair="short", shirt="#8A7A5A", shirt2="#9A8A6A"),
    "binhtu": dict(skin="#C9966A", dark="#A8784E", light="#DDB088", hair="khanxep", mustache=True, thin_mustache=True, stubble=True, shirt="#2A2622", shirt2="#3A3632"),
    "conlh": dict(skin="#D4A274", dark="#B3825A", light="#E6BC92", hair="short", shirt="#8A6A48", shirt2="#9A7A58"),
    "muc":   dict(skin="#C08C5E", dark="#A0704A", light="#D6A880", hair="khan_brown", stubble=True, shirt="#4E5A4A", shirt2="#5E6A5A"),
    "xien":  dict(skin="#CC9A6C", dark="#AC7A50", light="#E0B48C", hair="short", shirt="#5A4A5A", shirt2="#6A5A6A"),
    "giao":  dict(skin="#DDB088", dark="#BD865A", light="#ECCCA6", hair="short", glasses=True, hc="#5A5450", mustache=True, thin_mustache=True, mc="#4A4440", wrinkle=True, shirt="#3E5C76", shirt2="#5A7A94"),
    "binh":  dict(skin="#C48D5C", dark="#9E6A3E", light="#D8A878", hair="red_khan", stubble=True, shirt="#8C3B2E", shirt2="#A9503E"),
    "bagiao":dict(skin="#E6B98C", dark="#C4946A", light="#F2D2B0", hair="bun", shirt="#6B4E3A", shirt2="#86664E"),
    "con":   dict(skin="#D9A06A", dark="#B47E4E", light="#E8BE8E", hair="short", shirt="#4E5A3A", shirt2="#6A7650"),
    "cogai": dict(skin="#EDC39A", dark="#CFA07A", light="#F6DCBE", hair="long", shirt="#B4513A", shirt2="#C96A50"),
    "bahac": dict(skin="#E6C9A8", dark="#CDAE8C", light="#F2E0CA", hair="bun", shirt="#9C8A78", shirt2="#B5A390"),
    "namcao":dict(skin="#C8A27C", dark="#A8825C", light="#DDBC98", hair="short", shirt="#3B3A36", shirt2="#55534D"),
    "dan1":  dict(skin="#C9966A", dark="#A8784E", light="#DDB088", hair="khan_brown", shirt="#6E5A44", shirt2="#857058"),
    "dan2":  dict(skin="#D4A47A", dark="#B3845A", light="#E6BE96", hair="bun", shirt="#4F4A5E", shirt2="#686378"),
    "chi":   dict(skin="#D9A06A", dark="#B47E4E", light="#E8BE8E", hair="short", shirt="#6A5A3A", shirt2="#857250"),
    "chiphe":dict(skin="#B07A4E", dark="#8E5C36", light="#C99668", hair="bald", scar=True, tattoo=True, stubble=True, shirt="#2B2620", shirt2="#3E3630"),
    "bakien":dict(skin="#E2B48A", dark="#C0905E", light="#F0CCA4", hair="khanxep", mustache=True, wrinkle=True, shirt="#1F2A3A", shirt2="#34425A"),
    "lycuong":dict(skin="#DDB088", dark="#BB8C60", light="#EBC8A2", hair="khanxep", mustache=True, shirt="#3A2A4A", shirt2="#52406A"),
    "thino": dict(skin="#C58E62", dark="#A06C44", light="#D8A67C", hair="bun", ugly=True, shirt="#6B5A3A", shirt2="#857250"),
    "baco":  dict(skin="#C9A07A", dark="#A8805A", light="#DDB894", hair="khan_brown", wrinkle=True, shirt="#3A2E28", shirt2="#544238"),
    "baba":  dict(skin="#F0CBA4", dark="#D4A880", light="#F8E0C4", hair="bun", shirt="#A33A5A", shirt2="#BE5474"),
    "linh":  dict(skin="#C9966A", dark="#A8784E", light="#DDB088", hair="non", shirt="#2F3D5A", shirt2="#46557A"),
    "xuan":  dict(skin="#E0B080", dark="#C0905E", light="#F0CCA0", hair="short", hc="#C0392B", shirt="#E8E4D8", shirt2="#C9C3B0"),
    "xuanvest": dict(skin="#E0B080", dark="#C0905E", light="#F0CCA0", hair="short", hc="#C0392B", tie=True, shirt="#2F3D5A", shirt2="#46557A"),
    "phodoan": dict(skin="#F0CBA4", dark="#D4A880", light="#F8E0C4", hair="bun", lipstick=True, shirt="#8C3B6A", shirt2="#A85484"),
    "vanminh": dict(skin="#E6BC92", dark="#C49670", light="#F2D2B0", hair="short", tie=True, shirt="#3E3A36", shirt2="#57524C"),
    "bavanminh": dict(skin="#F0CBA4", dark="#D4A880", light="#F8E0C4", hair="bob", lipstick=True, shirt="#3E6A6B", shirt2="#56857F"),
    "typn":  dict(skin="#E2B98E", dark="#C08A5E", light="#F0D2AE", hair="beret", stubble=True, shirt="#6A4A7A", shirt2="#85629A"),
    "cuhong": dict(skin="#D9B48A", dark="#B9906A", light="#E8CCA8", hair="khanxep", beard=True, wrinkle=True, shirt="#5A2E1E", shirt2="#74412E"),
    "cuto":  dict(skin="#D8C4A8", dark="#BBA688", light="#E8D8C2", hair="khan", beard=True, wrinkle=True, shirt="#8A7A66", shirt2="#A39480"),
    "tuyet": dict(skin="#F2D0AA", dark="#D6AC86", light="#FAE2C6", hair="bob", lipstick=True, shirt="#E06A8A", shirt2="#EC8AA4"),
    "tutan": dict(skin="#E2B48A", dark="#C0905E", light="#F0CCA4", hair="short", shirt="#8A7A3A", shirt2="#A39450"),
    "ongphan": dict(skin="#DDB088", dark="#BB8C60", light="#EBC8A2", hair="short", mustache=True, tie=True, shirt="#4A4A3A", shirt2="#626250"),
    "docto": dict(skin="#EFD2B4", dark="#CFAE90", light="#F8E4CE", hair="short", hc="#5A4A3A", glasses=True, mustache=True, shirt="#F0F0EC", shirt2="#D8D8D2"),
    "su":    dict(skin="#E0B080", dark="#C0905E", light="#F0CCA0", hair="bald", shirt="#C9822A", shirt2="#E09A3E"),
    "vuaxiem": dict(skin="#C9966A", dark="#A8784E", light="#DDB088", hair="crown", shirt="#B5823F", shirt2="#D4A24F"),
    "tay":   dict(skin="#F2D6C0", dark="#D8B8A0", light="#FAE8D8", hair="short", hc="#D9B45A", shirt="#E8E4D8", shirt2="#C9C3B0"),
    "dam":   dict(skin="#F2D6C0", dark="#D8B8A0", light="#FAE8D8", hair="long", hc="#D9B45A", lipstick=True, shirt="#4A7AA8", shirt2="#6694C0"),
    "canhsat": dict(skin="#C9966A", dark="#A8784E", light="#DDB088", hair="kepi", shirt="#2F3D5A", shirt2="#46557A"),
    "hoasi": dict(skin="#E8BE96", dark="#C8986E", light="#F4D6B4", hair="strawhat", stubble=True, mustache=True, shirt="#3C5AA8", shirt2="#5577C4"),
    "chidau": dict(skin="#D6A274", dark="#B07E52", light="#E8BC8E", hair="moqua", shirt="#5A4632", shirt2="#74603F"),
    "anhdau": dict(skin="#C4A078", dark="#9E7C58", light="#D6B690", hair="khan_brown", stubble=True, wrinkle=True, shirt="#7A6A52", shirt2="#938268"),
    "caity": dict(skin="#DCA676", dark="#B88252", light="#ECC092", hair="bob", shirt="#8A5A3A", shirt2="#A27050"),
    "thangdan": dict(skin="#D6A070", dark="#B27C4E", light="#E8BA8C", hair="bald", shirt="#6A6A4A", shirt2="#828262"),
    "nghique": dict(skin="#E8BE92", dark="#C89A6E", light="#F4D4AE", hair="khanxep", mustache=True, shirt="#2A2A3A", shirt2="#40405A"),
    "banghi": dict(skin="#EEC6A0", dark="#CEA27C", light="#F8DCC0", hair="bun", lipstick=True, shirt="#7A2E3A", shirt2="#964452"),
    "lytruong": dict(skin="#DDB088", dark="#BB8C60", light="#EBC8A2", hair="khanxep", mustache=True, shirt="#1E2A3A", shirt2="#33425A"),
    "caile": dict(skin="#C48E5E", dark="#A06C40", light="#D8A878", hair="non", mustache=True, stubble=True, shirt="#2E4A6A", shirt2="#46628A"),
    "nguoinha": dict(skin="#C08A5C", dark="#9C6A40", light="#D4A274", hair="red_khan", stubble=True, shirt="#4A3A2A", shirt2="#62503C"),
    "balao": dict(skin="#D8BC9A", dark="#BCA07E", light="#E8D2B6", hair="khan_brown", wrinkle=True, shirt="#5A5048", shirt2="#726860"),
    "tuan": dict(skin="#EBC6A0", dark="#CBA27C", light="#F6DCBE", hair="khanxep", glasses=True, mustache=True, shirt="#5A2E1E", shirt2="#7A4430"),
    "cuco": dict(skin="#E2C8A8", dark="#C4AA8A", light="#F0DCC4", hair="bald", beard=True, wrinkle=True, shirt="#4A2A4A", shirt2="#643E64"),
    "belikov": dict(skin="#E6D6C2", dark="#C2B29E", light="#F4EADC", hair="bowler", darkglasses=True, collar=True, cc="#4A4E5A", shirt="#5A5E6A", shirt2="#6E7280"),
    "varenka": dict(skin="#F0C8A4", dark="#D4A07A", light="#F8DCC2", hair="bun", hc="#3A2418", lipstick=True, female=True, skirt="#C0392B", shirt="#F4D35E", shirt2="#E8B830"),
    "kovalenko": dict(skin="#C8946A", dark="#A6724A", light="#DCAE86", hair="short", hc="#1E1A16", mustache=True, shirt="#F4EADC", shirt2="#D8CCB6"),
    "burkin": dict(skin="#E2BE9A", dark="#C29C78", light="#F0D4B6", hair="bald", beard=True, bc="#2A2420", bc2="#1E1A16", shirt="#4E5A3A", shirt2="#667252"),
    "ivan": dict(skin="#DDB894", dark="#BB9670", light="#ECD0B0", hair="cap", mustache=True, wrinkle=True, shirt="#6A4A30", shirt2="#84624A"),
    "afanasy": dict(skin="#D2AA84", dark="#B08862", light="#E4C29E", hair="short", hc="#8A8A80", stubble=True, wrinkle=True, shirt="#8A7A5A", shirt2="#A29272"),
    "hieutruong": dict(skin="#E8C4A0", dark="#C8A07C", light="#F4D8BC", hair="short", hc="#6A6A6A", glasses=True, beard=True, bc="#9A9A92", bc2="#7A7A72", shirt="#2A3A5A", shirt2="#3E5070"),
    "bagiaonga": dict(skin="#EEC8A6", dark="#CEA482", light="#F8DCC4", hair="bun", hc="#6A4A30", female=True, skirt="#4A3A6A", shirt="#7A5A9A", shirt2="#9474B4"),
    "mavra": dict(skin="#D8B08A", dark="#B88E68", light="#E8C8A4", hair="scarf", hc="#7A2E2E", wrinkle=True, female=True, skirt="#3A3A3A", shirt="#5A4A3A", shirt2="#746454"),
    # Invisible Rain (Cơn mưa vô hình)
    "makita": dict(skin="#E2BC98", dark="#C29A76", light="#F0D2B2", hair="slick", hc="#2A2624", tie=True, shirt="#1C1C24", shirt2="#2E2E38"),
    "kawakami": dict(skin="#D6AA80", dark="#B68A62", light="#E8C4A0", hair="crew", hc="#141210", scar=True, stubble=True, shirt="#2A2420", shirt2="#3E3630"),
    "kento": dict(skin="#EAC6A4", dark="#CAA484", light="#F6DAC0", hair="sidepart", hc="#2E2420", stubble=True, shirt="#5A606A", shirt2="#727884"),
    "ito": dict(skin="#E6C2A2", dark="#C6A282", light="#F4D8BC", hair="slick", hc="#1A1614", shirt="#1A1A20", shirt2="#2A2A32"),
    "kobayashi": dict(skin="#DCB08A", dark="#BC906A", light="#ECCAA6", hair="slick", hc="#C8A040", shirt="#B8862A", shirt2="#D0A04A"),
    "fujimoto": dict(skin="#D8B08C", dark="#B8906C", light="#E8C8A8", hair="bald_side", hc="#8A8680", glasses=True, tie=True, shirt="#4A4A54", shirt2="#5E5E6A"),
    "chie": dict(skin="#F2D0B0", dark="#D2AE8E", light="#FCE2C8", hair="long_straight", hc="#2A1E18", female=True, shirt="#C8D0DC", shirt2="#DCE2EA", skirt="#4A5266"),
    "atsushi": dict(skin="#D8B496", dark="#B89476", light="#E8CAB0", hair="thinning", hc="#8A8680", wrinkle=True, shirt="#6A5E50", shirt2="#7E7262"),
    "imaizumi": dict(skin="#E0BC9A", dark="#C09C7A", light="#F0D2B4", hair="sidepart", hc="#6A6660", glasses=True, tie=True, shirt="#3A4050", shirt2="#4E5466"),
    "reiko": dict(skin="#F0CCA8", dark="#D0A684", light="#FADCC0", hair="long", hc="#1E1A1E", lipstick=True, female=True, skirt="#262A36", shirt="#2E3446", shirt2="#444C64"),
    "reiko17": dict(skin="#F0CCA8", dark="#D0A684", light="#FADCC0", hair="long", hc="#1E1A1E", female=True, skirt="#2A3550", shirt="#F4F0E8", shirt2="#2A3550"),
    "kikuta": dict(skin="#DDB48C", dark="#BB9068", light="#ECCAA6", hair="short", hc="#1E1A16", tie=True, shirt="#5A6070", shirt2="#727A8C"),
    "ishikura": dict(skin="#D8B08A", dark="#B68C66", light="#E8C6A2", hair="short", hc="#8A8A88", glasses=True, wrinkle=True, tie=True, shirt="#5A4A3A", shirt2="#746252"),
    "yuda": dict(skin="#E2BA94", dark="#C09670", light="#F0D0AE", hair="short", hc="#3A2A1E", tie=True, shirt="#3A4A5A", shirt2="#526272"),
    "otsuka": dict(skin="#E4BC94", dark="#C29870", light="#F2D2AE", hair="short", hc="#1E1A16", tie=True, shirt="#3E4E6E", shirt2="#56688A"),
    "ioka": dict(skin="#E0B48A", dark="#BE9066", light="#EECAA2", hair="short", hc="#6A4A2A", tie=True, stubble=True, shirt="#6A6A5A", shirt2="#828272"),
    "gantetsu": dict(skin="#C8986C", dark="#A6764A", light="#DCAE84", hair="short", hc="#4A4A48", stubble=True, wrinkle=True, scar=True, shirt="#5A4630", shirt2="#745E46"),
    "kitami": dict(skin="#EEC8A2", dark="#CEA47E", light="#F8DCBE", hair="short", hc="#141418", glasses=True, tie=True, shirt="#1E2230", shirt2="#30364A"),
    "yukari": dict(skin="#EEDCCC", dark="#CEBCAC", light="#F8EEE2", hair="bob", hc="#141418", female=True, skirt="#3A3A40", shirt="#6A6A72", shirt2="#7E7E88"),
    "kokuoku": dict(skin="#E2C2A2", dark="#C4A484", light="#F0D8BE", hair="bald", glasses=True, wrinkle=True, shirt="#F2F0EA", shirt2="#D8D4CC"),
    "sata": dict(skin="#E8C29C", dark="#C89E78", light="#F4D6B6", hair="kepi", female=True, skirt="#1E2A4A", shirt="#2A3A5E", shirt2="#40527A"),
    "bannu": dict(skin="#EEC6A2", dark="#CEA27E", light="#F8DABE", hair="short", hc="#5A3A2A", female=True, skirt="#4A3A5A", shirt="#E08AA0", shirt2="#C8708A"),
    "nhavan": dict(skin="#E6C2A0", dark="#C69E7C", light="#F4D8BC", hair="short", hc="#3A3634", glasses=True, mustache=True, shirt="#5A4636", shirt2="#74604E", tie=True),
    # người dẫn chuyện (chủ kênh) — các phương án
    "nv1": dict(skin="#EAC6A2", dark="#CAA27E", light="#F6DABE", hair="sidepart", hc="#1E1A18", glasses=True, shirt="#2E3440", shirt2="#444C5C"),
    "ongsau": dict(skin="#B98A5E", dark="#9A6E46", light="#D2A47A", hair="short", scar=True, stubble=True, shirt="#26241F", shirt2="#3A3630"),
    "ongsau2": dict(skin="#B08058", dark="#906440", light="#C89A72", hair="short", scar=True, stubble=True, wrinkle=True, shirt="#3E4A34", shirt2="#4E5A44"),
    "bethu": dict(skin="#DEAE82", dark="#C2926A", light="#F2CCA4", hair="bob", female=True, shirt="#D88A5A", shirt2="#E49A6A"),
    "mathu": dict(skin="#D8A67C", dark="#BC8A62", light="#ECC29A", hair="bun", female=True, shirt="#4A5A6E", shirt2="#5A6A7E"),
    "bacba": dict(skin="#C08E62", dark="#A0724A", light="#D6A67C", hair="short", hc="#5A5450", mustache=True, mc="#4A4440", wrinkle=True, shirt="#5A4A38", shirt2="#6A5A48"),
    "bangoai": dict(skin="#D2A47C", dark="#B4865E", light="#E4BC96", hair="bun", hc="#C8C4BC", female=True, wrinkle=True, shirt="#2E2A26", shirt2="#3E3A36"),
    "thulon": dict(skin="#D6A478", dark="#BA8A5E", light="#EABE94", hair="long", female=True, shirt="#26241F", shirt2="#3A3630"),
    "langnu": dict(skin="#D0A078", dark="#B08058", light="#E4B890", hair="bun", female=True, wrinkle=True, shirt="#7A5A44", shirt2="#8A6A54"),
    "langnam": dict(skin="#BE8C60", dark="#9E6E46", light="#D2A47A", hair="short", stubble=True, shirt="#6A6A5E", shirt2="#7A7A6E"),
    "ongsau_cu": dict(skin="#C0926A", dark="#A07450", light="#D8AA80", hair="short", shirt="#26241F", shirt2="#3A3630"),
    "bacba_tre": dict(skin="#C08E62", dark="#A0724A", light="#D6A67C", hair="short", mustache=True, mc="#2A2420", shirt="#5A4A38", shirt2="#6A5A48"),
    "ngan_nho": dict(skin="#D8A878", dark="#BA8A5C", light="#ECC09A", hair="short", shirt="#E8E4D8", shirt2="#F2EEE4"),
    "halan_nho": dict(eyek=1.3, skin="#EBC4A0", dark="#D0A47E", light="#F8DCBE", hair="long", female=True, iris="#3E8AA8", shirt="#E8A8B0", shirt2="#F0B8C0"),
    "ngan": dict(skin="#D6A676", dark="#B8885A", light="#EABE96", hair="short", shirt="#EEEAE0", shirt2="#F6F2EA"),
    "ngan_lon": dict(skin="#C89A6C", dark="#AA7C50", light="#DEB48A", hair="short", stubble=True, shirt="#8A8A80", shirt2="#9A9A90"),
    "halan": dict(eyek=1.3, skin="#EEC8A6", dark="#D2A882", light="#FAE0C4", hair="long", female=True, iris="#3E8AA8", shirt="#F6F4EE", shirt2="#FFFFFF"),
    "halan_lon": dict(eyek=1.3, skin="#F0CCAA", dark="#D4AC86", light="#FBE2C8", hair="long", female=True, iris="#3E8AA8", shirt="#B8404E", shirt2="#C8505E"),
    "dung": dict(skin="#E0B48C", dark="#C49468", light="#F2CCA6", hair="long", shirt="#C8743A", shirt2="#D8844A"),
    "tralong_nho": dict(eyek=1.3, skin="#E8C09A", dark="#CCA078", light="#F6D8B8", hair="bob", female=True, iris="#3E8AA8", shirt="#9AB8D8", shirt2="#AAC8E8"),
    "tralong": dict(eyek=1.3, skin="#E6BC96", dark="#CA9C74", light="#F4D4B2", hair="long", female=True, iris="#3E8AA8", shirt="#A8C4E0", shirt2="#B8D4F0"),
    "banoi": dict(skin="#CFA27A", dark="#B08258", light="#E2BA94", hair="bun", hc="#D0CCC4", female=True, wrinkle=True, shirt="#6A5444", shirt2="#7A6454"),
    "cothung": dict(skin="#E2B690", dark="#C6966E", light="#F2CCA8", hair="bun", female=True, shirt="#7A5A8A", shirt2="#8A6A9A"),
    "baco": dict(skin="#EEC6A0", dark="#D2A67E", light="#FADCBC", hair="bun", female=True, shirt="#A83A3A", shirt2="#B84A4A"),
    "halan_bau": dict(eyek=1.3, skin="#EEC8A6", dark="#D2A882", light="#FAE0C4", hair="long", female=True, iris="#3E8AA8", shirt="#E8D8C0", shirt2="#F2E4CE"),
    "dung_vo": dict(skin="#E0B48C", dark="#C49468", light="#F2CCA6", hair="long", shirt="#F2F0EA", shirt2="#FFFFFF"),
    "bichhoang": dict(skin="#F0CCA8", dark="#D4AC86", light="#FBE2C8", hair="bob", female=True, shirt="#E8C040", shirt2="#F0D050"),
    "thayphu": dict(skin="#D0A47C", dark="#B08458", light="#E2BA94", hair="short", hc="#C8C4BC", mustache=True, mc="#C8C4BC", wrinkle=True, shirt="#D8D2C0", shirt2="#E6E0CE"),
    "onghn": dict(skin="#C49A70", dark="#A47C52", light="#D8B08A", hair="short", hc="#8A8680", wrinkle=True, shirt="#8A7A5A", shirt2="#9A8A6A"),
    "bahn": dict(skin="#D2A87E", dark="#B48A60", light="#E4BE98", hair="bun", hc="#5A5450", female=True, wrinkle=True, shirt="#5A6A7A", shirt2="#6A7A8A"),
    "banamtu": dict(skin="#CDA27C", dark="#AE8460", light="#E0B896", hair="bun", hc="#D0CCC4", female=True, wrinkle=True, shirt="#4A4A42", shirt2="#5A5A52"),
    "nv2": dict(skin="#E6C2A0", dark="#C69E7C", light="#F4D8BC", hair="slick", hc="#6A6660", glasses=True, mustache=True, tie=True, shirt="#5A4636", shirt2="#74604E"),
    "nv3": dict(skin="#F0CCAA", dark="#D0A886", light="#FADEC2", hair="bob", hc="#2A1E18", glasses=True, female=True, lipstick=True, shirt="#7A2E34", shirt2="#94464C", skirt="#2A2A30"),
    "nv4": dict(skin="#F2D0AE", dark="#D2AC8A", light="#FCE2C6", hair="long_low", hc="#3A2618", glasses=True, female=True, shirt="#C8B48A", shirt2="#DCCAA2", skirt="#3A3A40"),
    "phu":   dict(skin="#BF8C60", dark="#9C6E46", light="#D6A67C", hair="short", shirt="#2F3D3A", shirt2="#44544F"),
}

def face(x, y, s=1, who="lao", expr="neutral", flip=False, nod=0, op=1):
    if FIG == "minhhoa":
        import minhhoa; return minhhoa.face(x, y, s, who, expr, flip, nod, op)
    expr = {"calm": "neutral", "focus": "neutral", "stern": "neutral", "think": "neutral", "suspect": "sly", "tired": "sad", "fear": "shock", "talk": "smile"}.get(expr, expr)
    c = WHO[who]
    sk, dk, lt = c["skin"], c["dark"], c["light"]
    sx = -s if flip else s
    ph = _ph(x, y); nod = nod + 2.5 * math.sin(T * 1.4 + ph)
    if expr not in ("closed", "cry") and _blink(ph) > 0.5: expr = "closed"
    out = []
    hair = c.get("hair")
    # back hair (long / bun) behind head
    hc = c.get("hc", "#1E1A16")
    if hair == "long":
        out.append(poly([(-60, -120), (80, -130), (140, -40), (150, 200), (90, 260), (60, 120)], hc))
    if hair == "bob":
        out.append(poly([(-70, -110), (90, -130), (150, -30), (150, 110), (90, 120), (70, 20)], hc))
    if hair == "bun":
        out.append(poly([(60, -140), (130, -150), (150, -100), (110, -80)], "#1E1A16"))
    out.append(poly([(-80, -60), (-20, -120), (70, -110), (120, -40), (120, 60), (80, 120), (20, 150), (-40, 120), (-70, 60), (-100, 30), (-70, 0)], sk))
    out.append(poly([(70, -110), (120, -40), (120, 60), (60, 20), (50, -60)], dk))
    out.append(poly([(-100, 30), (-70, 0), (-60, 50), (-90, 48)], lt))
    out.append(poly([(-70, 60), (-40, 120), (20, 150), (-10, 90)], dk))
    out.append(poly([(80, -20), (130, -10), (135, 40), (95, 40)], sk))
    out.append(line(100, 0, 118, 20, 4))
    # hair / headwear
    if hair == "khan":
        out.append(poly([(-20, -120), (70, -110), (60, -140), (-10, -150)], "#EDE3CF"))
    elif hair == "khan_brown":
        out.append(poly([(-40, -100), (-20, -120), (70, -110), (90, -90), (70, -145), (-20, -152)], "#7A5A3A"))
    elif hair == "red_khan":
        out.append(poly([(-60, -80), (-20, -125), (75, -112), (110, -70), (90, -140), (-30, -158)], "#A33A2A"))
        out.append(poly([(100, -100), (150, -80), (120, -60)], "#A33A2A"))
    elif hair == "moqua":
        out.append(poly([(-70, -60), (-40, -128), (72, -122), (118, -60), (104, -110), (40, -160), (-30, -158), (-74, -110)], "#1E1A16"))
        out.append(poly([(10, -150), (34, -196), (58, -150)], "#1E1A16"))
        out.append(path("M-40 -128 Q30 -150 104 -110", w=3, col="#4A4038"))
    elif hair == "bald":
        out.append(path("M-10 -100 Q30 -118 60 -98", w=4, col="#E8C9A0"))
    elif hair == "khanxep":
        out.append(poly([(-70, -70), (-30, -128), (78, -118), (118, -60), (110, -100), (60, -150), (-20, -156), (-70, -110)], "#14110E"))
        out.append(hatch(-50, -100, 90, -110, 4, 0, -12, 0.6, 3, "#4A4038"))
    elif hair == "non":
        out.append(poly([(-130, -80), (20, -230), (160, -70)], "#C8A04A"))
        out.append(poly([(0, -210), (20, -230), (40, -210)], "#C0392B", 3))
    elif hair == "beret":
        out.append(poly([(-90, -70), (-40, -140), (80, -150), (140, -80), (100, -60), (-20, -80)], "#1E1A16"))
        out.append(line(20, -150, 30, -175, 6))
    elif hair == "strawhat":
        out.append(ell(30, -105, 170, 38, "#E8C45A", 5))
        out.append(poly([(-60, -110), (-40, -190), (100, -195), (120, -110)], "#E8C45A"))
        out.append(poly([(-58, -125), (118, -125), (119, -110), (-60, -110)], "#3C5AA8", 3))
        out.append(hatch(-30, -185, -50, -120, 7, 22, 0, 0.35, 3))
    elif hair == "crown":
        out.append(poly([(-60, -100), (-50, -190), (-15, -140), (20, -210), (55, -140), (90, -190), (100, -100)], "#EBC45A"))
        out.append(circ(20, -150, 10, "#C0392B", 3))
    elif hair == "bowler":  # mũ quả dưa
        out.append(poly([(-70, -95), (-60, -150), (-20, -185), (60, -185), (100, -150), (108, -100)], "#1E1E26"))
        out.append(poly([(-105, -92), (125, -100), (115, -80), (-95, -76)], "#14141C"))
        out.append(poly([(-66, -110), (106, -116), (106, -104), (-68, -98)], "#5A2E3A", 2))
    elif hair == "cap":  # mũ lưỡi trai thợ săn / kartuz
        out.append(poly([(-75, -90), (-55, -160), (85, -165), (110, -95)], "#5A5A3A"))
        out.append(poly([(60, -95), (160, -90), (150, -74), (55, -80)], "#2A2A1E"))
    elif hair == "scarf":  # khăn trùm đầu phụ nữ Nga
        out.append(poly([(-95, 20), (-80, -110), (-10, -165), (80, -150), (125, -70), (110, 10), (80, -40), (50, -100), (-20, -110), (-60, -60)], c.get("hc", "#A33A2A")))
        out.append(hatch(-40, -140, 40, -150, 6, 0, 18, 0.35, 3))
    elif hair == "kepi":
        out.append(poly([(-70, -90), (-50, -170), (90, -175), (110, -95)], "#2F3D5A"))
        out.append(poly([(-100, -90), (110, -95), (100, -75), (-90, -70)], "#1E1A16"))
    elif hair in ("short", "long", "bun", "bob"):
        out.append(poly([(-75, -55), (-25, -122), (72, -112), (118, -42), (95, -50), (60, -80), (0, -85), (-50, -40)], hc))
        if hair == "bun":
            out.append(poly([(-60, -70), (-20, -128), (80, -116), (110, -80), (70, -132), (-10, -150)], "#5A3E2A"))
    # beard / stubble
    if c.get("beard"):
        bc = c.get("bc", "#EFE8DA"); bc2 = c.get("bc2", "#CFC6B4")
        out.append(poly([(-40, 120), (20, 150), (60, 250), (10, 270), (-30, 210)], bc))
        out.append(poly([(20, 150), (80, 120), (70, 200), (60, 250)], bc2))
    if c.get("mustache"):
        out.append(poly([(-80, 66), (-20, 62), (20, 74), (-30, 76)], "#1E1A16", 3))
    if c.get("scar"):
        out.append(path("M-70 10 L-30 60 M-62 40 L-40 22 M30 30 L70 70", w=4, col="#7A2A22"))
    if c.get("ugly"):
        out.append(circ(-98, 34, 14, c["dark"], 4))
        out.append(circ(-10, 40, 7, c["dark"], 0, 0.7) + circ(40, -30, 6, c["dark"], 0, 0.7))
    if c.get("stubble"):
        out.append(hatch(-50, 100, -40, 120, 6, 14, 2, 0.5, 3))
    # expression
    if expr == "cry":
        out.append(path("M-36 -40 L0 -24 L28 -34", w=6))
        out.append(path("M-42 -6 L26 -6", w=6))
        out.append(path("M-4 6 C-8 30,-6 50,-10 66", col="#6FA3C7", w=6, op=0.9))
        ty = ((T * 0.8 + ph) % 1.0) * 120
        out.append(path(f"M-4 {70+ty} C-12 {84+ty},-12 {92+ty},-4 {96+ty} C4 {92+ty},4 {84+ty},-4 {70+ty} Z", fill="#6FA3C7", w=3))
        out.append(path("M-60 92 L-20 80 L10 92", w=5))
    else:
        brows = {"neutral": "M-40 -28 L10 -40 L30 -24", "smile": "M-40 -34 L10 -44 L30 -30",
                 "angry": "M-40 -40 L10 -24 L30 -30", "shock": "M-40 -46 L10 -58 L30 -46",
                 "sly": "M-40 -26 L10 -34 L30 -36", "sad": "M-36 -40 L0 -28 L28 -34",
                 "closed": "M-40 -28 L10 -40 L30 -24", "worry": "M-36 -42 L0 -30 L28 -38"}[expr]
        out.append(path(brows, w=6))
        if expr == "closed":
            out.append(path("M-42 -6 Q-8 8 26 -6", w=5))
        else:
            ry = {"shock": 24, "sly": 10, "sad": 16, "worry": 18}.get(expr, 20)
            out.append(ell(-8, -6, 34, ry, "#F4EAD6"))
            pr = {"shock": 9, "sly": 8}.get(expr, 12)
            px = 4 if expr == "sly" else -6
            out.append(circ(px, -6, pr, INK, 0))
        if c.get("ugly"):
            out.append(ell(-24, 90, 34, 14, "#8C4A3A", 4))
        mouth = {"neutral": "M-60 80 L-20 92 L10 80", "smile": "M-60 78 Q-24 104 12 76",
                 "angry": "M-60 90 L-20 80 L10 90", "shock": "M-48 78 L-20 100 L4 78 Z",
                 "sly": "M-62 84 L-20 92 L16 70", "sad": "M-60 92 L-20 82 L10 92",
                 "closed": "M-60 84 L-20 88 L10 84", "worry": "M-58 88 L-30 84 L-10 90 L10 84"}[expr]
        out.append(path(mouth, fill="#5E2A22" if expr == "shock" else "none", w=5))
        if c.get("lipstick"):
            out.append(path(mouth, fill="none", w=9, col="#C0392B"))
    if c.get("darkglasses"):
        out.append(circ(-8, -6, 36, "#14141C", 4)); out.append(circ(70, -10, 22, "#14141C", 4))
        out.append(line(28, -8, 50, -10, 4)); out.append(line(92, -12, 112, -16, 4))
    if c.get("glasses"):
        out.append(circ(-8, -6, 40, "none", 4))
        out.append(line(32, -10, 100, -16, 4))
    if c.get("wrinkle"):
        out.append(path("M40 40 L60 70 M30 -70 L60 -60 M20 -86 L56 -80", w=3))
    return g("".join(out), f"translate({x},{y}) scale({sx},{s}) rotate({nod} 0 140)", op)

def arm(x1, y1, x2, y2, col, w=34, hand=True, skin="#D9A877"):
    if FIG == "minhhoa":
        import minhhoa; return minhhoa.arm(x1, y1, x2, y2, col, w, hand, skin)
    a = math.atan2(y2 - y1, x2 - x1); nx, ny = -math.sin(a) * w / 2, math.cos(a) * w / 2
    out = poly([(x1 + nx, y1 + ny), (x2 + nx * 0.8, y2 + ny * 0.8), (x2 - nx * 0.8, y2 - ny * 0.8), (x1 - nx, y1 - ny)], col)
    if hand:
        hx, hy = x2 + math.cos(a) * 22, y2 + math.sin(a) * 22
        out += poly([(x2 + nx * 0.8, y2 + ny * 0.8), (hx + nx * 0.5, hy + ny * 0.5), (hx + math.cos(a) * 14, hy + math.sin(a) * 14), (hx - nx * 0.6, hy - ny * 0.6), (x2 - nx * 0.8, y2 - ny * 0.8)], skin)
    return out

def figure(x, y, s=1, who="lao", expr="neutral", pose="stand", flip=False, arms=None, op=1, nod=0):
    if FIG == "minhhoa":
        import minhhoa; return minhhoa.figure(x, y, s, who, expr, pose, flip, arms, op, nod)
    """(x,y) = feet center for stand/sit/lie; arms: list of (dx1,dy1,dx2,dy2) in local units relative to neck."""
    c = WHO[who]; sh, sh2, sk = c["shirt"], c["shirt2"], c["skin"]
    f = -1 if flip else 1
    out = []
    if pose == "stand":
        neck = (0, -330)
        out.append(poly([(-55, -330), (55, -330), (80, -150), (60, -140), (-60, -140), (-80, -150)], sh))
        out.append(poly([(0, -330), (55, -330), (80, -150), (20, -150)], sh2))
        if who in ("bagiao", "cogai", "bahac", "dan2", "thino", "baco", "baba", "phodoan", "bavanminh", "tuyet", "dam", "chidau", "caity", "banghi", "balao") or c.get("female"):
            out.append(poly([(-62, -140), (62, -140), (85, 0), (-85, 0)], c.get("skirt", "#2E2722")))
        else:
            out.append(poly([(-60, -140), (60, -140), (56, 0), (14, 0), (0, -90), (-14, 0), (-56, 0)], "#3A302A"))
    elif pose == "sit":
        neck = (0, -260)
        out.append(poly([(-55, -260), (55, -260), (75, -90), (-75, -90)], sh))
        out.append(poly([(0, -260), (55, -260), (75, -90), (20, -90)], sh2))
        out.append(poly([(-75, -90), (110, -90), (120, -40), (-70, -40)], "#3A302A"))
        out.append(poly([(80, -40), (120, -40), (115, 0), (85, 0)], "#3A302A"))
    elif pose == "squat":
        neck = (0, -210)
        out.append(poly([(-55, -210), (55, -210), (80, -60), (-70, -60)], sh))
        out.append(poly([(0, -210), (55, -210), (80, -60), (20, -60)], sh2))
        out.append(poly([(-70, -60), (100, -80), (110, 0), (-60, 0)], "#3A302A"))
    elif pose == "bust":
        neck = (0, -230)
        out.append(poly([(-130, 0), (-100, -200), (0, -230), (100, -200), (140, 0)], sh))
        out.append(poly([(0, -230), (100, -200), (140, 0), (40, 0)], sh2))
    if c.get("tattoo") and pose in ("stand", "sit", "bust", "squat"):
        cy = neck[1]; w = 110 if pose == "bust" else 40; h = 200 if pose == "bust" else 140
        out.append(poly([(-w * 0.6, cy + 6), (w * 0.6, cy + 6), (0, cy + h)], c["skin"]))
        out.append(path(f"M{-w*0.4} {cy+30} q{w*0.3} {h*0.15} 0 {h*0.3} q{-w*0.25} {h*0.15} {w*0.2} {h*0.3}", col="#2E4A7A", w=4))
        out.append(path(f"M{w*0.35} {cy+26} q{-w*0.3} {h*0.2} {-w*0.05} {h*0.35}", col="#A33A2A", w=4))
    if c.get("tie") and pose in ("stand", "sit", "bust", "squat"):
        cy = neck[1]; k = 2.2 if pose == "bust" else 1.0
        out.append(poly([(-28 * k, cy + 4), (28 * k, cy + 4), (0, cy + 50 * k)], "#F0F0EC"))
        out.append(poly([(-8 * k, cy + 10), (8 * k, cy + 10), (12 * k, cy + 100 * k), (0, cy + 115 * k), (-12 * k, cy + 100 * k)], "#A33A2A", 3))
    for a in (arms or []):
        out.append(arm(neck[0] + a[0], neck[1] + a[1], neck[0] + a[2], neck[1] + a[3], sh, skin=sk))
    hs = 0.62 if pose != "bust" else 0.9
    out.append(face(neck[0] - 20 * hs, neck[1] - 140 * hs, hs, who, expr, nod=nod))
    if c.get("collar"):  # cổ áo bẻ đứng che nửa mặt
        cy = neck[1]; k = hs / 0.62
        out.append(poly([(-62 * k, cy + 10), (66 * k, cy + 10), (74 * k, cy - 70 * k), (20 * k, cy - 40 * k), (-50 * k, cy - 62 * k)], c.get("cc", sh)))
        out.append(line(-50 * k, cy - 62 * k, 20 * k, cy - 40 * k, 4))
    br = 1 + 0.012 * math.sin(T * 2.0 + _ph(x, y))
    return g("".join(out), f"translate({x},{y}) scale({f*s},{s*br})", op)

def dog(x, y, s=1, flip=False, tail=0, down=0, op=1, sad=False, col="#E0A93A"):
    sx = -s if flip else s
    dk = "#B97F22"; lt = "#EDBE55"
    ph = _ph(x, y); tail = tail + (8 if sad else 28) * math.sin(T * (3 if sad else 13) + ph); down = down + 4 * math.sin(T * 1.1 + ph)
    ear = 25 if sad else 0
    return g(f'''<g transform="rotate({tail} 215 45)">{poly([(210,40),(270,-10),(260,30),(230,70)], col)}</g>
    {poly([(0,0),(160,-20),(220,40),(200,120),(40,130),(-20,80)], col)}
    {poly([(160,-20),(220,40),(200,120),(150,60)], dk)}
    {poly([(40,130),(60,200),(80,200),(90,128)], "#C99030")}{poly([(170,110),(180,200),(200,200),(205,100)], "#C99030")}
    <g transform="rotate({down} 30 30)">
    <g transform="rotate({ear} 0 -60)">{poly([(-10,-60),(0,-130),(40,-80)], dk)}</g>
    <g transform="rotate({-ear} 60 -80)">{poly([(50,-86),(90,-140),(90,-50)], dk)}</g>
    {poly([(-10,-60),(60,-90),(90,-30),(60,30),(0,40),(-50,10)], lt)}
    {poly([(-50,10),(-90,20),(-80,50),(-20,36)], col)}{circ(-86,30,8,INK,0)}
    {ell(22,-30,18,10 if sad else 13,"#F4EAD6")}{circ(24,-28 if sad else -30,7,INK,0)}
    {line(-40,40,-10,50,4)}</g>''', f"translate({x},{y}) scale({sx},{s})", op)

# ---------------- props ----------------
def bowl(x, y, s=1, food=None):
    out = poly([(-60, 0), (60, 0), (40, 50), (-40, 50)], "#3E6A6B") + ell(0, 0, 60, 14, "#F4EAD6")
    if food == "rau":
        out += poly([(-30, -6), (0, -30), (20, -4)], "#6F8F3E") + poly([(0, -6), (25, -24), (45, -2)], "#87A84B")
    elif food == "oc":
        out += "".join(circ(-25 + i * 18, -8, 9, "#6B5E4A", 3) for i in range(4))
    elif food == "com":
        out += ell(0, -6, 45, 12, "#FBF6EA", 3)
    return g(out, f"translate({x},{y}) scale({s})")

def coins(x, y, n=3, r=12):
    return "".join(circ(x + i * r * 1.6, y + (i % 2) * 6, r, "#EBC45A", 3) for i in range(n))

def money_bundle(x, y, s=1):
    return g(poly([(-70, 20), (60, -20), (90, 60), (-40, 100)], "#8C3B2E") + poly([(60, -20), (90, 60), (40, 50)], "#6B2B22")
             + path("M-30 0 L0 -50 L40 -20", w=5) + coins(-20, 50, 3), f"translate({x},{y}) scale({s})")

def packet(x, y, s=1):
    return g(poly([(-40, -20), (40, -30), (50, 20), (-30, 30)], "#E8DDBF") + path("M-40 -20 L5 5 L40 -30", w=3) + path("M-30 30 L5 5 L50 20", w=3),
             f"translate({x},{y}) scale({s})")

def lamp(x, y, s=1, glow=True):
    fl = 0.14 + 0.06 * abs(math.sin(T * 7 + x)) 
    out = (circ(0, -60, 110 + 6 * math.sin(T * 5), "#EBC45A", 0, fl) if glow else "") + poly([(-20, 0), (20, 0), (30, 60), (-30, 60)], "#8C8270") \
        + poly([(-12, -60), (12, -60), (20, 0), (-20, 0)], "#EBC45A", op=0.95) + poly([(0, -100), (12, -60), (-12, -60)], "#F4D27A")
    return g(out, f"translate({x},{y}) scale({s})")

def book(x, y, s=1, open_=True, col="#F4EAD6"):
    if open_:
        out = poly([(-100, 10), (0, -10), (0, 110), (-100, 130)], col) + poly([(0, -10), (100, 10), (100, 130), (0, 110)], "#E3D5B8")
        out += "".join(line(-85, 25 + i * 22, -15, 10 + i * 22, 3) for i in range(4)) + "".join(line(15, 10 + i * 22, 85, 25 + i * 22, 3) for i in range(4))
    else:
        out = poly([(-50, -70), (50, -70), (50, 70), (-50, 70)], col) + poly([(-50, -70), (-36, -70), (-36, 70), (-50, 70)], "#8C3B2E")
    return g(out, f"translate({x},{y}) scale({s})")

def suitcase(x, y, s=1, open_=False):
    out = poly([(-110, -60), (110, -60), (110, 70), (-110, 70)], "#7A4E2E") + poly([(-30, -60), (-30, -85), (30, -85), (30, -60)], "none")
    if open_:
        out = poly([(-120, 0), (120, 0), (110, 80), (-110, 80)], "#7A4E2E") + poly([(-120, 0), (120, 0), (140, -110), (-100, -110)], "#5E3A22")
        out += "".join(book(-70 + i * 50, 10, 0.32, False, ["#F4EAD6", "#C9B98F", "#E3D5B8", "#B5823F"][i]) for i in range(4))
    return g(out, f"translate({x},{y}) scale({s})")

def bamboo(x, y, h, c="#4E7A3E", sw=0):
    sw = sw + 1.8 * math.sin(T * 1.3 + x * 0.01)
    return f'<g stroke="{INK}" stroke-width="4" fill="{c}" transform="rotate({sw} {x+18} {y})"><polygon points="{x},{y} {x+18},{y-h} {x+36},{y}"/><path d="M{x+14} {y-h*0.6} L{x-40} {y-h*0.5} L{x+12} {y-h*0.52} Z"/><path d="M{x+22} {y-h*0.8} L{x+80} {y-h*0.72} L{x+24} {y-h*0.7} Z"/></g>'

def hut(x, y, s=1, door="#2B2118", lit=False):
    d = "#EBC45A" if lit else door
    return g(poly([(-160, 0), (0, -130), (170, 0)], "#C8A04A") + poly([(0, -130), (170, 0), (60, 0)], "#A27E2E")
             + poly([(-130, 0), (140, 0), (140, 140), (-130, 140)], "#8A5A34") + poly([(-40, 40), (30, 40), (30, 140), (-40, 140)], d)
             + hatch(-140, -10, -20, -110, 8, 18, 0, 0.35, 3), f"translate({x},{y}) scale({s})")

def table(x, y, w=500, col="#8A5A34"):
    return poly([(x, y), (x + w, y - 20), (x + w + 20, y + 20), (x - 20, y + 40)], col) + poly([(x + 20, y + 40), (x + 40, 720), (x + 80, 720), (x + 60, y + 40)], "#6B4428") \
        + poly([(x + w - 60, y + 20), (x + w - 40, 720), (x + w, 720), (x + w - 20, y + 20)], "#6B4428")

def chong(x, y, w=520):
    return poly([(x, y), (x + w, y - 10), (x + w + 30, y + 40), (x - 20, y + 50)], "#A88458") + hatch(x + 10, y + 5, x - 5, y + 45, int(w / 26), 26, -0.5, 0.4, 3) \
        + poly([(x, y + 50), (x + 10, y + 130), (x + 35, y + 130), (x + 30, y + 48)], "#6B4428") + poly([(x + w, y + 40), (x + w + 5, y + 120), (x + w + 30, y + 120), (x + w + 28, y + 40)], "#6B4428")

def moon(x, y, r=60, col="#EBC45A"):
    return circ(x, y, r, col, 6) + poly([(x - r * 0.5, y - r * 0.6), (x + r * 0.6, y - r * 0.2), (x + r * 0.1, y + r * 0.8)], col, 0, 0.6)

def fence(x1, x2, y, h=80, col="#A27E2E"):
    out = line(x1, y - h * 0.7, x2, y - h * 0.8, 6)
    out += "".join(poly([(x, y), (x + 10, y - h), (x + 20, y)], col, 3) for x in range(int(x1), int(x2), 46))
    return out

def red_thread(d):
    return path(d, w=6, col="#C0392B")

def scales(x, y, s=1, tilt=0, left="", right=""):
    return g(poly([(-10, 0), (10, 0), (30, 200), (-30, 200)], "#8A6A44") + poly([(-80, 200), (80, 200), (60, 230), (-60, 230)], "#6B4428")
             + g(line(-220, 0, 220, 0, 8) + line(-200, 0, -240, 120, 3) + line(-200, 0, -160, 120, 3) + line(200, 0, 160, 120, 3) + line(200, 0, 240, 120, 3)
                 + poly([(-270, 120), (-130, 120), (-150, 150), (-250, 150)], "#B5823F") + poly([(130, 120), (270, 120), (250, 150), (150, 150)], "#B5823F")
                 + g(left, "translate(-200,110)") + g(right, "translate(200,110)"), f"rotate({tilt})"), f"translate({x},{y}) scale({s})")

def heart(x, y, s=1, col="#B4513A"):
    return g(poly([(0, 30), (-50, -10), (-40, -45), (-10, -45), (0, -25), (10, -45), (40, -45), (50, -10)], col), f"translate({x},{y}) scale({s})")

def garden_patch(x, y, s=1):
    return g(poly([(-90, 0), (90, -10), (100, 40), (-80, 50)], "#6F8F3E") + hatch(-70, 5, -60, 45, 7, 24, -1, 0.4, 3), f"translate({x},{y}) scale({s})")

def door(x, y, w=150, h=260, open_=1.0, col="#8A5A34"):
    dx = w * open_
    return poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], "#1B1712") + poly([(x, y), (x + dx, y + 20 * (1 - open_)), (x + dx, y + h - 20 * (1 - open_)), (x, y + h)], col)

# ---------------- backgrounds ----------------
def bg_village(day=True):
    sky = "#3E6A6B" if day else "#17202B"
    ground = "#B5823F" if day else "#3A3326"
    return poly([(0, 0), (1280, 0), (1280, 380), (0, 450)], sky, 0) + poly([(0, 450), (1280, 380), (1280, 720), (0, 720)], ground, 0) \
        + hatch(0, 560, 1280, 500, 5, 0, 40, 0.22, 3)

def bg_interior(warm=True):
    a, b = ("#9C6B3C", "#B98552") if warm else ("#3A2E28", "#2B211C")
    return rect(0, 0, 1280, 720, a) + poly([(0, 0), (520, 0), (440, 520), (0, 520)], b, 0) + hatch(560, 40, 560, 440, 18, 36, 0, 0.22, 3) \
        + poly([(0, 520), (1280, 470), (1280, 720), (0, 720)], "#7A5230") + hatch(0, 560, 1280, 520, 4, 0, 40, 0.22, 3)

def bg_split(c1, c2, c3=None, angle=0.55):
    out = rect(0, 0, 1280, 720, c1) + poly([(1280 * angle, 0), (1280, 0), (1280, 720), (1280 * angle - 160, 720)], c2, 0)
    if c3:
        out += poly([(1280 * angle - 160, 720), (1280 * angle, 0), (1280 * angle + 100, 0), (1280 * angle - 60, 720)], c3, 0)
    return out

def bg_rays(cols, cx=640, cy=360):
    pts = [(0, 0), (420, 0), (900, 0), (1280, 0), (1280, 360), (1280, 720), (900, 720), (420, 720), (0, 720), (0, 360)]
    return "".join(poly([(cx, cy), pts[i], pts[(i + 1) % len(pts)]], cols[i % len(cols)], 3) for i in range(len(pts)))

def caption_card(lines, y=330, size=58, sub=None):
    out = ""
    for i, l in enumerate(lines):
        out += text(640, y + i * (size + 18), l, size, bold=True)
    if sub:
        out += text(640, y + len(lines) * (size + 18) + 20, sub, 34, "#EBC45A")
    return out


def palette_prop(x, y, s=1):
    return g(path("M-70 0 C-80 -60,40 -80,80 -30 C110 10,60 50,10 40 C-10 36,-5 10,-25 18 C-45 26,-65 30,-70 0 Z", fill="#C9A06A", w=4)
             + "".join(circ(cx, cy, 11, c, 3) for cx, cy, c in [(-40, -25, "#E8C45A"), (-5, -42, "#C0392B"), (35, -38, "#3C5AA8"), (60, -10, "#4E8A3E"), (30, 18, "#F4EAD6")]),
             f"translate({x},{y}) scale({s})")

def brush_prop(x, y, s=1, r=0):
    return g(rect(-5, -120, 10, 120, "#8A5A34", 3) + poly([(-7, -120), (7, -120), (4, -150), (-4, -150)], "#C9C3B0") + poly([(-5, -150), (5, -150), (0, -175)], "#C0392B", 3),
             f"translate({x},{y}) rotate({r}) scale({s})")

def book_prop(x, y, s=1, open_=True):
    if open_:
        out = (poly([(-110, 0), (0, 14), (0, -70), (-110, -84)], "#F4EADC") + poly([(110, 0), (0, 14), (0, -70), (110, -84)], "#EDE2CC")
               + "".join(line(-94, -66 + k * 14, -16, -56 + k * 14, 3, "#8A7A66") for k in range(4)) + "".join(line(16, -56 + k * 14, 94, -66 + k * 14, 3, "#8A7A66") for k in range(4))
               + poly([(-118, 4), (0, 20), (118, 4), (118, 12), (0, 28), (-118, 12)], "#8C3B2E"))
    else:
        out = rect(-70, -100, 140, 200, "#8C3B2E", 5) + rect(-56, -80, 112, 40, "#E9DCC0", 3)
    return g(out, f"translate({x},{y}) scale({s})")

def pen_prop(x, y, s=1, r=0):
    return g(rect(-7, -130, 14, 110, "#1E1E26", 3) + rect(-8, -140, 16, 16, "#C9962E", 3) + poly([(-7, -20), (7, -20), (0, 10)], "#C9962E", 3),
             f"translate({x},{y}) rotate({r}) scale({s})")

NARRATOR = "nv2"  # hình ảnh chủ kênh: nam trung niên, tóc hoa râm chải ngược, ria mép, kính tròn, vest nâu
def narrator(t, talking=False, slide=0.0, side="left", who=None):
    """Người dẫn chuyện ở góc dưới: mặc định là ông nhà văn đeo kính, tay cầm sách và bút máy
    (who="hoasi" = ông họa sĩ mũ rơm cũ). slide 0..1 = mức trượt ra ngoài khung."""
    global T
    old = T; T = t
    who = who or NARRATOR
    if FIG == "minhhoa":
        import minhhoa
        body = minhhoa.narrator_front(t, talking, who)
        T = old
        dx = -420 * slide if side == "left" else 420 * slide
        x0 = 210 if side == "left" else 1070
        return g(body, f"translate({x0 + dx},500) scale(0.85)")
        expr = ("talk" if math.sin(t * 13) > 0.0 else "calm") if talking else "calm"
    else:
        expr = ("shock" if math.sin(t * 13) > 0.2 else "smile") if talking else "smile"
    wave = 16 * math.sin(t * 3.2) if talking else 4 * math.sin(t)
    if who == "hoasi":
        props = palette_prop(-120, 210, 0.9) + g(brush_prop(0, 0, 1.0, 20 + wave), "translate(130,240)")
    else:
        props = book_prop(-95, 250, 0.9) + g(pen_prop(0, 0, 1.1, 25 + wave), "translate(135,250)")
    body = (ell(0, 40, 250, 250, "#F4EAD6", 0, 0.92) + ell(0, 40, 250, 250, "none", 8, 0.9)
            + '<clipPath id="narclip"><ellipse cx="0" cy="40" rx="246" ry="246"/></clipPath>'
            + '<g clip-path="url(#narclip)">' + figure(0, 290, 0.95, who, expr, "bust", nod=3 * math.sin(t * 1.7)) + '</g>' + props)
    T = old
    dx = -420 * slide if side == "left" else 420 * slide
    x0 = 210 if side == "left" else 1070
    return g(body, f"translate({x0 + dx},500) scale(0.85)")
