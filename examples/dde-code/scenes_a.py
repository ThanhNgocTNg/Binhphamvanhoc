from helpers import *
S = {}
VG = {}
NOVORT = dict(vortices=[])

# ---------------- 1 Hook ----------------
S[1] = lambda: (pond(None, True) + tape(500, 0, 1280) + ell(170, 470, 130, 70, "#3E6A3A", 4) + tarp(180, 520, 0.7))
S[2] = lambda: (pond() + tape(520) + "".join(figure(x, 700, 0.85, w, {"yuda": "worry", "ishikura": "sad", "ioka": "suspect", "kikuta": "stern"}[w], "stand", nod=4 * math.sin(tt() + x), arms=[(40, 40, 90, 150)]) for x, w in [(260, "yuda"), (420, "ishikura"), (900, "ioka"), (1080, "kikuta")]))
S[3] = lambda: (pond() + tape(520) + tarp(220, 560, 0.6) + figure(760, 700, 1.05, "reiko", "worry", "stand", flip=(tt() > 4.5), nod=8 * math.sin(tt() * 0.6)))
S[5] = lambda: (pond(True) + "".join(g(tarp(0, 0, 0.35), f"translate({x},{y})", 0.4) for x, y in [(450, 640), (700, 610), (880, 660)]) + screen(700, 60, 500, 140, 0, "Strawberry Night"))
VG[5] = dict(stars=[], vortices=[(300, 120, 200, 1)])
S[6] = lambda: (rect(0, 0, 1280, 720, "#1E2236") + "".join(g(ell(0, 0, 70, 30, "#E8E4D8", 4) + circ(0, 0, 18, "#141418", 0), f"translate({x},360)", 0.8 + 0.2 * math.sin(tt() * 3)) for x in (520, 760))
                + g(figure(0, 0, 0.35, "reiko", "focus", "stand"), "translate(1120,700)"))

# ---------------- 2 Giới thiệu ----------------
S[7] = lambda: tokyo_night()
VG[7] = dict(vortices=[(400, 120, 200, 1), (950, 140, 220, -1)])
S[9] = lambda: (office() + desk(380, 500, 520) + g(book(0, 0, 1.4, True), "translate(560,470)") + rect(760, 400, 120, 90, "#F4EADC", 4) + text(820, 450, "manga", 20, INK, bold=True)
                + g(line(0, 0, 0, -200, 12, "#8A5A34") + poly([(-10, 0), (10, 0), (0, 40)], INK), f"translate({1000+10*math.sin(tt()*3)},480) rotate(25)") + label(640, 150, "Honda Tetsuya · 1969", 40))
S[11] = lambda: (bg_split("#1E2236", "#7A1A24", None, 0.5) + glow(640, 360, 360, "#FF3355", 0.25) + g(rect(-160, -230, 320, 460, "#141418", 6) + strawberry(0, -40, 1.1) + text(0, 150, "STRAWBERRY", 30, "#F4EADC", bold=True) + text(0, 190, "NIGHT · 2006", 26, "#F4EADC", bold=True),
                 f"translate(640,360) rotate({3*math.sin(tt())})"))
S[12] = lambda: (rect(0, 0, 1280, 720, "#3A3E58") + "".join(g(book(0, 0, 1.3, False, c), f"translate({640},{600-i*70})") for i, c in enumerate(["#D02A3A", "#2E6FC0", "#3E8A3A", "#C9962E", "#6A3A8A"]))
                 + label(640, 120, "hơn 1.000.000 bản", 40) + rect(900, 280, 260, 170, "#2A2A30", 6) + rect(916, 296, 228, 138, "#6AB0E0", 0) + g(face(0, 0, 0.3, "reiko", "calm"), "translate(1030,370)"))

# ---------------- 3 Cảnh báo ----------------
S[14] = lambda: (rect(0, 0, 1280, 720, "#1E2236") + poly([(640, 120), (900, 560), (380, 560)], "#F2D020") + text(640, 470, "!", 200, INK, bold=True)
                 + label(640, 640, "bạo lực · xâm hại tình dục", 36, "#E9DCC0"))
S[17] = lambda: (rect(0, 0, 1280, 720, "#5A1820") + glow(640, 300, 520, "#FF3355", 0.3) + rect(240, 200, 800, 200, "#141418", 6) + text(640, 330, "SPOILER", 110, "#F2D020", bold=True)
                 + g(book(0, 0, 1.4, False, "#141418"), "translate(420,560)") + label(860, 560, "lưu video lại", 36))

# ---------------- 4 Tóm tắt 1 ----------------
S[19] = lambda: (sky() + rect(560, 80, 520, 480, "#3A4458", 6) + "".join(rect(600 + i * 90, 120 + j * 70, 50, 40, "#F2D060" if (i * 3 + j) % 4 == 0 else "#2A3448", 0) for i in range(5) for j in range(6)) + glow(820, 300, 320, "#F2D060", 0.12)
                 + rect(0, 560, 1280, 160, "#8A8A86") + figure(380, 700, 1.1, "reiko", "stern", "stand") + badge(500, 380, 0.4))
S[21] = lambda: (office() + desk(180, 520, 920) + "".join(figure(x, 540, 0.75, w, {"kikuta": "focus", "ishikura": "tired", "yuda": "think", "otsuka": "focus"}[w], "sit", nod=5 * math.sin(tt() + x)) for x, w in [(300, "kikuta"), (520, "ishikura"), (760, "yuda"), (980, "otsuka")])
                 + figure(1160, 700, 0.95, "reiko", "stern", "stand", flip=True))
S[23] = lambda: (office() + figure(400, 720, 1.1, "kikuta", "calm", "stand", flip=False) + figure(880, 720, 1.05, "otsuka", "smile", "stand", flip=True, arms=[(40, 40, 130, 20)])
                 + g(face(0, 0, 0.3, "reiko", "neutral"), "translate(640,200)", 0.0))
S[25] = lambda: (bg_rays(["#1E2C46", "#2C4066"], 640, 760) + glow(640, 330, 300, "#FFD9A0", 0.35) + figure(640, 790, 1.6, "reiko", "shock" if tt() > 2 else "think", "bust")
                 + "".join(line(640, 120, 640 + 200 * math.cos(a), 120 + 200 * math.sin(a), 6, "#F2D060") for a in [i * 0.785 for i in range(8)] if tt() > 2))

# ---------------- 5 Bình phẩm 1 ----------------
S[27] = lambda: (rect(0, 0, 1280, 720, "#1E2236") + glow(830, 260, 220, "#FFD9A0", 0.4) + badge(830, 260, 1.2) + label(830, 520, "TIỂU THUYẾT CẢNH SÁT", 28, "#E9DCC0"))
# Các tổ tranh cãi trước bảng: Kikuta ôm tập hồ sơ, Gantetsu chỉ tay cãi lại, Yuda chống nạnh (không giơ tay thẳng)
S[29] = lambda: (office() + board(520, 100, 560, 300)
    + figure(600, 720, 0.8, "kikuta", "angry", "stand", arms=[(30, 40, 80, 110, "fist"), (-20, 40, 60, 120, "fist")]) + rect(620, 560, 70, 90, "#C8B48A", 4) + line(628, 580, 680, 580, 3) + line(628, 600, 670, 600, 3)
    + figure(860, 720, 0.8, "gantetsu", "angry", "stand", flip=True, arms=[(40, 40, 170, 30, "point")])
    + figure(1080, 720, 0.8, "yuda", "suspect", "stand", flip=True, arms=[(30, 40, 70, 130, "fist"), (-30, 40, -60, 130, "fist")]))
S[30] = lambda: (rect(0, 0, 1280, 720, "#262E3E") + rect(560, 80, 160, 520, "#4A5468", 5) + glow(640, 520, 200, "#FFE0A0", 0.35) + rect(574, 520 - min(380, tt() * 120), 132, 140, "#E8C45A", 4) + label(640, 660, "tinh hoa", 30)
                 + stairs_pair(780, 600, 6, 110, 80) + label(1060, 660, "đi lên từ cơ sở", 30))
S[31] = lambda: (rect(0, 0, 1280, 720, "#262E3E") + cone(1000, 0, 80, 500, 700, "#FFE0A0", 0.18) + stairs_pair(460, 640, 7, 130, 80) + figure(560 + min(5, int(tt() * 0.8)) * 104, 640 - min(5, int(tt() * 0.8)) * 80, 0.55, "reiko", "stern", "stand")
                 + figure(1180, 700, 0.6, "kitami", "sly", "stand", flip=True) + figure(1080, 700, 0.6, "gantetsu", "sly", "stand", flip=True))
S[32] = lambda: card(["Hãy nhớ", "chi tiết này!"], "#1E2236", "#2E6FC0", 62)

# ---------------- 6 Tóm tắt 2 ----------------
S[33] = lambda: (pond() + tape(520) + label(980, 120, "Công viên Mizumoto · Katsushika", 30) + tarp(300, 560, 0.7) + figure(walk(600, 30), 700, 0.9, "reiko", "worry", "stand"))
S[35] = lambda: (pond() + tape(520) + figure(420, 720, 1.05, "kokuoku", "think", "stand", arms=[(40, 40, 150, 80)]) + rect(520, 470, 90, 120, "#F4EADC", 4) + figure(860, 720, 1.05, "reiko", "worry", "stand", flip=True))
S[37] = lambda: (rect(0, 0, 1280, 720, "#2A3244") + glow(820, 400, 360, "#5A7AA0", 0.3) + figure(300, 800, 1.3, "reiko", "worry", "bust") + rect(620, 160, 160, 100, BLUE, 5)
                 + path(f"M700 280 L700 {360+min(160,tt()*50)}", w=10, col="#C0392B") + rect(560, 520, 520, 140, "#2A5C8A", 5) + text(820, 610, "hồ", 40, "#F4EADC", bold=True))
S[40] = lambda: (pond(True) + "".join(g(tarp(0, 0, 0.35), f"translate({x},{y})", 0.25 + 0.15 * math.sin(tt() + x)) for x, y in [(420, 640), (620, 610), (820, 650), (960, 600)]))
VG[40] = NOVORT

# ---------------- 7 Tóm tắt 3 ----------------
S[41] = lambda: (pond() + tape(520) + g(circ(0, 0, 30, "#2A2A30", 4) + rect(-10, -60, 20, 40, "#2A2A30", 3), f"translate(640,{600+10*math.sin(tt()*2)})") + tarp(min(1000, 700 + tt() * 50), 560, 0.6)
                 + figure(1100, 700, 0.9, "yuda", "shock", "stand", flip=True))
S[43] = lambda: (office() + board(700, 110, 480, 260, True) + "".join(figure(x, 720, 0.7, w, {"ishikura": "calm", "yuda": "smile", "kikuta": "stern", "otsuka": "focus", "kitami": "suspect"}[w], "stand") for x, w in [(120, "ishikura"), (260, "yuda"), (400, "kikuta"), (540, "otsuka"), (680, "kitami")]) + label(400, 120, "BAN CHUYÊN ÁN", 40))
S[45] = lambda: (bar_room() + figure(640, 780, 1.5, "gantetsu", "sly", "bust") + "".join(circ(900 + 20 * i, 300 - ((tt() * 30 + i * 30) % 120), 14 + 4 * i, "#C8C4BC", 0, 0.5) for i in range(3)))
