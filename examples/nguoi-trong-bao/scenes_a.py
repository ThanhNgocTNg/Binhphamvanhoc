from helpers import *
S = {}
VG = {}
NIGHT = dict(stars=[(1060, 280, 46)], vortices=[])

def walk(x0, v=60): return x0 + tt() * v

# ---------------- 1 Hook ----------------
S[1] = lambda: (street() + birches((640,), 520, 300) + figure(walk(200, 55), 700, 1.0, "belikov", "neutral", "stand", arms=[(40, 40, 110, 140)]) + umbrella(walk(330, 55), 600, 0.9) + galoshes(walk(200, 55), 712, 0.45))
S[2] = lambda: (bg_split("#C9A06A", "#5A5E6A", None, 0.5) + umbrella(420, 420, 1.6) + watch(880, 360, 1.8, cased=(tt() % 4) > 1.5))
S[4] = lambda: (rect(0, 0, 1280, 720, "#B5823F") + rect(200, 460, 880, 30, "#6B4428", 4) + penknife(640, 360, 2.4, True, max(0, 1 - tt() * 0.4)) + g(line(0, 0, 220, 0, 22, "#E8C45A") + poly([(220, -11), (270, 0), (220, 11)], "#F4D6B4"), "translate(300,560) rotate(-8)"))
S[5] = lambda: (street(curtain=True) + "".join(g(face(0, 0, 0.32, w, "worry"), f"translate({x},{y})") for x, y, w in [(98, 340, "dan1"), (370, 355, "bagiaonga"), (848, 365, "afanasy")])
                + figure(640, 700, 0.85, "belikov", "neutral", "stand") + umbrella(730, 610, 0.75))
S[6] = lambda: (rect(0, 0, 1280, 720, "#3A3640") + coffin(760, 420, 1.1) + candle(380, 640, 1.4) + candle(1150, 640, 1.4))
S[8] = lambda: (bg_split("#2B2620", "#5A5E6A", None, 0.45) + rect(80, 180, 680, 280, "#E9DCC0", 6) + text(420, 310, "NGƯỜI TRONG BAO", 54, INK, bold=True)
                + text(420, 390, "A. Sê-khốp · 1898", 34, "#8C3B2E") + figure(1000, 780, 1.4, "belikov", "neutral", "bust"))
S[9] = lambda: (street() + "".join(figure(x, 700, 0.75, w, "neutral", "stand") + sack(x, 712, 190, 380, min(0.85, max(0, tt() * 0.25 - i * 0.2))) for i, (x, w) in enumerate([(260, "dan1"), (480, "bagiaonga"), (700, "kovalenko"), (920, "afanasy"), (1140, "dan2")])))

# ---------------- 2 Tác giả ----------------
S[10] = lambda: (rect(0, 0, 1280, 720, "#6FA8DC") + path("M120 520 Q200 380 330 420 Q400 520 300 620 Q180 640 120 520 Z", fill="#8AB050", w=5) + text(240, 520, "Việt Nam", 28, INK, bold=True)
                 + path("M620 120 Q900 60 1200 140 Q1240 300 1000 330 Q760 340 640 260 Z", fill="#C9A06A", w=5) + text(920, 230, "Nước Nga", 34, INK, bold=True)
                 + path(f"M330 470 Q560 {300-40*math.sin(tt())} {min(820, 360+tt()*80)} 280", w=8, col="#8C1E14"))
S[12] = lambda: (sky() + rect(0, 460, 1280, 260, "#2A5C8A") + "".join(path(f"M{x} {500+(x%3)*40} q30 -10 60 0", w=5, col="#A8D4F0") for x in range(20, 1280, 120))
                 + g(poly([(-120, 0), (120, 0), (90, 50), (-90, 50)], "#6B4428") + line(0, 0, 0, -200, 6) + poly([(6, -190), (110, -30), (6, -30)], "#F4EADC"), f"translate({700+20*math.sin(tt()*0.7)},470)")
                 + onion_church(240, 470, 0.8) + label(1000, 140, "Ta-gan-rốc · 1860–1904", 32))
S[13] = lambda: (room("#6A5A4A") + table(260, 520, 760) + g(path("M0 0 C-80 -40 -80 -140 0 -160 M0 0 C80 -40 80 -140 0 -160", w=8, col="#3A3A3A") + circ(0, 0, 26, "#C9C3B0"), "translate(500,440)")
                 + g(line(0, 0, 0, -200, 12, "#8A5A34") + poly([(-10, 0), (10, 0), (0, 40)], INK), f"translate({820+10*math.sin(tt()*3)},420) rotate(25)") + rect(700, 470, 260, 40, "#F4EADC", 3)
                 + heart(380, 200, 0.6) + heart(880, 200, 0.6) + text(380, 300, "y học", 28, INK, bold=True) + text(880, 300, "văn chương", 28, INK, bold=True))
S[15] = lambda: (rect(0, 0, 1280, 720, "#3E6A6B") + "".join(g(book(0, 0, 1.8, False, c) + text(0, 4, t, 15, "#F4EAD6", bold=True), f"translate({x},360)", 1 if (i == 0 or tt() > 2) else 0.5)
                 for i, (x, c, t) in enumerate([(340, "#8C3B2E", "Người trong bao"), (640, "#4E5A3A", "Khóm lý gai"), (940, "#2B2620", "Về tình yêu")]))
                 + text(640, 140, "Bộ ba nhỏ", 52, "#F4EADC", bold=True) + (circ(340, 360, 170, "none", 8, 0.7 + 0.3 * math.sin(tt() * 3), "#F2D060")))

# ---------------- 3 Tóm tắt 1 ----------------
S[18] = lambda: (sky(False, "#C87A5A") + poly([(0, 470), (1280, 450), (1280, 720), (0, 720)], "#8A7A3A") + g(rect(-260, -260, 520, 260, "#8A6A3A", 6) + poly([(-300, -260), (0, -400), (300, -260)], "#5A3A24") + rect(-60, -150, 120, 150, "#2A1E14", 4), "translate(820,560)")
                 + figure(walk(140, 50), 700, 0.8, "ivan", "neutral", "stand", arms=[(40, 40, 140, -40)]) + figure(walk(30, 50), 700, 0.8, "burkin", "neutral", "stand")
                 + line(walk(250, 50), 420, walk(330, 50), 260, 6, "#3A2A1E"))
VG[18] = dict(vortices=[(400, 130, 220, 1)])
S[20] = lambda: (barn() + figure(420, 640, 0.9, "ivan", "neutral", "sit") + figure(700, 640, 0.9, "burkin", "smile", "sit", flip=True, nod=4 * math.sin(tt())) + line(160, 560, 230, 300, 8, "#3A2A1E"))
VG[20] = NIGHT
S[21] = lambda: (sky() + rect(0, 520, 1280, 200, "#8AAA5A") + ru_house(260, 560, 360, 300, "#C9A06A") + figure(440, 560, 0.8, "mavra", "worry", "stand", op=0.95)
                 + line(800, 470, 1280, 450, 6) + "".join(line(800 + i * 60, 462 - i * 2, 800 + i * 60, 480 - i * 2, 4) for i in range(8)) + label(1040, 380, "đường xe lửa", 28))
S[24] = lambda: (barn() + g(ell(-70 + min(60, tt() * 15), 30, 90, 26, "#8A7A5A") + circ(0, -20, 70, "#C9A06A") + path("M0 -20 m-50 0 a50 50 0 1 1 50 50 a34 34 0 1 1 -30 -34 a18 18 0 1 1 18 18", w=6), "translate(1000,440)")
                 + figure(420, 660, 1.0, "burkin", "smile", "sit", arms=[(40, 40, 180, -20)]))
VG[24] = NIGHT

# ---------------- 4 Tóm tắt 2 ----------------
S[26] = lambda: (street() + figure(walk(250, 45), 700, 1.0, "belikov", "neutral", "stand", arms=[(40, 40, 110, 140)]) + umbrella(walk(380, 45), 600, 0.9) + galoshes(walk(250, 45), 712, 0.45) + circ(1150, 110, 60, "#F7D44A", 5))
S[28] = lambda: (rect(0, 0, 1280, 720, "#E9DCC0") + rect(0, 540, 1280, 180, "#B5823F") + umbrella(300, 450, 1.3) + watch(640, 420, 1.5) + penknife(980, 440, 1.6))
S[29] = lambda: (bg_split("#5A5E6A", "#8A8C90", None, 0.5) + figure(640, 800, 1.7, "belikov", "worry" if (tt() % 3) < 2.5 else "closed", "bust")
                 + "".join(circ(cx, 290, 16, "#F4EADC", 3) for cx in (500, 830)))
S[31] = lambda: (street() + carriage(walk(300, 70), 640, 1.0))
S[32] = lambda: (rect(0, 0, 1280, 720, "#3A3640") + figure(640, 680, 1.0, "belikov", "neutral", "stand") + sack(640, 700, 360, min(620, 200 + tt() * 90), 0.88))

# ---------------- 5 Bình phẩm 1 ----------------
S[33] = lambda: (rect(0, 0, 1280, 720, "#E9DCC0") + "".join(g(it, "", 1 if tt() > i * 1.4 else 0) for i, it in enumerate([
                 umbrella(520, 380, 1.0), watch(720, 330, 1.0), penknife(900, 330, 1.0), galoshes(620, 600, 0.9), g(poly([(-80, -120), (80, -120), (100, 120), (-100, 120)], "#5A5E6A"), "translate(1100,480)")])))
S[36] = lambda: (rect(0, 0, 1280, 720, "#2B2620") + "".join(text(820 + 180 * math.cos(i * 1.3), 360 + 160 * math.sin(i * 1.3), "BAO", 30 + i * 10, "#E8B830", bold=True) for i in range(min(8, int(tt() * 1.5) + 1)))
                 + figure(820, 640, 0.8, "belikov", "neutral", "stand") + sack(820, 652, 260, min(500, tt() * 60), 0.7))
S[37] = lambda: (rect(0, 0, 1280, 720, "#3E6A6B") + "".join(g(rect(0, 0, 220, 40, ["#E9DCC0", "#E8C45A", "#E8851E", "#C0392B"][i], 4) + text(110, 30, t, 24, INK, bold=True), f"translate({440+i*200},{600-i*130})", 1 if tt() > i * 1.5 else 0.25)
                 for i, t in enumerate(["vật dụng", "khuôn mặt", "suy nghĩ", "cuộc đời"])))
S[39] = lambda: (bg_split("#E8C45A", "#3A3640", None, 0.5) + figure(640, 780, 1.3, "belikov", "smile", "bust") + figure(1040, 780, 1.3, "belikov", "shock", "bust"))
S[41] = lambda: (room("#5A4A3A") + table(480, 540, 700)
                 + g(line(0, 0, 0, -200, 12, "#8A5A34") + poly([(-10, 0), (10, 0), (0, 40)], INK), f"translate({960+10*math.sin(tt()*3)},480) rotate(25)") + label(830, 150, "Ngắn gọn là chị em của tài năng", 32))
