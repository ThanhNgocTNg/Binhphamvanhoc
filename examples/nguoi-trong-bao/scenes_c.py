from helpers import *
S = {}
VG = {}
NIGHT = dict(stars=[(1060, 280, 46)], vortices=[])
def walk(x0, v=60): return x0 + tt() * v
def rain(n=60):
    return "".join(line(x, (y + tt() * 400) % 760 - 40, x - 10, (y + tt() * 400) % 760, 3, "#A8C0D8") for x, y in [((i * 97) % 1280, (i * 53) % 720) for i in range(n)])

# ---------------- 14 Tóm tắt 10 ----------------
S[105] = lambda: (box_room() + rect(460, 380, 360, 120, "#E9DCC0", 5) + lying_fig() + frame_pic(300, 520, 120, 150, g(face(0, 0, 0.25, "varenka", "smile"), "translate(0,8)"), op=1 if tt() < 1.2 else 0)
                  + g(rect(-75, -8, 150, 16, "#6B4428", 3), "translate(300,600)", 1 if tt() >= 1.2 else 0))
def lying_fig():
    c = WHO["belikov"]
    return poly([(520, 370), (780, 360), (790, 410), (520, 420)], "#7A6A8A") + g(face(0, 0, 0.42, "belikov", "closed"), "translate(500,380) rotate(-90)")
S[108] = lambda: (rect(0, 0, 1280, 720, "#3A3640") + coffin(760, 420, 1.1) + candle(380, 640, 1.4) + candle(1150, 640, 1.4))
S[109] = lambda: (sky(False, "#5A6A7A") + rect(0, 470, 1280, 250, "#6A6A5A") + "".join(g(figure(0, 0, 0.7, w, "sad", "stand") + umbrella(0, -300, 0.5, open_=True) + galoshes(0, 10, 0.32), f"translate({(x + tt() * 40) % 1400 - 60},680)")
                  for x, w in [(100, "hieutruong"), (300, "giao"), (500, "bagiaonga"), (700, "dan1"), (900, "kovalenko"), (1100, "dan2")])
                  + g(rect(-160, -50, 320, 70, "#3A2A1E", 5), f"translate({(600 + tt() * 40) % 1400 - 60},560)") + rain())
VG[109] = dict(vortices=[])
S[110] = lambda: (street(curtain=True) + rain(40) + rect(0, 0, 1280, 720, "#5A5E6A", 0, 0.25))

# ---------------- 15 Tóm tắt 11 ----------------
S[112] = lambda: (barn() + figure(420, 640, 0.9, "ivan", "worry", "sit", nod=8 * math.sin(tt())) + figure(720, 640, 0.9, "burkin", "neutral", "sit", flip=True))
VG[112] = NIGHT
S[114] = lambda: (barn() + figure(560, 660, 1.0, "ivan", "angry", "sit", arms=[(40, 40, 200, -60)]) + "".join(g(rect(-40, -50, 80, 100, "#F4EADC" if i % 2 else "#E8C45A", 3), f"translate({780+160*math.cos(tt()+i)},{300+80*math.sin(tt()*1.3+i)}) rotate({20*i})") for i in range(5)))
VG[114] = NIGHT
S[116] = lambda: (bg_rays(["#2A4DB0", "#3560C0"], 640, 760) + figure(640, 780 - min(40, tt() * 30), 1.6, "ivan", "angry", "bust"))
S[117] = lambda: (barn() + figure(360, 640, 0.9, "burkin", "closed", "sit", flip=True) + figure(900, 680, 1.0, "ivan", "sad", "stand", arms=[(40, 40, 120, -10)])
                  + "".join(circ(1010 + 10 * i, 330 - ((tt() * 30 + i * 20) % 80), 10 + i * 3, "#D8D4CC", 0, 0.6) for i in range(3)))
VG[117] = NIGHT

# ---------------- 16 Bình phẩm 3 ----------------
S[119] = lambda: (staircase() + figure(760, 600, 0.9, "belikov", "shock", "squat") + text(960, 200, "HA HA", 70, "#C0392B", bold=True))
S[121] = lambda: (sky() + rect(0, 480, 1280, 240, "#8AAA5A") + "".join(sunflower(x, 470, 0.9) for x in (480, 640, 1120, 1240)) + figure(860, 720, 1.1, "varenka", "shock", "stand", nod=10 * math.sin(tt() * 7)))
S[123] = lambda: (rect(0, 0, 1280, 720, "#3A3640") + sack(820, 640, 380, 520, 0.95) + "".join(path(f"M{820+dx} {180+dy} l{20+10*tt()} {60} l-30 50 l{30+8*tt()} 70", w=7, col="#F2D060") for dx, dy in [(-60, 40), (40, 80), (100, 200)])
                  + text(1100, 160, "HA HA", 50, "#F2D060", bold=True))
S[124] = lambda: (rect(0, 0, 820, 720, "#F2C230") + rect(820, 0, 460, 720, "#5A5E6A") + sunflower(560, 360, 1.0) + bicycle(640, 600, 0.9) + text(600, 160, "♪", 70, INK, bold=True)
                  + umbrella(1000, 420, 1.2) + galoshes(1100, 640, 0.8) + rect(820, 0, min(460, tt() * 30), 720, "#F2C230", 0, 0.6))

# ---------------- 17 Bình phẩm 4 ----------------
S[126] = lambda: (rect(0, 0, 1280, 720, "#3A3640") + coffin(800, 400, 1.0, lid=min(1, tt() * 0.12)) + candle(1200, 640, 1.2))
S[129] = lambda: (rect(0, 0, 1280, 720, "#5A5E6A") + umbrella(820, 420, 2.2))
S[131] = lambda: (sky(False, "#5A6A7A") + rect(0, 470, 1280, 250, "#6A6A5A") + "".join(g(umbrella(0, 0, 0.55, open_=True) + galoshes(0, 220, 0.35), f"translate({(x + tt() * 50) % 1400 - 60},{430})") for x in range(0, 1400, 170)) + rain())
VG[131] = dict(vortices=[])

# ---------------- 18 Bình phẩm 5 ----------------
S[132] = lambda: (rect(0, 0, 1280, 720, "#E9DCC0") + text(830, 150, "KIỂU BÊ-LI-CỐP", 60, "#8C1E14", bold=True) + figure(830, 700, 1.0, "giao", "worry", "stand", arms=[(40, 40, 110, 140)]) + umbrella(940, 600, 0.9))
S[134] = lambda: (rect(0, 0, 1280, 720, "#4A4E5A") + rect(420, 520, 860, 40, "#2A2A30", 4) + "".join(line(x, 530, x + 10, 550, 4, "#8A8C90") for x in range(420, 1280, 40))
                  + "".join(g(sack(0, 0, 90, 170, 0.95) + circ(0, -190, 26, "#E6D6C2", 3), f"translate({(460 + i * 160 + tt() * 60) % 860 + 420},520)") for i in range(6))
                  + rect(1100, 200, 180, 320, "#6A6070", 5))
S[136] = lambda: (rect(0, 0, 1280, 720, "#E9DCC0") + rect(460, 160, 340, 400, "#5A5E6A", 5) + rect(840, 160, 340, 400, "#F2C230", 5)
                  + text(630, 260, "CẤM", 60, "#F4EADC", bold=True) + text(630, 360, "= an toàn", 36, "#F4EADC", bold=True) + text(1010, 260, "TỰ DO", 56, INK, bold=True) + text(1010, 360, "= nguy hiểm", 34, INK, bold=True))
S[137] = lambda: (street(curtain=True) + path(f"M-40 720 L-40 {300-tt()*20} Q640 {40-tt()*20} 1320 {300-tt()*20} L1320 720 Z", fill="#8A8C90", w=8, op=0.55) + figure(820, 700, 0.4, "belikov", "neutral", "stand"))

# ---------------- 19 Bình phẩm 6 ----------------
S[140] = lambda: (rect(0, 0, 1280, 720, "#2B2620") + frame_pic(820, 360, 760, 480, g(barn(), "translate(-350,-220) scale(0.55)") + figure(-120, 190, 0.45, "burkin", "smile", "sit") + figure(120, 190, 0.45, "ivan", "neutral", "sit", flip=True)))
S[142] = lambda: (barn() + figure(840, 650, 1.0, "burkin", "neutral", "sit", flip=True, arms=[(40, 40, 160, 0 + 20 * math.sin(tt() * 2))]) + figure(560, 640, 0.85, "ivan", "worry", "sit"))
VG[142] = NIGHT
S[144] = lambda: (rect(0, 0, 1280, 720, "#1E2440") + circ(1120, 130, 60, "#F2D060", 4) + figure(620, 790, 1.2, "burkin", "closed", "bust") + figure(1000, 790, 1.2, "ivan", "neutral", "bust", flip=True))
VG[144] = dict(stars=[(1120, 130, 60)], vortices=[(820, 120, 200, 1)])
S[146] = lambda: (barn() + figure(560, 640, 0.9, "burkin", "closed", "sit") + figure(1000, 640, 0.9, "ivan", "worry", "sit", flip=True) + text(780, 330 + 8 * math.sin(tt() * 3), "?", 120, "#F2D060", bold=True))
VG[146] = NIGHT
S[148] = lambda: (rect(0, 0, 1280, 720, "#8A6A5A") + "".join(figure(480 + i * 200, 700, 0.75, w, "smile", "stand") for i, w in enumerate(["burkin", "giao", "bagiaonga", "dan1"]))
                  + "".join(g(speech(0, 0, "...", 30, 90), f"translate({580+i*200},{300+10*math.sin(tt()*3+i)})") for i in range(3)))
S[150] = lambda: (street() + figure(820, 700, 0.6, "belikov", "worry", "squat") + "".join(figure(x, 720, 0.85, w, "smile" if tt() < 3 else "neutral", "stand", flip=(tt() > 3)) + umbrella(x + 60, 620, 0.6) for x, w in [(520, "giao"), (1040, "bagiaonga"), (1180, "dan1")]))

# ---------------- 20 Bình phẩm 7 ----------------
S[151] = lambda: (rect(0, 0, 1280, 720, "#2B2620") + "".join(g(rect(-140, -120, 280, 240, c, 6) + body, f"translate({x},360)", 1 if tt() > i * 1.2 else 0.25) for i, (x, c, body) in enumerate([
                  (520, "#5A2418", drum(0, 20, 0.6, True)), (820, "#5A5E6A", umbrella(0, 30, 0.8)), (1120, "#6A8A4A", hut(-10, -40, 0.45))])))
S[152] = lambda: (bg_split("#5A2418", "#5A5E6A", None, 0.5) + drum(560, 360, 0.8) + umbrella(1060, 400, 1.3) + figure(820, 700, 0.8 - 0.05 * math.sin(tt()), "dan1", "worry", "squat"))
S[155] = lambda: (bg_split("#6A8A4A", "#5A5E6A", None, 0.5) + figure(620, 700, 1.05, "lao", "cry", "stand") + figure(1040, 700, 1.05, "belikov", "neutral", "stand") + umbrella(1140, 600, 0.85))
S[157] = lambda: card(["Sống thế nào", "cho ra sống?"], "#2B2620", "#6A8A4A", 62)

# ---------------- 21 Bình phẩm 8 ----------------
S[158] = lambda: (rect(0, 0, 1280, 720, "#6A5A4A") + rect(560, 160, 520, 420, "#A8C8D0", 6, 0.6) + galoshes(820, 460, 1.6) + label(820, 620, "giày cao su · thế kỷ 19", 28))
S[161] = lambda: (rect(0, 0, 1280, 720, "#2A3040") + "".join(rect(x, y, 150, 100, "#3E6A9A" if (int(tt() * 3 + x) % 3) else "#6FA8DC", 4) for x, y in [(480, 120), (680, 100), (900, 130), (1080, 220), (460, 300)])
                  + rect(560, 260, 420, 400, "#A8C8D0", 6, 0.35) + figure(770, 640, 0.9, "giao", "worry", "sit"))
S[163] = lambda: (room("#5A6A7A") + g(door(0, 0, 200, 340, min(1, tt() * 0.6), "#5A3A24"), "translate(560,180)") + rect(560, 180, 200 * min(1, tt() * 0.6), 340, "#F2D060", 0, 0.8)
                  + figure(1000 + min(60, tt() * 15), 700, 1.0, "giao", "worry", "stand", flip=True))
S[165] = lambda: (street() + circ(1150, 110, 60, "#F7D44A", 5) + rect(380, 260, 300, 440, "#A8C8D0", 6, 0.35) + figure(walk(520, 70), 700, 0.95, "giao", "smile", "stand"))

# ---------------- 22 Kết ----------------
S[167] = lambda: (rect(0, 0, 1280, 720, "#1E2440") + circ(1080, 150, 60, "#F2D060", 4) + poly([(0, 500), (1280, 470), (1280, 720), (0, 720)], "#3A4A2A") + figure(820, 700, 1.0, "ivan", "neutral", "stand", arms=[(40, 40, 120, -10)]))
VG[167] = dict(stars=[(1080, 150, 60), (300, 90, 14), (600, 70, 12)], vortices=[(640, 180, 260, 1)])
S[169] = lambda: (rect(0, 0, 1280, 720, "#E9DCC0") + "".join(g(sack(0, 0, 200, 300, 0.95) + text(0, -120, t, 24, "#F4EADC", bold=True), f"translate({560+i*250},{560}) rotate({6*math.sin(tt()*2+i)})") for i, t in enumerate(["thay đổi", "dị nghị", "chính mình"])))
S[171] = lambda: (sky(False, "#E8A86A") + circ(1100, 380, 90, "#F7D44A", 5) + poly([(0, 470), (1280, 450), (1280, 720), (0, 720)], "#8AAA5A") + birches((180, 1240), 500, 300)
                  + figure(walk(520, 40), 700, 0.95, "ivan", "smile", "stand") + umbrella(400, 650, 0.7, r=80) + text(760, 110, "Hẹn gặp lại", 56, "#2B2620", bold=True))
VG[171] = dict(stars=[(1100, 380, 90)], vortices=[(500, 140, 220, 1)])
