from helpers import *
S = {}
VG = {}
STARS = [(1080, 110, 50), (220, 80, 14), (520, 60, 12), (800, 90, 12)]

# ---------------- 9 Tóm tắt 5 ----------------
S[66] = lambda: (village() + dinh_ext(1000, 440, 0.45) + figure(200 + tt() * 110, 700, 0.95, "chidau", "worry", "stand", arms=[(40, 40, 120, 60)]) + coins(290 + tt() * 110, 500, 2, 10))
S[67] = lambda: (dinh_int() + rect(200, 480, 880, 60, "#A33A2A", 4) + figure(520, 510, 1.0, "lytruong", "sly", "sit", arms=[(40, 40, 200, 100)]) + so_sach(820, 600, 0.8))
S[68] = lambda: (rect(0, 0, 1280, 720, "#3E3A36") + so_sach(440, 360, 1.5 + 0.02 * math.sin(tt() * 6), "Hợi")
                 + rect(820, 0, 460, 720, "#1E2230") + tombstone(1050, 600, "Hợi", 1.2) + "".join(circ(900 + i * 70, 150 + 20 * math.sin(i), 4, "#E8E4D8", 0) for i in range(5)))
S[71] = lambda: (rect(0, 0, 1280, 720, "#E9DCC0") + so_sach(640, 380, 1.8, "Hợi")
                 + g(rect(-50, -120, 100, 120, "#5A2E1E", 4) + rect(-70, 0, 140, 30, "#8C1E14", 4), f"translate(760,{250+max(0,80-tt()*120)})")
                 + (circ(760, 300, 50, "none", 6, 0.8, "#C0392B") if tt() > 0.7 else ""))
S[73] = lambda: (sky(True) + ground(480, "#1E2A1E", "#2A3A2A") + bamboo_row((90, 1190), 480, 320, "#1E3A2A")
                 + figure(420 + tt() * 40, 700, 0.95, "dan1", "sad", "stand", arms=[(40, 40, 160, 0)]) + figure(820 + tt() * 40, 700, 0.95, "con", "sad", "stand", arms=[(-40, 40, -160, 0)])
                 + cang(620 + tt() * 40, 470, 1.0) + lying_body(500 + tt() * 40, 450, "anhdau", "closed", 0.7, False))
VG[73] = dict(stars=STARS)
S[74] = lambda: (hut_int(False, 1050) + chong_bed(300, 520, 620) + lying_body(400, 500, "anhdau", "closed", 1.0, False) + figure(1080, 700, 0.9, "chidau", "cry", "sit", flip=True))

# ---------------- 10 Tóm tắt 6 ----------------
S[75] = lambda: (sky() + ground(480, "#7A9A5A", "#8AAA6A") + bamboo_row((80, 220, 1100, 1220), 500, 360) + fence(260, 1040, 560, 90)
                 + figure(500 + tt() * 50, 700, 0.9, "balao", "smile", "stand", nod=18, arms=[(40, 40, 150, 60)]) + bowl_rice(660 + tt() * 50, 470, 0.7))
S[76] = lambda: (hut_int(True) + fire(560, 600, 1.2) + noi(560, 520, 1.0) + figure(820, 700, 0.95, "chidau", "neutral", "sit", flip=True, arms=[(40, 40, 160, 40 + 30 * math.sin(tt() * 6))]))
S[77] = lambda: (bg_split("#6A5034", "#4A3624", None, 0.5) + figure(640, 760, 1.6, "anhdau", "worry", "bust", arms=[(80, 60, 150, -40 + 6 * math.sin(tt() * 20))])
                 + bowl(840, 450 + 4 * math.sin(tt() * 20), 1.2, "com"))
S[78] = lambda: (hut_int(True) + door(1000, 240, 200, 300, min(1, tt() * 0.9), "#5A3A24") + figure(1060, 700, 1.0, "caile", "angry", "stand", flip=True, arms=[(40, 40, 180, -40)])
                 + figure(880, 700, 1.0, "nguoinha", "angry", "stand", flip=True, arms=[(40, 40, 160, 80)]) + roi(1210, 330, -30) + rope(820, 520, 960, 560)
                 + chong_bed(120, 560, 420) + figure(330, 570, 0.8, "anhdau", "shock", "sit"))
S[80] = lambda: (hut_int(True) + chong_bed(300, 540, 600) + lying_body(400, 520, "anhdau", "closed", 1.0, False) + bowl(980, 650, 0.9, "com") + ell(1060, 680, 80, 14, "#FBF6EA", 0, 0.8))

# ---------------- 11 Tóm tắt 7 ----------------
S[81] = lambda: (hut_int(True) + figure(560, 700, 0.95, "chidau", "cry", "squat", arms=[(40, 40, 160, -20)], nod=-10) + figure(900, 700, 1.05, "caile", "angry", "stand", flip=True))
S[83] = lambda: (hut_int(True) + figure(470 - min(40, tt() * 60), 700, 0.95, "chidau", "shock", "stand", nod=-14) + figure(760, 700, 1.05, "caile", "angry", "stand", flip=True, arms=[(40, 40, 230, 40)])
                 + rope(860, 520, 980, 560) + chong_bed(950, 560, 300) + figure(1130, 570, 0.75, "anhdau", "shock", "sit", flip=True))
S[84] = lambda: (bg_rays(["#8C1E14", "#B5402E"], 640, 760) + figure(640, 760 - min(60, tt() * 40), 1.7, "chidau", "angry", "bust"))
S[86] = lambda: (hut_int(True) + door(1060, 240, 200, 300, 1, "#5A3A24") + figure(700, 700, 1.0, "chidau", "angry", "stand", arms=[(40, 40, 230, 20), (-40, 40, 180, 60)])
                 + g(figure(0, 0, 1.0, "caile", "shock", "stand"), f"translate({960+min(100,tt()*90)},{700-min(80,tt()*60)}) rotate({min(70,tt()*60)})"))
S[87] = lambda: (sky() + rect(0, 520, 1280, 200, "#8A7A66") + rect(0, 0, 640, 520, "#4A3624") + door(470, 220, 170, 300, 1, "#5A3A24")
                 + figure(420, 700, 1.0, "chidau", "angry", "stand", arms=[(40, 40, 240, -40)])
                 + g(figure(0, 0, 0.95, "nguoinha", "shock", "stand"), f"translate({720+min(220,tt()*180)},{640-60*math.sin(min(3.14,tt()*2))}) rotate({min(80,tt()*70)})"))
S[88] = lambda: (hut_int(True) + chong_bed(160, 560, 400) + figure(380, 570, 0.85, "anhdau", "worry", "sit", arms=[(40, 40, 200, -40)]) + figure(820, 700, 1.05, "chidau", "angry", "stand", flip=True))

# ---------------- 12 Bình phẩm 3 ----------------
S[90] = lambda: (rect(0, 0, 1280, 720, "#3E6A6B") + g(book(0, 0, 3.2, True), "translate(820,380)") + rect(640, 250, 360, 60, "#E9DCC0", 3) + text(820, 292, "Tức nước vỡ bờ", 34, "#8C1E14", bold=True))
S[91] = lambda: (dyke(min(1, 0.2 + tt() * 0.12)) + figure(900, 640, 0.75, "chidau", "worry", "stand"))
S[94] = lambda: (rect(0, 0, 1280, 720, "#2B2620") + ladder(500, 600, 3, 240, 160)
                 + "".join(label(620 + i * 170, 580 - i * 160, t, 34, ["#E9DCC0", "#E8B830", "#C0392B"][i], INK if i < 2 else "#F4EAD6") for i, t in enumerate(["cháu – ông", "tôi – ông", "bà – mày"]) if tt() > i * 1.5))
S[95] = lambda: (sky(False, "#7A8AA0") + ground(520, "#6A6A56", "#7A7A66") + dinh_ext(760, 420, 1.5) + figure(840, 700, 0.45, "chidau", "angry", "stand"))
S[97] = lambda: (bg_split("#E8851E", "#8C3B2E", None, 0.5) + circ(1000, 420, 120, "#F7D44A", 5) + poly([(0, 560), (1280, 520), (1280, 720), (0, 720)], "#3A2418")
                 + figure(820, 640, 1.0, "chidau", "sad", "stand"))
S[98] = lambda: (bg_split("#8C1E14", "#2B2620", None, 0.5) + figure(820 + 20 * math.sin(tt() * 2), 700, 1.0, "chiphe", "angry", "stand", nod=10 * math.sin(tt() * 2), arms=[(40, 40, 170, -40)])
                 + g(rect(-6, -90, 12, 90, "#C9C3B0", 3) + rect(-8, 0, 16, 40, "#5A3A24", 3), f"translate({990+20*math.sin(tt()*2)},380) rotate(20)"))
S[100] = lambda: (hut_int(True) + chong_bed(860, 560, 360) + figure(1060, 570, 0.8, "anhdau", "worry", "sit", flip=True)
                  + figure(760, 700, 1.05, "chidau", "neutral", "stand", arms=[(-40, 40, -200, 40)]))

# ---------------- 13 Tóm tắt 8 ----------------
S[102] = lambda: (sky() + poly([(0, 520), (1280, 470), (1280, 560), (0, 610)], "#8A6A3A") + rect(0, 560, 1280, 160, "#2A5C8A")
                  + "".join(figure(x + tt() * 50, 560 - (x - 300) * 0.04, 0.8, w, e, "stand", arms=a) for x, w, e, a in
                            [(330, "linh", "angry", [(40, 40, 120, -40)]), (560, "chidau", "sad", [(-40, 40, -10, 140), (40, 40, 10, 140)]), (790, "linh", "neutral", None)])
                  + rope(540, 450, 580, 450))
S[104] = lambda: (huyen_duong() + sap(420, 540, 440) + figure(640, 540, 0.85, "tuan", "sly", "sit", arms=[(40, 40, 120, -20 + 10 * math.sin(tt() * 2))]))
S[105] = lambda: (huyen_duong() + figure(420, 700, 1.0, "tuan", "shock", "stand") + figure(860, 700, 1.05, "chidau", "angry", "stand", flip=True, arms=[(40, 40, 240, -20)])
                  + "".join(circ(620 + i * 40, 420 + ((tt() * 120 + i * 30) % 260), 12, "#E8B830", 3) for i in range(5)))
S[107] = lambda: (village() + figure(300 + tt() * 70, 700, 0.9, "chidau", "sad", "stand", nod=12) + g(poly([(-60, 0), (60, 0), (50, 120), (-50, 120)], "#8A6A4A") + ell(0, 0, 60, 16, "#2A2018"), "translate(1060,560)"))

# ---------------- 14 Tóm tắt 9 ----------------
S[108] = lambda: (sky() + ground(480, "#9A8A76", "#AA9A86") + gate(900, 520, "TỈNH", 1.2) + figure(300 + tt() * 50, 700, 0.85, "chidau", "neutral", "stand", arms=[(40, 40, 120, -30)])
                  + line(260 + tt() * 50, 330, 420 + tt() * 50, 330, 8, "#8A5A34") + g(poly([(-40, 0), (40, 0), (30, 50), (-30, 50)], "#A27E2E"), f"translate({420+tt()*50},360)"))
S[109] = lambda: (bg_split("#B5823F", "#2A2218", None, 0.5) + rect(0, 0, 620, 720, "#8C3B2E", 0) + cradle(330, 420, 1.1)
                  + hut(980, 200, 0.6) + baby(980, 560, 1.0, cry=True))
S[110] = lambda: (dinh_tinh() + figure(640, 700, 1.05, "chidau", "sad", "stand", arms=[(40, 40, 120, 110), (-40, 40, -60, 120)]) + baby(720, 450, 0.8)
                  + "".join(circ(980 + 30 * math.sin(i + tt()), 200 + i * 60, 16, "#E8B830", 4) for i in range(4)))
S[112] = lambda: (dinh_tinh(True) + g(lamp(0, 0, 1.0, glow=True), "translate(640,500)") + figure(1180, 700, 1.0, "cuco", "sly", "stand", flip=True, op=0.35 + 0.15 * math.sin(tt())))

# ---------------- 15 Tóm tắt 10 ----------------
S[114] = lambda: (dinh_tinh() + sap(380, 480, 520) + figure(640, 480, 1.0, "cuco", "neutral", "sit", nod=4 * math.sin(tt())))
S[115] = lambda: (dinh_tinh(True) + g(lamp(0, 0, 0.9, glow=tt() < 1.0), "translate(300,520)") + door(840, 220, 200, 320, 0.15, "#3A2418")
                  + g(figure(0, 0, 1.0, "cuco", "sly", "stand", flip=True), f"translate({1200-tt()*40},700)", 0.75))
S[116] = lambda: (dinh_tinh(True) + door(380, 220, 200, 320, 1, "#3A2418") + figure(480 + tt() * 160, 700, 1.0, "chidau", "shock", "stand", arms=[(40, 40, 200, 20)], nod=-10))
S[117] = lambda: (night_black() + figure(640 + tt() * 40, 640, max(0.12, 0.6 - tt() * 0.05), "chidau", "shock", "stand"))
VG[117] = dict(vortices=[], stars=[])
S[118] = lambda: (night_black() + g(book(0, 0, 3.0, tt() < 3), "translate(640,380)") + figure(1000, 650, 0.3, "chidau", "sad", "stand", op=max(0, 1 - tt() * 0.15)))

# ---------------- 16 Bình phẩm 4 ----------------
S[121] = lambda: (bg_split("#6A5034", "#C9A06A", None, 0.5) + figure(860, 780, 1.6, "balao", "smile", "bust", arms=[(80, 60, 200, -60)]) + bowl_rice(1060, 430, 1.4))
S[123] = lambda: (rect(0, 0, 1280, 720, "#1E2440") + "".join(path(f"M-20 {y} C300 {y-60},700 {y+60},1300 {y}", w=70, col="#252A3E") for y in (120, 280, 440)) + fire(820, 560, 1.6 + 0.1 * math.sin(tt() * 3)))
S[125] = lambda: (hut_int(False) + fire(820, 620, 1.2) + figure(620, 700, 0.85, "balao", "smile", "sit") + figure(1020, 700, 0.85, "chidau", "smile", "sit", flip=True)
                  + figure(820, 700, 0.55, "caity", "smile", "sit") + bowl(820, 470, 0.7, "com"))

# ---------------- 17 Bình phẩm 5 ----------------
S[127] = lambda: (dinh_tinh(True) + g(lamp(0, 0, 1.6, glow=tt() < 2.5), "translate(820,470)"))
S[129] = lambda: (rect(0, 0, 1280, 720, "#1E2440") + "".join(g(lamp(0, 0, 0.9, glow=tt() < 1.8 + i * 2.6), f"translate({520+i*200},430)") + text(520 + i * 200, 560, t, 26, "#E9DCC0", bold=True)
                  for i, t in enumerate(["thuế thân", "bán con", "người chết", "sữa mẹ"])))
S[134] = lambda: (night_black() + nha_ngoi(520, 300, 0.6) + hut(900, 260, 0.75) + label(820, 110, "tắt đèn nhà ngói cũng như nhà tranh", 32, "#E9DCC0"))
VG[134] = dict(vortices=[], stars=[])
S[137] = lambda: (rect(0, 0, 1280, 720, "#2A2218") + rect(760, 100, 360, 260, "#1A2040", 6) + table(500, 520, 700) + g(book(0, 0, 1.6, True), "translate(820,470)")
                  + g(line(0, 0, 0, -180, 12, "#8A5A34") + poly([(-10, 0), (10, 0), (0, 40)], INK), f"translate({960+10*math.sin(tt()*3)},420) rotate(25)"))

# ---------------- 18 Bình phẩm 6 ----------------
S[141] = lambda: (rect(0, 0, 1280, 720, "#3E3A36") + "".join(g(rect(-150, -220, 300, 400, c, 6) + figure(0, 180, 0.85, w, e, "bust"), f"translate({x},360)", 1 if tt() > i * 1.6 else 0)
                  for i, (x, c, w, e) in enumerate([(560, "#4E5A3A", "lao", "cry"), (840, "#2B2620", "chiphe", "angry"), (1120, "#8C3B2E", "chidau", "neutral")])))
S[142] = lambda: (bg_split("#C9A06A", "#8C3B2E", None, 0.5) + figure(1080, 700, 0.85, "anhdau", "worry", "sit", flip=True)
                  + figure(800, 700, 1.1, "chidau", "neutral", "stand", arms=[(40, 40, 120, 110), (-40, 40, -60, 120)]) + baby(880, 440, 0.8))
S[145] = lambda: (sky() + poly([(0, 420), (1280, 400), (1280, 720), (0, 720)], "#D9A520")
                  + "".join(path(f"M{x} 720 C{x+20} 600,{x+50+15*math.sin(tt()*2+x)} 500,{x+70+20*math.sin(tt()*2+x)} 410", w=12, col=c) for x, c in zip(range(-100, 1400, 60), ["#E8B830", "#C99020", "#F0CC50"] * 30))
                  + figure(820, 740, 1.2, "chidau", "neutral", "bust"))

# ---------------- 19 Bình phẩm 7 ----------------
S[147] = lambda: (rect(0, 0, 1280, 720, "#2F2A3A") + ladder(440, 640, 6, 150, 100)
                  + "".join(figure(500 + i * 105, 640 - i * 100, 0.38, w, "sly", "stand") for i, w in enumerate(["nguoinha", "caile", "lytruong", "nghique", "tuan", "cuco"]) if tt() > i * 1.4))
S[152] = lambda: (rect(0, 0, 1280, 720, "#3A3026") + ladder(620, 300, 4, 140, 70) + figure(820, 720, 1.0, "chidau", "worry", "stand", nod=20))
S[155] = lambda: (rect(0, 0, 1280, 720, "#E9DCC0") + g(poly([(-30, 0), (30, 0), (14, 300), (0, 340), (-14, 300)], "#2B2620") + rect(-34, -260, 68, 260, "#8A5A34", 4), f"translate(820,140) rotate({-20+5*math.sin(tt())})")
                  + path(f"M780 520 C{820+40*math.sin(tt())} 600, 900 580, 1000 650", w=14, col=INK))

# ---------------- 20 Bình phẩm 8 ----------------
S[157] = lambda: (dinh_ext(760, 420, 0.8) + ground(560, "#8A7A66", "#9A8A76") + drum(1100, 520, 0.4) + figure(780, 700, 0.95, "namcao", "neutral", "stand", arms=[(40, 40, 140, 80)])
                  + rect(880, 430, 70, 90, "#F4EAD6", 3))
S[160] = lambda: (rect(0, 0, 1280, 720, "#B5823F") + "".join(g(figure(0, 0, 0.7, w, e, "bust") + label(0, -330, t, 30), f"translate({x},700)") for x, w, e, t in
                  [(560, "caile", "angry", "hách dịch"), (840, "banghi", "sly", "chi li"), (1120, "chidau", "worry", "van vỉ → đanh")]))
S[163] = lambda: (rect(0, 0, 1280, 720, "#2A2218") + g(lamp(0, 0, 0.9, True), "translate(560,500)") + figure(860, 720, 1.3, "giao", "neutral", "bust") + g(book(0, 0, 1.4, True), "translate(860,560)"))

# ---------------- 21 Bình phẩm 9 ----------------
S[166] = lambda: (rect(0, 0, 1280, 720, "#3E6A6B") + g(book(0, 0, 2.0, False, "#8C3B2E") + text(0, 0, "Ngữ văn", 16, "#F4EAD6", bold=True), "translate(560,300)")
                  + g(circ(0, 0, 90, "#2B2620") + "".join(circ(50 * math.cos(a + tt()), 50 * math.sin(a + tt()), 20, "#5A5A5A", 3) for a in (0, 2.1, 4.2)), "translate(560,560)")
                  + figure(980, 760, 1.2, "chidau", "neutral", "bust"))
S[168] = lambda: (rect(0, 0, 1280, 720, "#E9DCC0") + so_sach(820, 280, 2.2) + "".join(figure(560 + i * 130, 700, 0.42, w, "worry", "stand") for i, w in enumerate(["dan1", "chidau", "anhdau", "caity", "dan2"]))
                  + text(1180, 200 + 10 * math.sin(tt() * 3), "?", 120, "#8C1E14", bold=True))
S[172] = lambda: (rect(0, 0, 1280, 720, "#3A3026") + rect(1000, 0, 280, 720, "#2A221A", 6) + figure(880, 720, 1.0, "chidau", "angry", "stand") + drum(560, 420, 0.5))

# ---------------- 22 Kết ----------------
S[175] = lambda: (rect(0, 0, 1280, 720, "#2A2218") + table(480, 520, 700) + g(lamp(0, 0, 1.5, True), "translate(820,500)") + g(book(0, 0, 1.2, True), "translate(1060,490)"))
S[177] = lambda: (rect(0, 0, 1280, 720, "#2B2620") + "".join(g(rect(-140, -120, 280, 240, c, 6) + body, f"translate({x},360)", 1 if tt() > i * 1.2 else 0.25) for i, (x, c, body) in enumerate([
                  (520, "#C99A63", figure(0, 110, 0.4, "caity", "cry", "stand") + puppies(80, 80, 0.3)),
                  (820, "#6A5034", bowl(0, 40, 1.0, "com")),
                  (1120, "#1A2040", figure(0, 110, 0.25, "chidau", "shock", "stand"))])))
S[179] = lambda: (sky(False, "#E8A86A") + circ(1100, 380, 90, "#F7D44A", 5) + ground(470, "#8AAA6A", "#9ABA7A") + bamboo_row((80, 220), 480, 340)
                  + figure(500 + tt() * 40, 700, 0.95, "chidau", "neutral", "stand") + text(640, 110, "Hẹn gặp lại", 56, "#2B2620", bold=True))
VG[179] = dict(vortices=[(400, 140, 220, 1)], stars=[(1100, 380, 90)])
