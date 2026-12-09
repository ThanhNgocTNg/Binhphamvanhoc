from helpers import *
S = {}
VG = {}
NOVORT = dict(vortices=[])

# ---------------- 8 Bình phẩm 2 ----------------
S[46] = lambda: (rect(0, 0, 820, 720, "#4A3024") + glow(640, 320, 320, "#FFD9A0", 0.45) + rect(820, 0, 460, 720, "#1A1E30") + figure(640, 790, 1.2, "reiko", "neutral", "bust") + text(640, 140, "?", 110, "#F2D060", bold=True)
                 + figure(1060, 790, 1.2, "gantetsu", "sly", "bust", flip=True) + money(1060, 640, 0.6))
S[48] = lambda: (rect(0, 0, 1280, 720, "#5A6070") + figure(walk(480, 80), 700, 0.9, "reiko", "angry", "stand", nod=-10) + figure(1080, 700, 0.95, "gantetsu", "sly", "stand", flip=True, arms=[(40, 40, 160, 40)])
                 + path(f"M900 520 Q1000 {420+30*math.sin(tt()*2)} 1280 480", w=5, col="#C9A06A"))
S[51] = lambda: (rect(0, 0, 1280, 720, "#141626") + ell(840, 380, 300, 200, "#1E2236", 0) + "".join(g(ell(0, 0, 50, 22, "#E8E4D8", 3) + circ(0, 0, 12, "#141418", 0), f"translate({x},{y})", 0.6 + 0.4 * abs(math.sin(tt() + x)))
                 for x, y in [(500, 150), (1180, 200), (560, 620), (1150, 600), (820, 100)]))
VG[51] = NOVORT

# ---------------- 9 Tóm tắt 4 ----------------
S[53] = lambda: (office() + desk(140, 540, 600) + "".join(figure(x, 560, 0.7, w, "worry", "sit") for x, w in [(220, "kikuta"), (400, "otsuka"), (580, "yuda")]) + rect(760, 150, 440, 140, "#F4F2EE", 5)
                 + text(980, 225, "STRAWBERRY NIGHT ?", 26, "#D02A3A", bold=True) + figure(1000, 720, 0.95, "reiko", "worry", "stand", flip=True))
S[56] = lambda: (rect(0, 0, 1280, 720, "#141626") + screen(240, 110, 800, 460, 8, "Strawberry Night") + strawberry(1110, 560, 0.8))
VG[56] = NOVORT
S[58] = lambda: (rect(0, 0, 1280, 720, "#1E2236") + ell(640, 600, 420, 80, "#2A2E44", 0) + "".join(g(figure(0, 0, 0.5, "dan1", "neutral", "sit"), f"translate({640+380*math.cos(a)},{560+60*math.sin(a)})", 0.45) for a in [i * 0.785 + 0.4 for i in range(8)])
                 + rect(610, 480, 60, 80, "#3A3E58", 4) + circ(640, 120, 50, "#F2E2A0", 0, 0.25 + 0.1 * math.sin(tt() * 3)))
VG[58] = NOVORT
S[59] = lambda: (pond(True) + "".join(g(tarp(0, 0, 0.3), f"translate({x},{y})", 0.35) for x, y in [(380, 650), (540, 610), (700, 660), (860, 620), (1000, 650)]) + text(1100, 300, "?", 120, "#F2D060", bold=True))
VG[59] = NOVORT

# ---------------- 10 Tóm tắt 5 ----------------
S[60] = lambda: (office() + figure(480, 720, 1.05, "otsuka", "smile", "stand", arms=[(40, 40, 200, 60)]) + figure(820, 720, 1.05, "kitami", "neutral", "stand", flip=True, arms=[(40, 40, 200, 60)]))
S[61] = lambda: (alley() + figure(560, 700, 1.0, "otsuka", "neutral", "stand", arms=[(40, 40, 170, 40)]) + figure(820, 700, 0.95, "dan1", "worry", "stand", flip=True, arms=[(40, 40, 170, 40)])
                 + rect(690, 340, 70, 50, "#C9A06A", 3) + g(figure(0, 0, 0.5, "kitami", "neutral", "stand"), "translate(1180,620)", 0.5))
VG[61] = NOVORT
S[63] = lambda: (alley() + figure(640, 790, 1.6, "otsuka", "angry", "bust", nod=-4 * math.sin(tt())))
VG[63] = NOVORT

# ---------------- 11 Tóm tắt 6 ----------------
S[65] = lambda: (sky(True) + buildings(560) + rect(300, 220, 680, 340, "#3A3E58", 6) + text(640, 290, "LIVE HOUSE", 46, "#6A6E88", bold=True) + rect(580, 400, 120, 160, "#141626", 4)
                 + rect(0, 560, 1280, 160, "#2A2A36") + figure(walk(200, 60), 700, 0.85, "otsuka", "neutral", "stand", arms=[(40, 40, 110, -40)]) + phone(walk(310, 60), 410, 0.4))
S[68] = lambda: (live_house(True) + (circ(700, 360, 80 + 30 * math.sin(tt() * 20), "#F8EEB0", 0, 0.6) if 1.5 < tt() < 1.8 else "") + rect(640, min(600, 360 + tt() * 80), 70, 50, "#C9A06A", 3))
VG[68] = NOVORT
S[70] = lambda: (live_house(True, min(0.6, 0.1 + tt() * 0.05)) + "".join(line(820 - i * 90, 650, 860 - i * 90, 650, 6, "#8A8EA8") for i in range(3)))
VG[70] = NOVORT
S[72] = lambda: (office(False) + figure(640, 700, 1.0, "reiko", "cry", "squat", nod=14) + figure(1000, 720, 1.0, "kikuta", "sad", "stand", flip=True))

# ---------------- 12 Bình phẩm 3 ----------------
S[74] = lambda: (rect(0, 0, 820, 720, "#4A2A22") + glow(500, 360, 360, "#FF6A3A", 0.25) + rect(820, 0, 460, 720, "#2A2E44") + path("M820 0 L780 200 L860 360 L790 520 L820 720", w=10, col=INK)
                 + figure(620, 700, 0.6, "reiko", "angry", "stand", nod=-10) + flower(1050, 420, 1.2))
S[77] = lambda: (live_house(True, 0.5) + "".join(line(1000 - i * 110, 640, 1060 - i * 110, 640, 8, "#E8E4D8") for i in range(3)))
VG[77] = NOVORT
S[79] = lambda: (live_house(True, min(1, 0.2 + tt() * 0.15)) + poly([(900, 520), (960, 500), (990, 530), (940, 560)], "#E4BC94"))
VG[79] = NOVORT
S[80] = lambda: (rect(0, 0, 1280, 720, "#2A2E44") + rect(500, 460, 640, 40, "#5A4A3A", 4) + badge(700, 400, 0.8) + flower(940, 320, 1.0))

# ---------------- 13 Tóm tắt 7 ----------------
S[82] = lambda: (live_house(False, 0.3) + figure(640, 700, 1.0, "reiko", "sad", "stand"))
VG[82] = NOVORT
S[84] = lambda: (rect(0, 0, 1280, 720, "#4A4048") + rect(0, 520, 1280, 200, "#3A3238") + glow(640, 360, 520, "#E8D8C0", 0.25)
                 + figure(520, 700, 0.85, "reiko17", "cry", "squat") + figure(760, 700, 1.0, "sata", "sad", "stand", flip=True, arms=[(40, 40, 180, 60)]))
S[86] = lambda: (court() + figure(540, 640, 0.85, "reiko17", "worry", "stand") + rect(440, 470, 200, 100, "#7A5A40", 5) + figure(1000, 700, 1.0, "hieutruong", "sly", "stand", flip=True, arms=[(40, 40, 220, -40)])
                 + figure(230, 520, 0.6, "sata", "neutral", "sit"))
S[87] = lambda: (rect(0, 0, 1280, 720, "#5A5060") + desk(380, 480, 520) + g(poly([(-90, 0), (-70, -70), (80, -76), (100, 0)], "#2A3A5E") + poly([(-110, 0), (120, 0), (100, 18), (-100, 18)], "#141418"), "translate(640,470)")
                 + flower(500, 330, 0.8) + figure(1020, 720, 1.0, "reiko17", "angry", "stand", flip=True, arms=[(40, 40, 60, 140)]))
