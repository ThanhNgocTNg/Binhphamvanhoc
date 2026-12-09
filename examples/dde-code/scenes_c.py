from helpers import *
S = {}
VG = {}
NOVORT = dict(vortices=[])

# ---------------- 14 Bình phẩm 4 ----------------
S[88] = lambda: (rect(0, 0, 1280, 720, "#5A5A70") + g(figure(0, 0, 1.05, "reiko17", "sad", "stand"), "translate(980,700)", 0.4) + figure(760, 700, 1.1, "reiko", "neutral", "stand"))
S[91] = lambda: (rect(0, 0, 1280, 720, "#3A2A22") + glow(820, 380, 380, "#FFD9A0", 0.5) + hands(820, 380, 1.2, min(1, tt() * 0.25)))
S[92] = lambda: (bg_rays(["#5A3E2A", "#7A5634"], 820, 760) + glow(830, 400, 380, "#FFD9A0", 0.45) + figure(700, 720, 1.05, "sata", "smile", "stand") + figure(960, 720, 1.0, "reiko", "smile", "stand", flip=True))

# ---------------- 15 Tóm tắt 8 ----------------
S[95] = lambda: (bar_room() + figure(460, 620, 1.0, "gantetsu", "sly", "sit", arms=[(40, 40, 200, 40)]) + money(700, 430, 0.8) + figure(960, 620, 0.95, "dan1", "shock", "sit", flip=True))
S[97] = lambda: (office(False) + board(300, 120, 640, 360, True, True) + figure(1100, 720, 1.0, "reiko", "worry", "stand", flip=True))
S[98] = lambda: (rect(0, 0, 1280, 720, "#2A2E44") + path(f"M200 650 Q400 {360} {min(640, 200+tt()*80)} 300", w=10, col="#E8A050") + path(f"M1080 650 Q900 360 {max(640, 1080-tt()*80)} 300", w=10, col="#8A8EA8")
                 + text(640, 260, "?", 110, "#F2D060", bold=True) + figure(200, 700, 0.5, "reiko", "neutral", "stand") + figure(1080, 700, 0.5, "gantetsu", "sly", "stand"))

# ---------------- 16 Tóm tắt 9 ----------------
S[100] = lambda: (office(False) + figure(640, 720, 1.2, "kitami", "sly", "stand") + poly([(640, 720), (1280, 680), (1280, 720)], "#141418", 0, 0.5)
                  + (circ(612, 300, 30, "#F4F6F6", 0, 0.8) if (tt() % 3) < 0.3 else ""))
S[102] = lambda: (rect(0, 0, 1280, 720, "#1E2236") + figure(640, 790, 1.5, "kitami", "sly", "bust", arms=[(80, 60, 160, -80)]) + phone(830, 380, 0.9, False, True))
S[103] = lambda: (dark_room() + figure(420, 700, 1.0, "reiko", "angry", "squat") + cuffs(470, 560, 0.8) + figure(880, 700, 1.05, "kitami", "sly", "stand", flip=True, arms=[(40, 40, 230, 40)])
                  + gun_shape(660, 450, 0.8, 180) + circ(640, 120, 60, "#F2E2A0", 0, 0.25 + 0.1 * math.sin(tt() * 5)))
VG[103] = NOVORT
S[105] = lambda: (dark_room() + figure(380, 700, 0.9, "reiko", "shock", "squat") + figure(700, 700, 0.95, "kitami", "sly", "stand", flip=True)
                  + g(figure(0, 0, 0.95, "yukari", "neutral", "stand"), f"translate({1090 - min(80, tt() * 25)},700)", min(1, 0.2 + tt() * 0.25)))
VG[105] = NOVORT

# ---------------- 17 Tóm tắt 10 ----------------
S[108] = lambda: (rect(0, 0, 1280, 720, "#3A3E58") + mirror(640, 360, 360, 520) + figure(440, 700, 1.0, "reiko", "neutral", "stand") + g(figure(0, 0, 1.0, "yukari", "sad", "stand", flip=True), "translate(840,700)", 0.8))
S[110] = lambda: (hospital() + figure(560, 520, 0.85, "yukari", "cry", "squat", nod=3 * math.sin(tt() * 6)))
S[112] = lambda: (rect(0, 0, 1280, 720, "#4A4030") + glow(640, 360, 420, "#FFD9A0", 0.4) + figure(520, 700, 1.0, "yukari", "smile", "stand") + g(figure(0, 0, 1.0, "bannu", "smile", "stand", flip=True), "translate(780,700)", max(0.15, 1 - tt() * 0.15))
                  + rect(640, 0, 640, 720, "#3A3E58", 0, min(0.7, tt() * 0.1)))
S[114] = lambda: (rect(0, 0, 1280, 720, "#1E2236") + figure(460, 700, 1.0, "yukari", "sad", "stand") + figure(840, 700, 1.05, "kitami", "sly", "stand", flip=True, arms=[(40, 40, 230, 40)])
                  + circ(640, 120, 70, "#F2E2A0", 0, 0.15))
VG[114] = NOVORT

# ---------------- 18 Tóm tắt 11 ----------------
S[116] = lambda: (tokyo_night(False) + figure(walk(700, 50), 700, 0.9, "reiko", "neutral", "stand") + figure(walk(380, 50), 700, 0.85, "ioka", "smile", "stand", nod=-6))
VG[116] = dict(vortices=[(400, 120, 200, 1), (950, 140, 220, -1)])
S[118] = lambda: (dark_room() + flashlight(1000, 360, 200 + 10 * math.sin(tt() * 2)) + figure(1000, 700, 1.0, "ioka", "angry", "stand", flip=True, arms=[(40, 40, 200, 0)])
                  + figure(1160, 700, 1.0, "gantetsu", "angry", "stand", flip=True) + figure(360, 700, 0.85, "reiko", "shock", "squat"))
VG[118] = NOVORT
S[120] = lambda: (dark_room() + figure(520 + min(120, tt() * 60), 700, 0.95, "yukari", "angry", "stand", nod=-14) + figure(860, 700, 1.0, "kitami", "shock", "stand", flip=True)
                  + (circ(780, 420, 60, "#F8EEB0", 0, 0.7) if (tt() % 1.3) < 0.15 else ""))
VG[120] = NOVORT
S[123] = lambda: (sky(False, "#C87A6A") + buildings(560) + rect(0, 560, 1280, 160, "#5A5A66") + g(rect(-150, -70, 300, 90, "#F4F4F4", 5) + rect(-60, -100, 120, 34, "#C0392B" if (tt() % 1) < 0.5 else "#2E6FC0", 4)
                  + circ(-90, 20, 28, "#2A2A30", 4) + circ(90, 20, 28, "#2A2A30", 4), "translate(380,640)") + figure(860, 710, 1.0, "reiko", "sad", "stand"))
VG[123] = dict(vortices=[(640, 120, 240, 1)])
S[126] = lambda: tokyo_night(False)
VG[126] = dict(vortices=[(640, 120, 260, 1)])

# ---------------- 19 Bình phẩm 5 ----------------
S[127] = lambda: (rect(0, 0, 1280, 720, "#1E2236") + rain(60) + rect(820, 0, 460, 720, "#E8A050", 0, 0.25) + figure(840, 790, 1.5, "gantetsu", "sly", "bust") + circ(1010, 480, 8, "#E0306A", 0))
VG[127] = NOVORT
S[129] = lambda: (dark_room() + money(620, 300, 0.9) + g(door(0, 0, 200, 340, min(1, tt() * 0.5), "#3A3E58"), "translate(900,220)") + figure(1000, 700, 1.0, "gantetsu", "angry", "stand", flip=True))
VG[129] = NOVORT
S[132] = lambda: (rect(0, 0, 1280, 720, "#3A4256") + glow(820, 300, 360, "#FFD9A0", 0.5) + scales(820, 280, 1.5, 12 * math.sin(tt() * 1.4)) + label(640, 400, "luật lệ", 30) + label(1000, 400, "công lý", 30))

# ---------------- 20 Bình phẩm 6 ----------------
S[135] = lambda: (office(False) + badge(820, 220, 1.0) + figure(820, 720, 1.0, "kitami", "sly", "stand") + poly([(820, 720), (1280, 690), (1280, 720)], "#141418", 0, 0.5))
S[137] = lambda: (rect(0, 0, 1280, 720, "#3A3E58") + stairs_pair(460, 680, 5, 140, 90) + figure(1020, 320, 0.55, "kitami", "sly", "stand") + "".join(g(figure(0, 0, 0.3, w, "worry", "stand"), f"translate({x},700)") for x, w in [(500, "dan1"), (580, "reiko"), (660, "otsuka")]))
S[138] = lambda: (rect(0, 0, 1280, 720, "#3A4256") + glow(820, 400, 380, "#FFD9A0", 0.4) + stairs_pair(460, 640, 4, 170, 110) + "".join(label(560 + i * 136, 610 - i * 110, t, 24) for i, t in enumerate(["nữ", "nam", "cơ sở", "tinh hoa"])))
S[140] = lambda: (rect(0, 0, 1280, 720, "#2A2E44") + stairs_pair(460, 640, 4, 110, 100, "#6A88A8") + stairs_pair(840, 640, 4, 110, 100, "#A84A4A") + label(620, 120, "ngành cảnh sát", 26) + label(1020, 120, "kẻ giết người", 26))

# ---------------- 21 Bình phẩm 7 ----------------
S[143] = lambda: (rect(0, 0, 1280, 720, "#141626") + ell(820, 470, 220, 60, "#F4F6F6", 4) + strawberry(820, 380, 1.6) + circ(820, 100, 80, "#F2E2A0", 0, 0.2))
VG[143] = NOVORT
S[145] = lambda: (rect(0, 0, 1280, 720, "#141626") + "".join(g(face(0, 0, 0.4, w, "neutral") + rect(-60, 70, 120, 70, "#3AA0C0", 3, 0.8), f"translate({x},{y})") for x, y, w in [(540, 260, "dan1"), (780, 240, "ioka"), (1020, 260, "dan2"), (660, 520, "yuda"), (900, 520, "dan1")])
                  + rect(0, 0, 1280, 720, "#3AA0C0", 0, 0.08 + 0.06 * math.sin(tt() * 8)))
VG[145] = NOVORT
S[148] = lambda: (rect(0, 0, 1280, 720, "#2A3242") + glow(620, 380, 200, "#8AC0E0", 0.35) + glow(1000, 380, 220, "#6AB0E0", 0.4) + phone(620, 380, 1.6, True) + label(620, 600, "2006", 36) + phone(1000, 380, 1.8) + label(1000, 600, "hôm nay", 36))
S[150] = lambda: (rect(0, 0, 1280, 720, "#3A3E58") + phone(820, 380, 2.6) + "".join(rect(760, (200 + i * 90 - tt() * 120) % 360 + 220, 120, 70, c, 0, 0.8) for i, c in enumerate(["#C0392B", "#E8A050", "#3AA0C0", "#6A6A72"])))
S[151] = lambda: (office() + desk(480, 520, 520) + phone(740, 500, 0.5, False, False) + figure(1000, 720, 1.0, "giao", "neutral", "stand", flip=True))

# ---------------- 22 Bình phẩm 8 ----------------
S[153] = lambda: (rect(0, 0, 1280, 720, "#3A3E58") + mirror(820, 360, 300, 500) + figure(620, 700, 1.0, "reiko", "neutral", "stand") + figure(1020, 700, 1.0, "yukari", "neutral", "stand", flip=True))
S[156] = lambda: (rect(0, 0, 820, 720, "#4A3024") + glow(640, 400, 340, "#FFD9A0", 0.45) + rect(820, 0, 460, 720, "#1A1E30") + figure(560, 700, 0.85, "sata", "smile", "stand", arms=[(40, 40, 200, 40)]) + figure(720, 700, 0.7, "reiko17", "sad", "stand", flip=True)
                  + figure(940, 700, 0.85, "kitami", "sly", "stand", arms=[(40, 40, 200, 40)]) + figure(1150, 700, 0.75, "yukari", "sad", "stand", flip=True))
S[158] = lambda: (rect(0, 0, 820, 720, "#4A3024") + glow(700, 380, 320, "#FFD9A0", 0.45) + rect(820, 0, 460, 720, "#1A1E30") + line(820, 0, 820, 720, 4, "#F4F6F6") + hands(820, 380, 0.9, min(1, tt() * 0.2)))

# ---------------- 23 Bình phẩm 9 ----------------
S[161] = lambda: (rect(0, 0, 1280, 720, "#6A5040") + rect(460, 560, 760, 30, "#5A3A24", 4) + "".join(g(book(0, 0, 1.5, False, c) + text(0, 4, t, 13, "#F4EAD6", bold=True), f"translate({x},470)") for x, c, t in [(600, "#5A2418", "Tắt đèn"), (840, "#5A5E6A", "Người trong bao"), (1080, "#D02A3A", "Strawberry Night")]))
S[163] = lambda: (rect(0, 0, 1280, 720, "#1E2236") + "".join(g(rect(-140, -120, 280, 240, c, 6) + body, f"translate({x},360)", 1 if tt() > i * 1.4 else 0.25) for i, (x, c, body) in enumerate([
                  (520, "#6A5040", figure(0, 110, 0.4, "reiko17", "worry", "stand")), (820, "#1E2236", g(live_house(True, 0.5), "translate(-128,-72) scale(0.2)")), (1120, "#141626", strawberry(0, 0, 0.9))])))
VG[163] = NOVORT
S[164] = lambda: (bg_split("#4A3024", "#1A1E30", None, 0.5) + glow(560, 400, 300, "#FFD9A0", 0.45) + figure(560, 700, 1.0, "reiko", "neutral", "stand") + figure(1080, 700, 1.0, "kitami", "sly", "stand", flip=True) + text(820, 300, "?", 120, "#F4F6F6", bold=True))

# ---------------- 24 Kết ----------------
S[166] = lambda: (sky(False, "#E8A86A") + circ(1100, 380, 90, "#F7D44A", 5) + buildings(560) + rect(0, 560, 1280, 40, "#8A8A96", 4) + figure(820, 560, 0.9, "reiko", "neutral", "stand"))
VG[166] = dict(stars=[(1100, 380, 90)], vortices=[(500, 140, 220, 1)])
S[168] = lambda: (rect(0, 0, 1280, 720, "#2A2E44") + "".join(g(rect(-95, -140, 190, 280, c, 6) + figure(0, 140, 0.6, w, e, "bust"), f"translate({x},360)", 1 if tt() > i * 1.2 else 0.25)
                  for i, (x, c, w, e) in enumerate([(530, "#2E6FC0", "reiko", "neutral"), (740, "#E8A050", "otsuka", "smile"), (950, "#5A4630", "gantetsu", "sly"), (1160, "#6A6A72", "yukari", "sad")])))
S[171] = lambda: (sky(False, "#F2C090") + buildings(560) + rect(0, 560, 1280, 160, "#8A8A96") + "".join(circ(x, 420, 10, "#F2D060", 0, max(0, 1 - tt() * 0.15)) for x in range(80, 1280, 200))
                  + text(820, 110, "Hẹn gặp lại", 56, "#2B2620", bold=True))
VG[171] = dict(vortices=[(500, 140, 220, 1)])
