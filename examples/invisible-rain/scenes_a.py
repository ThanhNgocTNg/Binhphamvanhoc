# Cơn mưa vô hình — 109 phân cảnh. Khóa = câu đầu của cảnh. Không máu, không thi thể; tay không giơ thẳng chéo lên.
from helpers import *
import math, lib
from sketch import A_hien_truong_mua, B_lenh_cam, C_quan_bar, D_vay_bat, E_mua_tanh
S = {}

# ---------- đạo cụ riêng ----------
def wall_rain(col="#202638"):  # tường trong nhà, mưa ngoài cửa sổ
    return rect(0, 0, 1280, 720, col) + rect(0, 560, 1280, 160, "#1A1E2C")
def window_rain(x, y, w, h):
    st = "".join(line(x + 14 + (i * 47) % (w - 20), y + 10 + ((i * 31 + tt() * 160) % (h - 30)), x + 10 + (i * 47) % (w - 20), y + 40 + ((i * 31 + tt() * 160) % (h - 30)), 3, "#7A90B0") for i in range(int(w / 20)))
    return rect(x, y, w, h, "#141C2E", 6) + st + rect(x, y, w, h, "none", 6) + line(x + w / 2, y, x + w / 2, y + h, 5, "#3A4258")
def ceiling_lamp(x, y=0, h=90, col="#FFE0A0"):
    return line(x, y, x, y + h, 3, "#3A3E58") + glow(x, y + h + 10, 40, col, 0.9) + cone(x, y + h + 10, 40, 520, 600, col, 0.18)
def books_row(x, y, items, s=1.0, lit=None):
    out = rect(x - 30, y + 10, len(items) * 150 * s + 40, 18, "#5A4434", 4)
    for i, (t, c) in enumerate(items):
        bx = x + i * 150 * s; on = lit is None or lit == i
        out += rect(bx, y - 190 * s, 110 * s, 200 * s, c, 5, 1 if on else 0.45) + text(bx + 55 * s, y - 100 * s, t, 15, "#F4EADC", bold=True)
        if lit == i: out += glow(bx + 55 * s, y - 90 * s, 160, "#FFE0A0", 0.35)
    return out
def film_strip(y=360, col="#2A2A30"):
    k = (tt() * 80) % 160
    return rect(0, y - 90, 1280, 180, col, 0) + "".join(rect(x - k, y - 80, 24, 18, "#D8D4CC", 0) + rect(x - k, y + 62, 24, 18, "#D8D4CC", 0) for x in range(0, 1500, 60)) + "".join(rect(x - k, y - 54, 140, 108, "#4A5266", 3) for x in range(40, 1500, 160))
def warning(x, y, s=1):
    return g(poly([(0, -120), (110, 80), (-110, 80)], "#F2C230", 6) + text(0, 50, "!", 120, INK, bold=True), f"translate({x},{y}) scale({s})")
def photo(x, y, who=None, w=120, h=150, tilt=0, sepia=False, label_=None, op=1):
    bg = "#D8C8A8" if sepia else "#E8E2D4"
    inner = rect(-w / 2, -h / 2, w, h, "#F4F0E4", 4) + rect(-w / 2 + 10, -h / 2 + 10, w - 20, h - 40, bg, 0)
    if who: inner += face(0, -8, 0.22 * h / 150, who, "calm")
    if label_: inner += text(0, h / 2 - 10, label_, 14, INK, bold=True)
    return g(inner, f"translate({x},{y}) rotate({tilt})", op)
def node(x, y, t, col="#E8DCC0", tc=INK, size=20):
    w = len(t) * size * 0.62 + 30
    return rect(x - w / 2, y - 22, w, 44, col, 4) + text(x, y + 7, t, size, tc, bold=True)
def thread(x1, y1, x2, y2, k=1.0, col="#C0392B"):
    return line(x1, y1, x1 + (x2 - x1) * k, y1 + (y2 - y1) * k, 5, col)
def ladder_up(x, y, n=5):
    return "".join(rect(x + i * 70, y - i * 60, 90, 18, "#C8B48A", 3) for i in range(n))
def radio_room():
    out = rect(0, 0, 1280, 720, "#141A28") + rect(0, 560, 1280, 160, "#1A1E2C") + rect(560, 380, 560, 30, "#4A3A2E", 4)
    for i in range(5):
        x = 600 + i * 100; out += rect(x, 300, 80, 80, "#2A2E3A", 4) + circ(x + 24, 340, 12, "#8A8A96", 3) + rect(x + 44, 318, 26, 10, "#3AD07A" if (int(tt() * 3) + i) % 2 else "#1E5A3A", 0)
    out += rect(820, 160, 260, 130, "#10182A", 6) + rect(834, 174, 232, 102, "#2A6A9A", 0) + glow(950, 230, 220, "#4AB0E0", 0.3)
    return out
def grave(x, y):
    return rect(x - 40, y - 150, 80, 150, "#6A6A72", 5) + rect(x - 60, y - 10, 120, 16, "#4A4A52", 4) + line(x - 20, y - 110, x + 20, y - 110, 3, "#3A3A42")
def domino(x, y, ang, t):
    return g(rect(-26, -120, 52, 120, "#E8DCC0", 4) + text(0, -50, t, 15, INK, bold=True), f"translate({x},{y}) rotate({ang})")
def car(x, y, col="#14141A"):
    return poly([(x - 160, y), (x - 150, y - 50), (x - 80, y - 90), (x + 90, y - 90), (x + 150, y - 50), (x + 170, y)], col, 4) + circ(x - 100, y, 28, "#0E0E12", 4) + circ(x + 110, y, 28, "#0E0E12", 4) + rect(x - 70, y - 82, 140, 30, "#2A3448", 2)
def umbrella_open(x, y, s=1.0, col="#1E1E24", clear=False):
    import minhhoa as M
    can = M.shape([(-120, -150), (-80, -200), (0, -222), (80, -200), (120, -150), (80, -160), (40, -152), (0, -160), (-40, -152), (-80, -160)], col if not clear else "#C8D8E8", 4)
    return g((f'<g opacity="0.55">{can}</g>' if clear else can) + M.stroke([(0, -220), (0, 0), (10, 14), (20, 6)], 5), f"translate({x},{y}) scale({s})")
def mic(x, y):
    return line(x, y, x, y - 60, 5, "#3A3A42") + ell(x, y - 70, 12, 18, "#2A2A30", 3)


def fig_umb(x, y, s, who, expr="calm", flip=False, col="#1E1E24", nod=0, op=1):
    """Nhân vật tự cầm ô: tay gần nắm cán ở ngang vai, tán ô nằm hẳn trên đầu (không che mặt)."""
    import minhhoa as M
    h = M.MH.get(who, {}).get("h", 1.0); f = -1 if flip else 1
    hx_l, hy_l = 50, -340 * h + 46
    hx, hy = x + f * s * hx_l, y + s * hy_l
    rim = y - s * (340 * h + 170); sc = 1.05 * s
    can = M.shape([(-120, -150), (-80, -200), (0, -222), (80, -200), (120, -150), (80, -160), (40, -152), (0, -160), (-40, -152), (-80, -160)], col, 4)
    um = g(can, f"translate({hx},{rim + 150 * sc}) scale({sc})") + line(hx, rim + 8 * sc, hx, hy + 22 * s, 5 * s + 1, INK) + path(f"M{hx},{hy + 22*s} q0,{14*s} {f*12*s},{10*s}", "none", 4, INK)
    return figure(x, y, s, who, expr, "stand", flip=flip, arms=[(30, 40, hx_l, hy_l + 340 * h, "fist")], nod=nod, op=op) + um

# ---------- 1 Hook ----------
S[1] = lambda: tokyo_night(True) + puddles(640, 6, 2) + glow(640, 640, 500, "#E0306A", 0.12, 60)
S[3] = A_hien_truong_mua
S[5] = lambda: (wall_rain() + window_rain(820, 100, 380, 260) + ceiling_lamp(400, 0, 80, "#E8EEF8") + desk(200, 480, 440)
                + phone(420, 440, 0.6, False, (tt() * 4) % 1 < 0.5) + glow(420, 430, 120 if (tt() * 4) % 1 < 0.5 else 40, "#FF3355", 0.5)
                + text(420, 330, "RENG!", 44, "#FF5A6A", bold=True))
S[7] = B_lenh_cam
S[9] = lambda: (tokyo_night(False) + rain(70) + puddles(620, 6, 5) + fig_umb(260 + tt() * 50, 690, 0.85, "reiko", "stern"))
# ---------- 2 Giới thiệu ----------
S[10] = lambda: tokyo_night(True) + shade(640, 360, 700, 0.4)
S[12] = lambda: (rect(0, 0, 1280, 720, "#262C3C") + glow(860, 300, 360, "#FFD9A0", 0.2)
                 + books_row(520, 520, [("Dâu Đêm", "#8A1E2A"), ("Linh hồn tội lỗi", "#2E4A6A"), ("Cơn mưa vô hình", "#4A5A6A")], 1.0, 2) + label(860, 120, "Honda Tetsuya · 2009", 30))
S[14] = lambda: rect(0, 0, 1280, 720, "#1E2232") + rain(40) + film_strip(360) + label(880, 120, "Phim điện ảnh · 2013", 30)
S[16] = lambda: (sky(True) + rect(560, 40, 520, 600, "#2A3046", 6) + "".join(rect(600 + (i % 6) * 80, 80 + (i // 6) * 70, 40, 40, "#3A4258" if (i * 7) % 5 else "#F2D060", 0) for i in range(48))
                 + rect(0, 620, 1280, 100, "#1E2232") + rain(60) + figure(420, 700, 0.6, "reiko", "stern", "stand"))
# ---------- 3 Cảnh báo ----------
S[18] = lambda: rect(0, 0, 1280, 720, "#1A1E2C") + rain(50) + warning(880, 330, 1.4) + label(880, 520, "SPOILER · toàn bộ cốt truyện", 34, "#F2C230")
S[20] = lambda: rect(0, 0, 1280, 720, "#222838") + rain(30) + label(860, 300, "Án mạng · tự sát · bí mật gia đình", 30) + label(860, 380, "Kể ở mức vừa đủ, không tàn bạo", 26, "#C8D0DC")
S[22] = lambda: rect(0, 0, 1280, 720, "#222838") + rect(620, 220, 520, 240, "#E8DCC0", 8) + poly([(700, 460), (680, 520), (760, 460)], "#E8DCC0", 4) + text(880, 320, "Bạn nghĩ sao?", 40, INK, bold=True) + text(880, 390, "Bình luận bên dưới", 26, "#5A4434")
# ---------- 4 Người chết là ai ----------
S[24] = lambda: (rect(0, 0, 1280, 720, "#222838") + line(500, 360, 1220, 360, 6, "#C8B48A")
                 + "".join(circ(540 + i * 170, 360, 16, "#C0392B" if i == 0 else "#C8B48A", 4) + text(540 + i * 170, 410, t, 20, "#F4EAD6", bold=True) for i, t in enumerate(["án mạng", "lệnh cấm", "9 năm trước", "Makita", "sự thật"]))
                 + rain(20))
S[26] = lambda: (rect(0, 0, 1280, 720, "#262C3C") + node(640, 90, "Tập đoàn ISHIDO", "#8A1E2A", "#F4EADC", 26)
                 + "".join(thread(640, 112, x, 200, min(1, tt() * 0.6)) + node(x, 220, t) for x, t in [(300, "hội A"), (640, "hội B"), (980, "hội C")])
                 + thread(640, 242, 640, 330, min(1, max(0, tt() * 0.6 - 0.6))) + node(640, 350, "Hội Lục Long")
                 + thread(640, 372, 640, 470, min(1, max(0, tt() * 0.6 - 1.2))) + node(640, 490, "Kobayashi Mitsuru", "#B8862A")
                 + figure(1000, 700, 0.55, "kobayashi", "sly", "stand"))
S[28] = lambda: (rect(0, 0, 1280, 720, "#1E2236") + ceiling_lamp(640, 0, 80) + rect(0, 560, 1280, 160, "#2A2E44") + tape(470)
                 + bundle(560, 610, 1.1) + marker(400, 650, 1) + marker(760, 680, 2) + camera_flash(560, 560)
                 + figure(800, 690, 0.72, "kokuoku", "think", "kneel", flip=True, arms=[(40, 40, 130, 120, "glove"), (40, 40, 110, 140, "glove")])
                 + figure(1080, 700, 0.78, "reiko", "focus", "stand", flip=True, arms=[(30, 40, 46, 104, "pen"), (40, 40, 66, 132, "notebook")]))
S[30] = lambda: (rect(0, 0, 1280, 720, "#1E2236") + rect(160, 120, 960, 400, "#3A3E52", 6)
                 + "".join(line(300 + (i * 97) % 700, 180 + (i * 53) % 260, 340 + (i * 61) % 700, 230 + (i * 37) % 260, 4, "#E8E4D8", 0.7) for i in range(12))
                 + marker(400, 600, 3) + marker(860, 610, 4) + flashlight(1100, 160, 160, 700))
# ---------- 5 Ban chuyên án ----------
S[31] = lambda: (office() + rect(180, 470, 920, 30, "#6A5A46", 4) + label(380, 60, "Tổ trọng án", 24) + label(900, 60, "Chống tội phạm có tổ chức", 24)
                 + figure(300, 560, 0.7, "kikuta", "focus", "sit") + figure(460, 560, 0.7, "yuda", "think", "sit")
                 + figure(820, 560, 0.7, "fujimoto" if False else "ishikura", "stern", "sit", flip=True) + figure(980, 560, 0.7, "imaizumi", "focus", "sit", flip=True))
S[33] = lambda: (rect(0, 0, 640, 720, "#2A2230") + rect(640, 0, 640, 720, "#222A3C") + line(640, 0, 640, 720, 6)
                 + "".join(rect(120 + (i % 4) * 100, 300 + (i // 4) * 100, 100, 100, "#4A3A3A" if (i + i // 4) % 2 else "#2A2026", 0) for i in range(12))
                 + circ(220 + 20 * math.sin(tt()), 340, 26, "#C9962E", 4) + circ(420, 440, 26, "#E8E4D8", 4) + label(320, 160, "Cuộc chơi quyền lực", 24)
                 + figure(960, 700, 0.85, "reiko", "focus", "stand", arms=[(40, 40, 100, 40, "paper")]) + label(960, 160, "Nhìn vào nạn nhân", 24))
S[35] = lambda: (tokyo_night(True) + puddles(630, 5, 8) + figure(320, 700, 0.75, "kikuta", "focus", "stand", arms=[(30, 40, 46, 104, "pen"), (40, 40, 66, 132, "notebook")])
                 + figure(520, 700, 0.75, "kobayashi", "worry", "stand", flip=True) + figure(860, 700, 0.75, "yuda", "think", "stand")
                 + figure(1060, 700, 0.75, "ishikura", "calm", "stand", flip=True, arms=[(40, 40, 110, 60, "badge")]))
# ---------- 6 Cú điện thoại ----------
S[37] = lambda: (wall_rain() + window_rain(860, 100, 340, 240) + desk(160, 520, 520) + rect(460, 480, 140, 40, "#F2EEE4", 3) + text(530, 508, "YANAI KENTO", 16, "#C0392B", bold=True)
                 + figure(330, 600, 0.85, "yuda", "shock", "sit", arms=[(40, 40, 70, 60, "phone"), (40, 40, 160, 120, "pen")]))
S[39] = lambda: (rect(0, 0, 1280, 720, "#262C3C") + rect(0, 0, 1280, 60, "#1A1E2C") + "".join(rect(x, 60, 70, 380, "#3A2E2E", 0) for x in range(820, 1240, 90))
                 + figure(420, 700, 0.95, "imaizumi", "stern", "stand", arms=[(40, 40, 120, 40, "open")]) + figure(820, 700, 0.95, "reiko", "suspect", "stand", flip=True)
                 + circ(640, 120, 40, "#E8E4D8", 4) + line(640, 120, 640 + 28 * math.sin(tt()), 92, 4))
S[41] = lambda: (rect(0, 0, 1280, 720, "#222838") + rect(380, 160, 520, 380, "#F2EEE4", 6) + text(640, 260, "HỒ SƠ: YANAI", 40, INK, bold=True)
                 + "".join(line(440, 320 + i * 40, 840, 320 + i * 40, 3, "#9A9A9A") for i in range(4))
                 + (g(circ(0, 0, 80, "none", 0) + rect(-110, -40, 220, 80, "none", 0) + text(0, 16, "CẤM", 56, "#C0392B", bold=True), f"translate(760,440) rotate(-14) scale({min(1, tt()*0.8)})") if tt() > 0.6 else "")
                 + hands(640, 640, 0.8, 0.3))
S[43] = lambda: (sky(True) + rect(400, 0, 480, 720, "#2A3046", 6) + "".join(rect(440 + (i % 5) * 84, 40 + (i // 5) * 90, 50, 50, "#1A1E2C" if i < 20 else "#F2D060", 0) for i in range(35))
                 + rain(60) + figure(640, 760, 0.6, "reiko", "suspect", "stand", nod=-14) + label(640, 680, "Ai ở trên cao không muốn lật lại?", 26))
# ---------- 7 Bình phẩm 1 ----------
S[45] = lambda: (rect(0, 0, 1280, 720, "#1E2236") + rain(25) + figure(820, 700, 0.75, "kawakami", "sly", "stand") + rect(940, 560, 160, 30, "#8A8A96", 3)
                 + line(940, 590, 1100, 590, 6, "#E8E4D8") + text(1020, 520, "xóa dấu vết", 22, "#F4EAD6"))
S[48] = lambda: (rect(0, 0, 1280, 720, "#262C3C") + ladder_up(560, 640, 6) + label(760, 180, "Thăng tiến", 24) + poly([(900, 720), (1280, 720), (1280, 420), (1100, 420)], "#141A28") + rain(30) + label(1120, 380, "Sự thật", 24))
S[50] = lambda: (rect(0, 0, 1280, 720, "#262C3C") + ladder_up(160, 640, 6) + poly([(760, 720), (1280, 720), (1280, 380), (1040, 380)], "#141A28") + rain(40)
                 + figure(700 + min(160, tt() * 30), 700, 0.85, "reiko", "stern", "stand"))
# ---------- 8 Vụ án chín năm trước ----------
S[52] = lambda: (rect(0, 0, 1280, 720, "#2A2A30") + "".join(rect(60 + i * 120, 80, 100, 440, "#4A4034", 4) + "".join(rect(70 + i * 120, 100 + j * 70, 80, 50, "#8A7A5A", 2) for j in range(6)) for i in range(5))
                 + desk(700, 520, 460) + glow(900, 470, 200, "#FFD9A0", 0.4) + lamp(840, 520, 0.7)
                 + figure(1000, 600, 0.85, "reiko", "focus", "sit", flip=True, arms=[(30, 40, 46, 104, "pen"), (40, 40, 66, 132, "notebook")]))
S[54] = lambda: rect(0, 0, 1280, 720, "#222838") + rain(20) + photo(640, 340, "chie", 260, 320) + label(640, 620, "Yanai Chie · chín năm trước", 30)
S[56] = lambda: (rect(0, 0, 1280, 720, "#5A4A3A") + rect(0, 520, 1280, 200, "#4A3A2E") + window_rain(860, 120, 300, 240)
                 + figure(420, 690, 0.85, "chie", "smile", "stand", arms=[(30, 40, 60, 140, "fist")]) + suitcase(520, 640, 0.7)
                 + figure(660, 690, 0.85, "kobayashi", "smile", "stand", flip=True) + label(640, 60, "Hồi tưởng", 24, "#D8C8A8"))
S[58] = lambda: (rect(0, 0, 1280, 720, "#2A2E3A") + ceiling_lamp(640, 0, 70, "#E8EEF8") + rect(380, 470, 520, 30, "#5A5A62", 4)
                 + figure(460, 600, 0.85, "atsushi", "tired", "sit", nod=12) + figure(840, 600, 0.85, "imaizumi" if False else "ishikura", "angry", "sit", flip=True, arms=[(40, 40, 140, 60, "point")])
                 + circ(1120, 120, 40, "#E8E4D8", 4) + line(1120, 120, 1120 + 28 * math.cos(tt() * 3), 120 + 28 * math.sin(tt() * 3), 4) + label(640, 60, "Hồi tưởng · thẩm vấn nhiều ngày", 22, "#D8C8A8"))
S[60] = lambda: (rect(0, 0, 1280, 720, "#1A1E2A") + line(0, 560, 1280, 560, 6, "#2A2E3C") + ceiling_lamp(380, 0, 60, "#E8EEF8")
                 + poly([(560, 560), (700, 560), (980, 720), (720, 720)], "#0E1018", 0, 0.7) + figure(620, 560, 0.85, "atsushi", "fear", "stand", op=0.35)
                 + rect(1000, 400, 140, 180, "#8A7A5A", 5) + text(1070, 500, "ĐÓNG", 26, "#C0392B", bold=True) + shade(640, 400, 500, 0.35))
# ---------- 9 Vì sao cấp trên sợ ----------
S[62] = lambda: (rect(0, 0, 1280, 720, "#262C3C") + rect(240, 420, 800, 30, "#6A5A46", 4)
                 + "".join(photo(380 + i * 170, 330 - 20 * (i % 2), w, 110, 140, (i * 7) % 11 - 5) for i, w in enumerate(["chie", "kobayashi", "atsushi", "kento"]))
                 + hands(640, 600, 0.7, 0.6))
S[64] = lambda: (rect(0, 0, 1280, 720, "#262C3C") + board(240, 100, 800, 460)
                 + thread(440, 260, 840, 260, min(1, tt() * 0.6)) + thread(440, 260, 640, 440, min(1, tt() * 0.5)) + thread(840, 260, 640, 440, min(1, tt() * 0.4))
                 + photo(440, 260, "chie", 120, 150) + photo(840, 260, "kobayashi", 120, 150) + photo(640, 440, "atsushi", 120, 150) + node(1060, 520, "Kento?", "#C0392B", "#F4EADC"))
S[66] = lambda: (sky(True) + rect(380, 200, 520, 360, "#4A4A56", 6) + rect(520, 380, 240, 180, "#2A2A30", 0) + text(640, 260, "TÒA ÁN", 32, "#E8E4D8", bold=True)
                 + "".join(figure(x, 700, 0.6, w, "focus", "stand", arms=[(40, 40, 60, -10, "phone")]) for x, w in [(240, "bannu"), (1040, "yukari")])
                 + camera_flash(300, 420) + camera_flash(1000, 400) + label(640, 640, "nếu sự thật bị phơi ra…", 26))
S[68] = lambda: (rect(0, 0, 1280, 720, "#2A2E3A") + rect(300, 460, 680, 30, "#5A4A3A", 4) + shade(640, 360, 600, 0.3)
                 + "".join(figure(x, 560, 0.7, w, "stern", "sit", flip=(x > 640)) for x, w in [(380, "imaizumi"), (540, "fujimoto" if False else "kitami"), (740, "kitami" if False else "otsuka"), (900, "imaizumi" if False else "ishikura")]))
# ---------- 10 Đi một mình ----------
S[69] = lambda: (wall_rain() + desk(400, 520, 480) + figure(640, 700, 0.95, "reiko", "stern", "stand", arms=[(40, 40, 70, 120, "notebook")]) + window_rain(900, 100, 300, 240))
S[71] = lambda: (office() + rect(240, 470, 800, 30, "#6A5A46", 4) + figure(360, 560, 0.7, "kikuta", "focus", "sit") + figure(520, 560, 0.7, "yuda", "calm", "sit")
                 + figure(900, 560, 0.7, "reiko", "focus", "sit", flip=True, arms=[(30, 40, 46, 104, "pen"), (40, 40, 66, 132, "notebook")]))
S[73] = lambda: (tokyo_night(False) + rain(60) + rect(820, 380, 300, 240, "#3A2A22", 5) + rect(820, 360, 300, 30, "#B84A3A", 4) + glow(970, 480, 200, "#FFC890", 0.35)
                 + figure(980, 700, 0.78, "atsushi" if False else "dan1", "worry", "stand", flip=True)
                 + fig_umb(620, 700, 0.85, "reiko", "focus"))
S[75] = lambda: (alley() + eaves(160) + figure(300, 700, 0.85, "reiko", "suspect", "stand") + rect(820, 260, 200, 160, "#141626", 5) + glow(920, 340, 80, "#2A2E44", 0.2))
# ---------- 11 Chín năm của Kento ----------
S[76] = lambda: (sky(True) + rect(0, 560, 1280, 160, "#2A3030") + rain(60) + grave(560, 620) + grave(760, 620)
                 + fig_umb(360, 700, 0.85, "kento", "sad", col="#2A2A30", nod=10))
S[78] = lambda: (tokyo_night(True) + figure(560, 700, 0.85, "kobayashi", "sly", "stand") + figure(700, 700, 0.8, "kawakami", "stern", "stand") + figure(420, 700, 0.8, "ito", "sly", "stand")
                 + figure(1120, 700, 0.6, "kento", "angry", "stand", flip=True, op=0.85))
S[80] = lambda: radio_room() + figure(760, 640, 0.85, "kento", "focus", "sit", arms=[(30, 40, 40, -30, "open"), (40, 40, 130, 50, "pen")]) + rect(700, 250, 50, 20, "#2A2A30", 3)
S[82] = lambda: (alley() + figure(500, 700, 0.9, "kento", "stern", "stand", arms=[(40, 40, 150, 50, "envelope")])
                 + figure(800, 700, 0.9, "kawakami" if False else "ito", "sly", "stand", flip=True, arms=[(40, 40, 140, 56, "open")]))
# ---------- 12 Makita ----------
S[84] = lambda: (bar_room() + rect(420, 450, 440, 30, "#6A3A2A", 4) + figure(420, 620, 0.9, "kento", "focus", "sit") + figure(860, 620, 0.95, "makita", "calm", "sit", flip=True, arms=[(40, 40, 160, 30, "money")]))
S[87] = lambda: rect(0, 0, 1280, 720, "#22182A") + glow(640, 300, 300, "#FFC890", 0.25) + figure(640, 860, 1.15, "makita", "calm", "bust")
S[90] = lambda: (bar_room() + rect(420, 450, 440, 30, "#6A3A2A", 4) + figure(420, 620, 0.9, "kento", "sad", "sit", arms=[(40, 40, 170, 40, "open")]) + photo(620 - min(60, tt() * 20), 430, "chie", 70, 90, -8)
                 + figure(860, 620, 0.95, "makita", "stern", "sit", flip=True, nod=6 * math.sin(tt() * 2)))
# ---------- 13 Bình phẩm 2 ----------
S[93] = lambda: rect(0, 0, 1280, 720, "#222838") + rain(50) + umbrella_open(860, 620, 1.6, clear=True)
S[96] = lambda: (rect(0, 0, 1280, 720, "#222838") + rect(560, 160, 520, 400, "#F2EEE4", 6) + "".join(line(610, 220 + i * 40, 1030, 220 + i * 40, 3, "#9A9A9A") for i in range(8))
                 + ell(820, 360, 60 + tt() * 25, 40 + tt() * 18, "#8AA0C0", 0, 0.45) + rain(20))
S[99] = lambda: tokyo_night(True) + rect(0, 0, 1280, 720, "#C8D8E8", 0, 0.12) + "".join(ell(200 + i * 230, 200 + (i % 2) * 120, 60, 40, "#E8EEF6", 0, 0.12) for i in range(6))
# ---------- 14 Người đàn ông dưới mưa ----------
S[102] = lambda: bar_room() + rect(860, 90, 360, 260, "#1A2236", 6) + figure(300 + min(140, tt() * 40), 700, 0.85, "reiko", "calm", "stand", arms=[(30, 40, 50, 140, "fist")]) + rect(60, 200, 160, 400, "#3A2A22", 5)
S[105] = C_quan_bar
S[108] = lambda: (rect(0, 0, 1280, 720, "#22182A") + glow(640, 300, 300, "#FFC890", 0.25) + figure(880, 860, 1.1, "makita", "calm", "bust")
                  + circ(800, 560, 22, "#C9962E", 4) + figure(380, 860, 1.05, "reiko", "shock", "bust"))
# ---------- 15 Phát súng thứ hai ----------
S[110] = lambda: tokyo_night(True) + car(700, 620) + (rect(0, 0, 1280, 720, "#FFFFFF", 0, 0.5) if (tt() % 2.5) < 0.1 else "") + figure(980, 700, 0.7, "fujimoto", "fear", "stand", flip=True)
S[112] = lambda: tokyo_night(True) + car(640, 620) + tape(560) + police_lights(240, 470) + police_lights(1040, 480) + figure(360, 700, 0.75, "kikuta", "stern", "stand", arms=[(40, 40, 100, 100, "flashlight")])
S[114] = lambda: (rect(0, 0, 1280, 720, "#262C3C") + board(240, 140, 800, 380) + photo(420, 330, "kobayashi", 140, 170) + photo(860, 330, "fujimoto", 140, 170)
                  + thread(490, 330, 790, 330, min(1, tt() * 0.4)) + node(640, 600, "Trùng hợp?", "#C0392B", "#F4EADC"))
# ---------- 16 Giữa hai thế giới ----------
S[116] = lambda: (wall_rain() + window_rain(840, 100, 360, 260) + desk(260, 520, 360) + phone(440, 490, 0.5)
                  + figure(640, 700, 0.95, "reiko", "worry", "stand", flip=True, arms=[(40, 40, 120, 70, "open")]))
S[119] = lambda: (tokyo_night(True) + puddles(630, 6, 9) + figure(520 + tt() * 40, 700, 0.85, "reiko", "smile", "stand") + fig_umb(640 + tt() * 40, 700, 0.9, "makita", "calm"))
S[122] = lambda: (sky(True) + rect(0, 200, 200, 520, "#2A3046", 5) + rect(1080, 200, 200, 520, "#2A3046", 5) + line(200, 260, 1080, 260, 4, "#C8C8D0") + rain(60)
                  + figure(400 + tt() * 40, 260, 0.45, "reiko", "fear", "stand", nod=4 * math.sin(tt() * 3)))
# ---------- 17 Bình phẩm 3 ----------
S[125] = lambda: (rect(0, 0, 840, 720, "#1E2A44") + rect(840, 0, 440, 720, "#4A3420") + glow(1060, 300, 300, "#FFC890", 0.35) + rain(30)
                  + figure(700, 760, 1.0, "reiko", "calm", "stand") + figure(1060, 760, 1.0, "makita", "calm", "stand", flip=True))
S[127] = lambda: rect(0, 0, 1280, 720, "#222838") + line(820, 0, 820, 720, 8, "#E8DCC0") + rain(40) + figure(640, 700, 0.85, "reiko", "stern", "stand") + figure(1000, 700, 0.85, "makita", "stern", "stand", flip=True)
S[129] = lambda: buildings(520) + rect(0, 560, 1280, 160, "#2A2A36") + rain(40) + figure(700, 700, 0.8, "reiko", "sad", "stand", flip=True) + figure(860, 700, 0.85, "makita", "sad", "stand", flip=True)
# ---------- 18 Người ở lại phía sau ----------
S[131] = lambda: (rect(0, 0, 1280, 720, "#28304A") + "".join(ceiling_lamp(x, 0, 40, "#E8EEF8") for x in (300, 700, 1100)) + rect(0, 560, 1280, 160, "#20283A")
                  + figure(300, 700, 0.9, "kikuta", "worry", "stand") + figure(900 + tt() * 40, 700, 0.85, "reiko", "stern", "stand"))
S[134] = lambda: (rect(0, 0, 1280, 720, "#28304A") + rect(0, 560, 1280, 160, "#20283A") + rect(1040, 160, 200, 400, "#141626", 5)
                  + figure(560, 700, 0.95, "kikuta", "sad", "stand", arms=[(30, 40, 60, 140, "fist")]) + g(umbrella(0, 0, 0.85, "#2A3A5A", False), "translate(612,456) rotate(180)"))
S[136] = lambda: (rect(0, 0, 1280, 720, "#222838") + rain(30) + figure(560, 700, 0.85, "kikuta", "worry", "stand") + figure(820, 700, 0.85, "reiko", "think", "stand")
                  + g(figure(0, 0, 0.85, "makita", "calm", "stand", flip=True), "translate(1100,700)", 0.45))
# ---------- 19 Cái chết của Kento ----------
S[138] = lambda: rect(0, 0, 1280, 720, "#1E2236") + stairs_pair(260, 640, 6, 140, 80, "#5A5A66") + rain(40) + figure(320 + min(4, int(tt() * 1.2)) * 112, 640 - min(4, int(tt() * 1.2)) * 80, 0.6, "reiko", "fear", "stand")
S[140] = lambda: (rect(0, 0, 1280, 720, "#141A28") + rect(380, 120, 520, 460, "#1A1E2C", 6) + door(640, 120, 180, 460, 0.35, "#3A3430") + glow(560, 400, 160, "#FFD9A0", 0.35)
                  + rect(470, 380, 100, 50, "#2A2E3A", 3) + rect(460, 430, 140, 14, "#4A3A2E", 3) + figure(920, 700, 0.95, "reiko", "shock", "stand", flip=True))
S[142] = lambda: (rect(0, 0, 1280, 720, "#2A2E3A") + rect(300, 460, 680, 30, "#5A4A3A", 4) + figure(640, 560, 0.75, "imaizumi", "calm", "sit")
                  + "".join(rect(x, 400, 140, 60, "#8A7A5A", 4) + text(x + 70, 438, t, 16, INK, bold=True) for x, t in [(380, "Kobayashi"), (760, "Fujimoto")])
                  + (text(640, 150, "ĐÃ KHÉP", 44, "#C0392B", bold=True) if tt() > 2 else ""))
S[144] = lambda: rect(0, 0, 1280, 720, "#1E2236") + rain(30) + figure(640, 860, 1.15, "reiko", "suspect", "bust", nod=8 * math.sin(tt() * 3))
# ---------- 20 Điều không khớp ----------
S[146] = lambda: (rect(0, 0, 1280, 720, "#262C3C") + rect(300, 140, 680, 420, "#F2EEE4", 6) + node(480, 300, "Kobayashi") + node(800, 300, "Fujimoto")
                  + text(640, 300, "?", 70, "#C0392B", bold=True) + node(640, 460, "Kento — lý do?", "#E8DCC0") + hands(640, 640, 0.7))
S[148] = lambda: (rect(0, 0, 1280, 720, "#2A2E36") + "".join(rect(x, 0, 60, 720, "#343842", 0) for x in range(100, 1280, 300)) + "".join(rect(x, 40, 200, 14, "#E8EEF8", 0, 0.8) for x in (200, 800))
                  + car(1080, 660, "#3A3E48") + figure(440, 700, 0.95, "reiko", "suspect", "stand", arms=[(40, 40, 110, 50, "open")]) + figure(820, 700, 1.0, "makita", "calm", "stand", flip=True))
S[150] = lambda: rect(0, 0, 1280, 720, "#2A2E36") + rect(200, 40, 200, 14, "#E8EEF8", 0, 0.8) + figure(640, 860, 1.15, "makita", "shock", "bust")
# ---------- 21 Sự thật ----------
S[152] = lambda: (rect(0, 0, 1280, 720, "#1A1A22") + glow(400, 300, 260, "#FFC890", 0.25) + desk(260, 520, 360) + figure(420, 600, 0.9, "makita", "stern", "sit", arms=[(40, 40, 140, 40, "open")])
                  + figure(860, 700, 0.95, "kawakami", "calm", "stand", flip=True, nod=10))
S[155] = lambda: alley() + figure(460, 700, 0.95, "kawakami", "sly", "stand", arms=[(40, 40, 150, 50, "envelope")]) + figure(780, 700, 0.9, "ito", "stern", "stand", flip=True, arms=[(40, 40, 130, 56, "open")])
S[158] = lambda: rect(0, 0, 1280, 720, "#16161E") + glow(640, 360, 300, "#FFC890", 0.2) + photo(880, 320, "makita", 200, 250) + figure(420, 860, 1.1, "kawakami", "calm", "bust")
S[160] = lambda: (rect(0, 0, 1280, 720, "#262C3C") + board(80, 60, 1120, 580, pins=False)
                  + "".join(thread(x1, y1, x2, y2, min(1, max(0, tt() * 0.5 - i * 0.4))) for i, (x1, y1, x2, y2) in enumerate([(200, 180, 440, 180), (440, 180, 680, 180), (680, 180, 920, 180), (920, 180, 1080, 320), (680, 180, 680, 440), (680, 440, 200, 440)]))
                  + node(200, 180, "Kento") + node(440, 180, "Makita") + node(680, 180, "Kawakami", "#C0392B", "#F4EADC") + node(920, 180, "Itō") + node(1080, 340, "Kobayashi")
                  + node(680, 460, "Fujimoto") + node(200, 460, "Kento (bị dồn chết)", "#8A1E2A", "#F4EADC"))
S[162] = lambda: rect(0, 0, 1280, 720, "#141626") + ceiling_lamp(900, 0, 80, "#C8D0E0") + rect(0, 560, 1280, 160, "#1A1E2C") + figure(380 + tt() * 50, 700, 0.95, "ito", "stern", "stand", arms=[(30, 40, 60, 130, "glove")])
# ---------- 22 Bí mật chín năm trước ----------
S[164] = lambda: rect(0, 0, 1280, 720, "#262C3C") + rect(340, 160, 600, 400, "#8A7A5A", 6) + photo(520, 340, "chie", 160, 200, -4, True) + photo(760, 340, "kobayashi", 160, 200, 5, True)
S[167] = lambda: (rect(0, 0, 1280, 720, "#222838") + rain(40) + g(photo(0, 0, "chie", 180, 220, 0, True), f"translate({560 - tt()*6},360) rotate({-tt()*2})")
                  + g(photo(0, 0, "atsushi", 180, 220, 0, True), f"translate({720 + tt()*6},360) rotate({tt()*2})") + line(640, 220, 640, 500, 4, "#F4EADC", 0.6))
S[169] = lambda: tokyo_night(True) + rect(0, 0, 1280, 720, "#7A6A4A", 0, 0.25) + figure(640 + tt() * 40, 700, 0.85, "kobayashi", "calm", "stand", flip=True, op=0.6)
# ---------- 23 Đêm cuối cùng ----------
S[171] = lambda: (tokyo_night(True) + puddles(630, 6, 12) + figure(320, 700, 0.85, "reiko", "stern", "stand", arms=[(40, 40, 110, 50, "open")]) + figure(560, 700, 0.9, "makita", "worry", "stand", flip=True)
                  + figure(900 - tt() * 20, 700, 0.85, "kawakami", "sly", "stand", flip=True) + figure(1080 - tt() * 20, 700, 0.8, "ito", "angry", "stand", flip=True))
S[174] = lambda: (tokyo_night(True) + figure(380, 700, 0.85, "reiko", "fear", "stand") + figure(560, 700, 0.9, "makita", "angry", "stand", arms=[(40, 40, 100, 40, "open"), (40, 40, 90, 60, "open")])
                  + figure(820 - min(140, tt() * 70), 700, 0.85, "ito", "angry", "stand", flip=True, arms=[(40, 40, 120, 60, "fist")]) + (rect(0, 0, 1280, 720, "#FFFFFF", 0, 0.3) if 1.8 < tt() < 1.95 else ""))
S[176] = D_vay_bat
S[178] = lambda: hospital() + "".join(ceiling_lamp(x, 0, 40, "#F0F4FF") for x in (300, 900)) + rect(160, 500, 280, 20, "#8A8A96", 3) + figure(300, 600, 0.85, "reiko", "sad", "sit", nod=12)
# ---------- 24 Sau cơn mưa ----------
S[180] = lambda: (rect(0, 0, 1280, 720, "#2A2E3A") + rect(240, 440, 800, 40, "#E8E4D8", 4) + "".join(mic(x, 440) for x in (480, 640, 800))
                  + "".join(figure(x, 560, 0.75, w, "sad", "stand", nod=18) for x, w in [(460, "imaizumi"), (640, "kitami"), (820, "fujimoto" if False else "otsuka")])
                  + camera_flash(200, 300) + camera_flash(1100, 260) + label(640, 80, "Cảnh sát nhận sai sót, xin lỗi", 28))
S[183] = lambda: (office() + desk(160, 520, 360) + figure(760 + tt() * 40, 700, 0.95, "reiko", "tired", "stand", arms=[(40, 40, 100, 110, "fist"), (40, 40, 90, 120, "fist")])
                  + rect(800 + tt() * 40, 420, 130, 96, "#C8A868", 4) + text(865 + tt() * 40, 476, "đồ cá nhân", 14, INK))
S[185] = lambda: (rect(0, 0, 1280, 720, "#1A1E2C") + window_rain(400, 60, 820, 520) + glow(800, 320, 300, "#FFD9A0", 0.15) + "".join(circ(480 + (i * 97) % 700, 140 + (i * 61) % 380, 6, ["#F2D060", "#E0306A", "#30C0C0"][i % 3], 0, 0.7) for i in range(20))
                  + figure(300, 760, 1.1, "reiko", "sad", "stand"))
# ---------- 25 Bình phẩm 4 ----------
S[187] = lambda: rect(0, 0, 1280, 720, "#222838") + rain(50) + fig_umb(700, 700, 0.8, "reiko", "calm") + figure(1000, 700, 0.8, "kikuta", "sad", "stand", flip=True)
S[190] = lambda: (rect(0, 0, 1280, 720, "#262C3C") + figure(640, 700, 0.85, "reiko", "stern", "stand", arms=[(40, 40, 90, 60, "envelope")]) + figure(960, 700, 0.85, "imaizumi", "stern", "stand", flip=True, arms=[(40, 40, 90, 60, "envelope")])
                  + label(800, 120, "Cùng một kiểu im lặng", 28))
S[192] = lambda: rect(0, 0, 1280, 720, "#222838") + rain(40) + umbrella_open(860, 560, 1.4, "#2A3A5A") + hands(860, 600, 0.6, 0.2)
# ---------- 26 Bình phẩm 5 ----------
S[194] = lambda: rect(0, 0, 1280, 720, "#262C3C") + rect(560, 60, 520, 600, "#4A4E5E", 6) + "".join(line(700 + i * 90, 60 + i * 40, 760 + i * 70, 300 + i * 60, 5, INK) for i in range(4)) + "".join(line(720 + i * 90, 320 + (tt() * 60 + i * 30) % 300, 720 + i * 90, 340 + (tt() * 60 + i * 30) % 300, 4, "#8AA0C0") for i in range(4))
S[199] = lambda: rect(0, 0, 1280, 720, "#262C3C") + rect(440, 560, 820, 20, "#5A4434", 3) + "".join(domino(520 + i * 150, 560, min(70, max(0, (tt() - i * 0.6) * 80)), t) for i, t in enumerate(["hồ sơ đóng", "hận thù", "báo thù", "âm mưu", "4 cái chết"]))
S[203] = lambda: rect(0, 0, 1280, 720, "#262C3C") + "".join(figure(x, 700, 0.75, w, "calm", "stand", flip=True, arms=[(40, 40, 60, 120, "fist")]) for x, w in [(560, "imaizumi"), (760, "kitami"), (960, "otsuka"), (1160, "ishikura")])
# ---------- 27 Bình phẩm 6 ----------
S[207] = lambda: rect(0, 0, 1280, 720, "#262C3C") + rain(30) + figure(720, 700, 1.0, "reiko", "calm", "stand") + g(figure(0, 0, 0.9, "reiko17", "sad", "stand"), "translate(980,700)", 0.45)
S[210] = lambda: rect(0, 0, 1280, 720, "#222838") + photo(860, 330, "kento", 240, 300) + hands(860, 560, 0.6, 0.5)
S[212] = lambda: rect(0, 0, 1280, 720, "#222838") + rect(0, 520, 1280, 200, "#1A1E2C") + rain(50) + g(umbrella(0, 0, 0.7, "#1E1E24"), "translate(700,600) rotate(80)") + g(umbrella(0, 0, 0.7, "#7A2A34"), "translate(980,640) rotate(-70)")
# ---------- 28 Bình phẩm 7 ----------
S[214] = lambda: rect(0, 0, 1280, 720, "#262C3C") + mirror(860, 360, 40, 560) + figure(700, 700, 0.9, "reiko", "calm", "stand") + figure(1020, 700, 0.9, "makita", "calm", "stand", flip=True) + rain(20)
S[217] = lambda: (rect(0, 0, 800, 720, "#1E2A44") + rect(800, 0, 480, 720, "#2A1E1E") + "".join(figure(x, 700, 0.55, w, "stern", "stand") for x, w in [(480, "kikuta"), (560, "yuda"), (640, "ishikura"), (720, "reiko")])
                  + "".join(figure(x, 700, 0.6, w, "stern", "stand", flip=True) for x, w in [(900, "makita"), (990, "kawakami"), (1080, "ito"), (1170, "kobayashi")]))
S[220] = lambda: rect(0, 0, 1280, 720, "#16161E") + glow(860, 360, 260, "#FFC890", 0.2) + figure(860, 700, 0.95, "makita", "calm", "stand") + g(figure(0, 0, 0.95, "kawakami", "sly", "stand"), "translate(1100,700)", 0.55)
S[223] = lambda: tokyo_night(True) + puddles(620, 5, 13) + g(umbrella(0, 0, 0.9, "#1E1E24"), "translate(820,640) rotate(75)")
# ---------- 29 Bình phẩm 8 ----------
S[225] = lambda: rect(0, 0, 1280, 720, "#222838") + eaves(140) + rain(40) + fig_umb(860, 700, 0.95, "kikuta", "calm", col="#2A3A5A")
S[228] = lambda: rect(0, 0, 1280, 720, "#262C3C") + rain(20) + figure(820, 700, 1.0, "reiko", "think", "stand") + g(figure(0, 0, 0.9, "kikuta", "calm", "stand", flip=True), "translate(1220,700)")
S[230] = lambda: tokyo_night(True) + puddles(620, 6, 14) + figure(560 + tt() * 40, 700, 0.85, "reiko", "calm", "stand") + fig_umb(700 + tt() * 40, 700, 0.9, "kikuta", "calm", col="#2A3A5A")
# ---------- 30 Bình phẩm 9 ----------
S[232] = lambda: rect(0, 0, 1280, 720, "#262C3C") + glow(860, 300, 320, "#FFD9A0", 0.2) + books_row(480, 500, [("Dâu Đêm", "#8A1E2A"), ("Linh hồn tội lỗi", "#2E4A6A"), ("Symmetry", "#5A4A6A"), ("Cơn mưa vô hình", "#4A5A6A")], 0.95, 3)
S[235] = lambda: rect(0, 0, 1280, 720, "#262C3C") + scales(860, 420, 1.2, 8 * math.sin(tt() * 0.8)) + label(700, 600, "giải đố", 24) + label(1020, 600, "cảm xúc", 24)
S[238] = lambda: rect(0, 0, 1280, 720, "#262C3C") + books_row(480, 520, [("1. Dâu Đêm", "#8A1E2A"), ("2. Linh hồn tội lỗi", "#2E4A6A"), ("3. …", "#5A4A6A"), ("4. Cơn mưa vô hình", "#4A5A6A")], 0.95, min(3, int(tt() * 0.8)))
# ---------- 31 Kết ----------
S[240] = E_mua_tanh
S[242] = lambda: rect(0, 0, 1280, 720, "#262C3C") + label(860, 300, "Im lặng?", 40) + label(860, 400, "hay lên tiếng?", 40, "#F2D060")
S[244] = lambda: (sky(False, "#C89A7A") + buildings(560) + rect(0, 560, 1280, 160, "#5A5A6A") + puddles(600, 5, 15) + figure(560 + tt() * 50, 690, 1.0, "reiko", "smile", "stand", arms=[(30, 40, 50, 140, "fist")]))
S[246] = lambda: sky(False, "#E8A86A") + buildings(560) + rect(0, 560, 1280, 160, "#6A6A7A") + label(860, 300, "Hẹn gặp lại", 50)
