from helpers import *
NIGHT = "#1C2A44"
def night_sky(c1=NIGHT, c2="#24365A"):
    return rect(0, 0, 1280, 720, c1) + "".join(path(f"M-20 {y} C300 {y-30},600 {y+30},900 {y-15} S1200 {y+20},1300 {y}", w=46, col=c2, op=0.7) for y in (80, 190, 300))
K = {}
# A. Hồ lúc rạng sáng: sương lạnh, một đèn đường còn sáng, đèn xe cảnh sát đỏ-xanh, Reiko đứng dưới đèn
K["A_ho_rang_sang"] = lambda: (night_sky("#2A3E58", "#34506E") + rect(0, 300, 1280, 30, "#5A7088", 0, 0.5)
    + poly([(0, 400), (1280, 380), (1280, 720), (0, 720)], "#26382E") + path("M200 720 Q240 520 640 500 Q1040 480 1120 720 Z", fill="#1E3048", w=5)
    + "".join(ell(x, 430, 80, 50, "#1E2E24", 4) for x in (60, 170, 1160, 1250)) + tape(500) + tarp(190, 525, 0.7)
    + police_lights(1020, 420) + glow(990, 610, 260, "#FF2A3A", 0.35, 45) + glow(990, 420, 200, "#FF3A4A", 0.4)
    + streetlamp(380, 700, 1.05) + figure(640, 700, 1.0, "reiko", "worry", "stand") + glow(520, 330, 170, "#FFD9A0", 0.55) + glow(500, 640, 200, "#FFD9A0", 0.35, 50)
    + glow(760, 330, 120, "#FF2A3A", 0.25)
    + "".join(rect(-100 + ((tt() * 15 + k * 330) % 1500) - 150, 420 + k * 55, 520, 34, "#9AB0C4", 0, 0.18) for k in range(4)))
# B. Phòng tổ Himekawa lúc khuya: đèn bàn tạo những vũng sáng ấm, bảng ghim chỉ đỏ
K["B_phong_lam_viec_dem"] = lambda: (rect(0, 0, 1280, 720, "#1E2A3C") + rect(0, 500, 1280, 220, "#18202E") + rect(840, 80, 380, 260, "#3A2E26", 6) + board(840, 80, 380, 260, True, True)
    + rect(860, 60, 340, 20, "#0E1622", 0) + glow(1030, 200, 260, "#FFD9A0", 0.18)
    + desk(140, 520, 620) + "".join(lamp(x, 515, 0.6, glow=False) + glow(x, 470, 220, "#FFD9A0", 0.8) for x in (430, 690))
    + figure(300, 540, 0.8, "kikuta", "worry", "sit") + figure(560, 540, 0.8, "otsuka", "neutral", "sit") + glow(360, 300, 140, "#FFD9A0", 0.45) + glow(620, 300, 140, "#FFD9A0", 0.45)
    + figure(1000, 700, 1.0, "reiko", "neutral", "stand", flip=True) + glow(1000, 300, 150, "#FFD0A0", 0.3)
    + shade(80, 120, 320, 0.6) + shade(1240, 700, 300, 0.5))
# C. Live house bỏ hoang: vệt sáng đèn đường hắt qua khe cửa, bụi lơ lửng
K["C_live_house"] = lambda: (rect(0, 0, 1280, 720, "#1A2234") + rect(0, 540, 1280, 180, "#202A3E") + rect(80, 300, 520, 240, "#222C42", 5)
    + "".join(circ(x, 80, 26, "#2A3450", 4) for x in (200, 400, 600, 800)) + rect(940, 200, 220, 340, "#12161E", 5)
    + poly([(940, 200), (1030, 200), (1160, 720), (800, 720)], "#FFE0A0", 0, 0.45) + rect(940, 200, 90, 340, "#FFEFC8", 4) + glow(985, 370, 320, "#FFD9A0", 0.55) + glow(980, 680, 300, "#FFD9A0", 0.4, 60)
    + "".join(circ(960 + 60 * math.sin(i * 1.7 + tt() * 0.3), 260 + (i * 47 + tt() * 12) % 420, 3, "#FFF2D0", 0, 0.7) for i in range(14))
    + "".join(line(860 - i * 100, 650, 900 - i * 100, 650, 6, "#8A6A50") for i in range(3)) + shade(200, 600, 380, 0.5))
# D. Gantetsu trong quán bar: neon đỏ hắt lên nửa mặt, khói
K["D_gantetsu_bar"] = lambda: (rect(0, 0, 1280, 720, "#22182A") + rect(0, 470, 1280, 250, "#1E1622") + rect(0, 440, 1280, 40, "#3A2228", 5)
    + "".join(rect(x, 120, 34, 110, c, 3) for x, c in [(120, "#2E5A4A"), (170, "#6A2A2A"), (220, "#8A6A2A"), (270, "#2A3A6A")])
    + neon(980, 150, "BAR", "#FF3355", 46) + glow(900, 380, 420, "#FF3355", 0.35) + figure(700, 790, 1.5, "gantetsu", "sly", "bust") + glow(820, 330, 200, "#FF4060", 0.45)
    + glow(560, 560, 160, "#FFC890", 0.35) + money(560, 600, 0.6) + "".join(circ(880 + 20 * i, 300 - ((tt() * 30 + i * 30) % 120), 16 + 5 * i, "#8A7A88", 0, 0.35) for i in range(4))
    + shade(150, 650, 320, 0.55))
# E. Hẻm mưa: Otsuka nhận phong bì dưới một biển neon, mặt đường ướt phản chiếu
K["E_hem_mua"] = lambda: (rect(0, 0, 1280, 720, "#1A2438") + poly([(0, 0), (420, 160), (420, 720), (0, 720)], "#222E46") + poly([(1280, 0), (860, 160), (860, 720), (1280, 720)], "#222E46")
    + poly([(420, 720), (860, 720), (700, 300), (580, 300)], "#28344C") + neon(300, 260, "24H", "#30D0D0", 30) + neon(1000, 220, "BAR", "#FF3355", 34)
    + glow(640, 690, 320, "#30D0D0", 0.3, 60) + glow(760, 700, 300, "#FF3355", 0.28, 50) + glow(300, 260, 200, "#30D0D0", 0.35) + glow(1000, 220, 220, "#FF3355", 0.35) + streetlamp(880, 720, 0.9)
    + figure(560, 700, 1.0, "otsuka", "neutral", "stand", arms=[(40, 40, 170, 40)]) + figure(820, 700, 0.95, "dan1", "worry", "stand", flip=True, arms=[(40, 40, 170, 40)])
    + glow(560, 300, 140, "#30D0D0", 0.35) + glow(820, 300, 140, "#FF3355", 0.35) + rect(690, 340, 70, 50, "#C9A06A", 3) + glow(720, 365, 90, "#FFD9A0", 0.45) + rain(70, "#8AA8C8"))
