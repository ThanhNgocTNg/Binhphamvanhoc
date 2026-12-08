from helpers import *
S = {}
VG = {}
def walk(x0, v=60): return x0 + tt() * v

# ---------------- 6 Tóm tắt 3 ----------------
S[43] = lambda: (sky(False, "#C9A878") + "".join(rect(x, 200, 40, 360, "#E9DCC0", 4) for x in (520, 680, 840, 1000)) + poly([(480, 200), (760, 110), (1080, 200)], "#E9DCC0")
                 + rect(460, 560, 640, 40, "#C9B48A", 4) + figure(360, 700, 1.0, "belikov", "smile", "stand", arms=[(40, 40, 120, 100)]) + g(book(0, 0, 1.2, False, "#2B2620") + text(0, 4, "ΑΒΓ", 18, "#F4EAD6", bold=True), "translate(480,470)"))
S[47] = lambda: (room("#6A5A4A") + table(300, 540, 720) + rect(520, 300, 300, 220, "#F4EADC", 4) + text(670, 380, "THÔNG TƯ", 30, INK, bold=True) + text(670, 450, "CẤM", 60, "#8C1E14", bold=True)
                 + g(rect(-40, -100, 80, 100, "#5A2E1E", 4) + rect(-60, 0, 120, 26, "#8C1E14", 4), f"translate(900,{380+max(0,60-tt()*90)})") + figure(1100, 700, 0.9, "belikov", "smile", "stand", flip=True, nod=6 * math.sin(tt() * 2)))
S[49] = lambda: (street() + label(260, 220, "CLB KỊCH", 34) + label(560, 240, "PHÒNG ĐỌC SÁCH", 30) + figure(900, 700, 1.0, "belikov", "worry", "stand", nod=12 * math.sin(tt() * 3)) + umbrella(1000, 610, 0.85))
S[50] = lambda: (rect(0, 0, 1280, 720, "#3A3640") + figure(380, 780, 1.4, "belikov", "worry", "bust") + speech(840, 330 + 6 * math.sin(tt() * 4), "Nhỡ lại xảy ra chuyện gì thì sao?", 34, 820))

# ---------------- 7 Tóm tắt 4 ----------------
S[52] = lambda: (room("#5A6A5A") + rect(160, 470, 960, 50, "#5A3A24", 5) + "".join(figure(x, 520, 0.6, w, e, "sit", nod=6 * math.sin(tt() + x)) for x, w, e in [(300, "kovalenko", "closed"), (480, "hieutruong", "worry"), (800, "giao", "closed"), (980, "dan1", "worry")])
                 + figure(640, 520, 0.7, "belikov", "neutral", "sit") + watch(1150, 150, 0.6, False))
S[54] = lambda: (room("#8A6A5A", lamp_on=True) + figure(420, 620, 0.85, "belikov", "neutral", "sit") + figure(860, 620, 0.85, "giao", "worry", "sit", flip=True) + watch(640, 180, 0.9, False) + rect(560, 520, 160, 26, "#5A3A24", 4))
S[55] = lambda: (room("#5A5A6A") + "".join(figure(x, 700, 0.8, w, "worry", "stand", arms=[(40, 40, 110, 40)], nod=-6) + g(book(0, 0, 1.0, False), f"translate({x+50},440)") for x, w in [(260, "giao"), (480, "kovalenko"), (700, "dan1"), (920, "hieutruong")])
                 + g(figure(0, 0, 1.0, "belikov", "neutral", "stand"), "translate(1160,700)", 0.6))
S[57] = lambda: (street(curtain=True) + rect(520, 520, 240, 120, "#5A2E1E", 4) + text(640, 590, "sân khấu đóng", 22, "#F4EADC", bold=True) + rect(860, 600, 160, 50, "#2B5A3A", 4) + text(940, 632, "bài úp", 20, "#F4EADC", bold=True))
S[60] = lambda: (rect(0, 0, 1280, 720, "#3A3640") + "".join(g(rect(-90, -90, 180, 180, "#E9DCC0", 5) + text(0, 70, t, 22, INK, bold=True) + (line(-70, -70, 70, 70, 10, "#8C1E14") + line(70, -70, -70, 70, 10, "#8C1E14") if tt() > i * 0.9 else ""), f"translate({200+(i%6)*175},{250+(i//6)*240})")
                 for i, t in enumerate(["nói to", "gửi thư", "làm quen", "đọc sách", "giúp nghèo", "dạy chữ"])))

# ---------------- 8 Tóm tắt 5 ----------------
S[61] = lambda: (box_room() + rect(460, 360, 360, 140, "#E9DCC0", 5) + path("M440 200 Q640 140 840 200 L840 500 L440 500 Z", fill="#C9B48A", w=5, op=0.75)
                 + g(ell(0, 0, 160, 50, "#7A6A8A") + ell(0, 0, 160, 50, "none", 5), f"translate(640,{410+3*math.sin(tt()*20)})"))
S[64] = lambda: (box_room() + g(door(0, 0, 160, 260, 0.08 + 0.06 * math.sin(tt() * 5), "#5A3A24"), "translate(180,300)") + rect(950, 300, 120, 260, "#6A3A2A", 5) + circ(1010, 470, 30, "#E8851E", 3)
                 + rect(420, 220, 160, 120, "#1E2440", 5) + line(500, 220, 500, 340, 4) + line(420, 280, 580, 280, 4))
S[65] = lambda: (box_room() + g(door(0, 0, 220, 360, 1, "#5A3A24"), "translate(860,240)") + figure(960, 700, 1.0, "afanasy", "sad", "stand", arms=[(-40, 40, 60, 90), (40, 40, -60, 90)], nod=6 * math.sin(tt())))
S[66] = lambda: (box_room() + g(figure(0, 0, 1.5, "dan1", "sly", "stand", arms=[(40, 40, 200, -60)]), f"translate({1000-tt()*20},740)", 0.35)
                 + g(ell(0, 0, 170, 54, "#7A6A8A") + ell(0, 0, 170, 54, "none", 5), f"translate(560,{430+4*math.sin(tt()*24)})"))
S[67] = lambda: (school() + figure(walk(200, 60), 700, 0.95, "belikov", "worry", "stand", nod=10) + umbrella(walk(310, 60), 610, 0.8))

# ---------------- 9 Bình phẩm 2 ----------------
S[68] = lambda: (rect(0, 0, 1280, 720, "#E9DCC0") + g(figure(0, 0, 3.0, "belikov", "neutral", "stand"), "translate(860,1500)", 0.18) + figure(860, 700, 0.5, "belikov", "neutral", "stand")
                 + text(860, 120, "Vì sao cả thị trấn sợ?", 44, INK, bold=True))
S[72] = lambda: (street() + "".join(figure(x, 700, 0.75, w, "worry", "stand") + sack(x, 712, 190, min(380, max(0, tt() * 90 - i * 60)), 0.85) for i, (x, w) in enumerate([(540, "giao"), (760, "bagiaonga"), (980, "dan1"), (1180, "dan2")])))
S[75] = lambda: (rect(0, 0, 1280, 720, "#5A5E6A") + "".join(g(sack(0, 0, 70, 130, 0.9) + circ(0, -150, 22, "#E6D6C2", 3), f"translate({460+(i%10)*80},{300+(i//10)*140+4*math.sin(tt()*3+i)})") for i in range(30)))
S[76] = lambda: (rect(0, 0, 1280, 720, "#3A3640") + rect(760, 80, 180, 80, "#E9DCC0", 4) + text(850, 132, "lệnh", 30, INK, bold=True)
                 + "".join(g(face(0, 0, 0.25, "dan1", "neutral", nod=12 * abs(math.sin(tt() * 2 + i))), f"translate({480+(i%8)*95},{360+(i//8)*120})") for i in range(24)))

# ---------------- 10 Tóm tắt 6 ----------------
S[78] = lambda: (school() + figure(880, 720, 1.2, "kovalenko", "smile", "stand", arms=[(40, 40, 170, 60)]) + "".join(path(f"M{850+i*30} 340 l10 18 l10 -18", w=4, col="#C0392B") for i in range(3)))
S[80] = lambda: (bg_split("#F2C230", "#E8851E", None, 0.5) + figure(640, 790, 1.5, "varenka", "smile", "bust", nod=6 * math.sin(tt() * 2))
                 + "".join(text(900 + 60 * i, 200 - ((tt() * 40 + i * 60) % 160), "♪", 50, INK, bold=True) for i in range(3)))
S[82] = lambda: (street() + "".join(sunflower(x, 520, 0.8) for x in range(80, min(1280, int(80 + tt() * 160)), 150))
                 + figure(walk(300, 60), 700, 1.0, "varenka", "smile", "stand") + figure(walk(140, 60), 700, 1.1, "kovalenko", "smile", "stand"))

# ---------------- 11 Tóm tắt 7 ----------------
S[83] = lambda: (room("#8A5A4A", lamp_on=True) + rect(200, 500, 880, 40, "#E9DCC0", 4) + figure(520, 520, 0.8, "belikov", "worry", "sit") + figure(740, 520, 0.8, "varenka", "smile", "sit", flip=True)
                 + figure(980, 700, 0.75, "bagiaonga", "sly", "stand", flip=True, nod=8 * math.sin(tt() * 3)) + figure(1120, 700, 0.75, "mavra", "smile", "stand", flip=True) + text(1050, 230, "...", 60, INK, bold=True))
S[85] = lambda: (birch_road() + frame_pic(1080, 160, 160, 200, g(face(0, 0, 0.35, "varenka", "smile"), "translate(0,10)"))
                 + figure(walk(420, 40), 720, 0.95, "belikov", "neutral", "stand", arms=[(40, 40, 110, 140)]) + figure(walk(560, 40), 720, 0.95, "varenka", "smile", "stand") + umbrella(walk(530, 40), 620, 0.8))
S[87] = lambda: (rect(0, 0, 1280, 720, "#E9DCC0") + scales(820, 280, 1.4, 14 * math.sin(tt() * 1.6)) + g(face(0, 0, 0.3, "varenka", "smile"), "translate(660,300)") + text(990, 330, "nhỡ...", 34, INK, bold=True)
                 + figure(400, 780, 1.1, "belikov", "worry", "bust"))
S[88] = lambda: (room("#6A7A6A") + figure(440, 700, 1.0, "belikov", "neutral", "stand") + figure(900, 720, 1.25, "kovalenko", "angry", "stand", flip=True, nod=-6 * math.sin(tt() * 2)))

# ---------------- 12 Tóm tắt 8 ----------------
S[89] = lambda: (room("#6A5A4A") + "".join(g(rect(-110, -80, 220, 160, "#F4EADC", 4) + g(figure(-40, 70, 0.28, "belikov", "smile", "stand") + figure(30, 70, 0.28, "varenka", "smile", "stand") + umbrella(-10, 20, 0.25, True), "") + text(0, -50, "người đang yêu", 18, "#8C1E14", bold=True),
                 f"translate({330+i*330+20*math.sin(tt()+i)},{320+i*40}) rotate({-8+i*6}) scale(1.5)") for i in range(3)))
S[92] = lambda: (birch_road() + bicycle(walk(-100, 220) % 1500, 640, 1.0, "varenka") + bicycle((walk(-300, 220)) % 1500, 660, 1.0, "kovalenko"))
S[94] = lambda: (birch_road() + figure(640, 790, 1.6, "belikov", "shock", "bust") + umbrella(900, 560, 1.4, open_=True))

# ---------------- 13 Tóm tắt 9 ----------------
S[97] = lambda: (room("#A88A5A") + figure(420, 700, 1.0, "belikov", "angry", "stand", arms=[(40, 40, 150, -90)]) + umbrella(300, 600, 0.8) + figure(900, 720, 1.25, "kovalenko", "angry", "stand", flip=True)
                 + figure(1100, 700, 0.9, "varenka", "neutral", "stand", flip=True))
S[100] = lambda: (staircase() + figure(1000, 100, 1.0, "kovalenko", "angry", "stand", flip=True, arms=[(40, 40, 200, 40)])
                  + g(figure(0, 0, 0.95, "belikov", "shock", "stand"), f"translate({max(380, 860 - tt() * 160)},{min(600, 130 + tt() * 140)}) rotate({min(300, tt()*120)})") + galoshes(max(300, 800 - tt() * 170), min(600, 140 + tt() * 150), 0.4))
S[102] = lambda: (staircase() + figure(420, 600, 0.9, "belikov", "shock", "squat") + figure(1040, 610, 1.0, "varenka", "smile" if tt() < 1 else "shock", "stand", flip=True, nod=10 * math.sin(tt() * 8))
                  + figure(1170, 610, 0.9, "bagiaonga", "shock", "stand", flip=True) + (text(1040, 190, "HA HA HA", 60, "#C0392B", bold=True) if tt() > 1.5 else ""))
S[104] = lambda: (rect(0, 0, 1280, 720, "#3A3640") + figure(760, 700, 1.0, "belikov", "cry", "squat") + "".join(text(760 + 300 * math.cos(tt() * 0.8 + i * 1.57), 360 + 220 * math.sin(tt() * 0.8 + i * 1.57), "HA", 56, "#E8C45A", bold=True) for i in range(4)))
