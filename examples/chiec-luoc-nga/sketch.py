# Phác thảo nhân vật + cảnh tiêu biểu — Chiếc lược ngà (chờ duyệt)
from helpers import *
import lib, minhhoa as M

def CAST():
    o = lib.rect(0, 0, 1280, 720, "#E9DFC8") + lib.rect(0, 600, 1280, 120, "#D6C8A8")
    row = [(110, "ongsau", "Ông Sáu (về phép)", "calm"), (290, "ongsau2", "Ông Sáu (ở căn cứ)", "focus"), (450, "bethu", "Bé Thu (8 tuổi)", "stern"),
           (600, "mathu", "Má bé Thu", "worry"), (760, "bacba", "Bác Ba (người kể)", "calm"), (920, "bangoai", "Bà ngoại", "calm"),
           (1090, "thulon", "Thu (cô giao liên)", "calm")]
    for i, (x, w, n, e) in enumerate(row):
        o += figure(x, 610, 0.58, w, e, "stand") + label(x, 650 + (i % 2) * 34, n, 15)
    return o + label(640, 40, "Chiếc lược ngà · bảng nhân vật", 24)

def CAST2():
    """Cận mặt bé Thu theo diễn biến tâm lý + ông Sáu (vết thẹo) + đạo cụ."""
    o = lib.rect(0, 0, 1280, 720, "#E9DFC8")
    for i, (e, n) in enumerate([("shock", "ngơ ngác"), ("fear", "sợ thẹo"), ("angry", "bướng"), ("cry", "gọi ba"), ("smile", "ôm ba")]):
        o += figure(120 + i * 205, 350, 0.5, "bethu", e, "bust") + label(120 + i * 205, 362, n, 16)
    o += figure(1160, 350, 0.5, "ongsau", "sad", "bust") + label(1160, 362, "vết thẹo dài", 16)
    o += lib.rect(0, 380, 1280, 340, "#DCCFB2") + lib.g(xuong(0, 0, 1, front=False) + xuong(0, 0, 1, front=True), "translate(220,600) scale(0.9)") + label(220, 680, "xuồng ba lá", 16)
    o += luoc_to(640, 520, 0.55) + label(640, 680, "chiếc lược ngà", 16)
    o += lib.g(M._prop("photo", 0, 0, 0, lambda u, v: (u, v))[0], "translate(1000,600) scale(2.2)") + label(1050, 680, "tấm ảnh ba má", 16)
    return o + label(640, 40, "Bé Thu: biểu cảm · ông Sáu · đạo cụ", 24)

def A_ben():
    """Xuồng chưa cập bến, ông Sáu nhảy lên bờ, bước vội, hai tay đưa ra đón con; bé Thu đứng sững trước nhà lá, mắt tròn xoe; bác Ba đứng trong xuồng cầm sào."""
    lib.SCENE = "A"; TOD_MAP["A"] = "day"
    return (song(440, "day") + bo_song(-20, 760, 520) + dua(90, 560, 0.9) + nha_la(330, 530, 0.75) + dua_nuoc(720, 560, 0.5)
            + figure(300, 660, 0.9, "bethu", "shock", "stand")
            + figure(620, 650, 0.95, "ongsau", "smile", "stand", flip=True, arms=[(30, 40, 120, 120, "open"), (40, 40, 110, 130, "open")])
            + xuong(1010, 640, 0.9) + figure(1060, 640, 0.9, "bacba", "smile", "stand", flip=True, arms=[(30, 40, 70, 90, "oar")]) + xuong(1010, 640, 0.9, front=True))

def B_com():
    """Bữa cơm trên bộ ván, chiều: ông Sáu gắp cái trứng cá to vàng bỏ vào chén bé Thu; bé Thu hất cái trứng ra khỏi chén; má bé Thu sững người."""
    lib.SCENE = "B"; TOD_MAP["B"] = "dusk"
    egg = lib.ell(760 + 30 * math.sin(tt() * 2), 430 - 20 * abs(math.sin(tt() * 2)), 13, 9, "#E8B040", 2.5) + ST([(730, 448), (748, 440)], 2.5, None, 0.6) + ST([(732, 460), (750, 452)], 2.5, None, 0.6)
    return (trong_nha_la("dusk") + bo_van(640, 700, 780) + mam_com(590, 632, 0.9)
            + figure(400, 636, 0.88, "ongsau", "smile", "sit_cross", arms=[(30, 40, 190, 90, "chopegg")])
            + figure(800, 636, 0.62, "bethu", "angry", "sit_cross", flip=True, arms=[(30, 40, 90, 60, "bowl")])
            + figure(1000, 636, 0.86, "mathu", "shock", "sit_cross", flip=True) + egg)

def C_xuong():
    """Chiều: bé Thu bơi xuồng sang nhà ngoại, cố khua sợi dây cột xuồng cho kêu thật to; ông Sáu đứng trên bến nhìn theo."""
    lib.SCENE = "C"; TOD_MAP["C"] = "dusk"
    return (song(430, "dusk") + bo_song(-20, 420, 540) + dua(80, 580, 0.95) + ben(300, 560, 1.0)
            + figure(360, 548, 0.9, "ongsau", "sad", "stand")
            + xuong(880, 640, 0.8) + figure(900, 636, 0.62, "bethu", "angry", "stand", arms=[(30, 40, 60, 70, "oar")]) + xuong(880, 640, 0.8, front=True))

def D_ngoai():
    """Đêm ở nhà bà ngoại: bé Thu nằm trên bộ ván, trằn trọc; bà ngoại ngồi mép ván, phe phẩy quạt, kể về vết thẹo của ba."""
    lib.SCENE = "D"; TOD_MAP["D"] = "night"
    return (trong_nha_la("night", lamp=True, photo=False) + bo_van(600, 700, 560)
            + figure(620, 636, 0.62, "bethu", "worry", "lie")
            + figure(880, 700, 0.86, "bangoai", "calm", "sit_bench", flip=True, arms=[(30, 40, 100, 80, "fan")]))

def E_chiatay():
    """Sáng hôm sau, lúc chia tay: bé Thu chạy xô tới, ôm chặt cổ ba, hôn lên vết thẹo; má bé Thu khóc; bác Ba và bà con đứng nhìn."""
    lib.SCENE = "E"; TOD_MAP["E"] = "dawn"
    return (song(420, "dawn") + bo_song(-20, 1300, 520) + nha_la(200, 520, 0.7, "dawn") + dua(1180, 560, 0.85, tod="dawn")
            + figure(330, 690, 0.8, "langnu", "sad", "stand") + figure(430, 690, 0.82, "langnam", "sad", "stand")
            + figure(860, 690, 0.9, "mathu", "cry", "stand", flip=True) + figure(1020, 690, 0.88, "bacba", "sad", "stand", flip=True)
            + figure(620, 700, 1.0, "ongsau", "smilecry", "stand", arms=[(30, 40, 60, 160, "open"), (40, 40, 140, 150, "open")])
            + figure(712, 520, 0.85, "bethu", "cry", "stand", flip=True, arms=[(30, 40, 96, 10, "open"), (40, 40, 100, 0, "open")])
            + M.arm(566, 392, 740, 470, "#26241F", w=34, skin="#B98A5E"))   # tay ba ôm lưng con

def F_cancu():
    """Căn cứ trong rừng: dưới lán, ông Sáu ngồi xếp bằng, tay trái giữ khúc ngà, tay phải kéo cây cưa nhỏ làm từ vỏ đạn; bác Ba ngồi bên nhìn."""
    lib.SCENE = "F"; TOD_MAP["F"] = "day"
    dust = "".join(lib.circ(560 + (k * 17) % 60, 600 + (k * 7) % 20, 2.5, "#EEE4C8", 0) for k in range(8))
    return (rung("day") + lan(640, 640, 1.05) + lib.ell(640, 640, 380, 26, "#8A7A4A", 0, 0.6)
            + figure(500, 640, 0.95, "ongsau2", "focus", "sit_cross", arms=[(30, 40, 150, 120, "saw"), (40, 40, 140, 110, "ivory")]) + dust
            + figure(860, 640, 0.92, "bacba", "smile", "sit_cross", flip=True))

def G_hisinh():
    """Trận càn: rừng khói, máy bay xa; ông Sáu nằm dưới gốc cây, không còn sức trăn trối, cố đưa chiếc lược lên; bác Ba quỳ bên đón lấy. (không vẽ máu)"""
    lib.SCENE = "G"; TOD_MAP["G"] = "dusk"
    return (rung("dusk") + khoi(260, 300, 1.2, 0.5) + khoi(980, 260, 1.0, 0.45) + may_bay(1040, 110, 0.8)
            + figure(1010, 640, 0.92, "ongsau2", "tired", "lie", arms=[(30, 40, 170, 80, "comb"), (40, 40, 40, 150, "open")])
            + figure(330, 690, 0.95, "bacba", "cry", "kneel2", arms=[(30, 40, 170, 120, "open"), (40, 40, 160, 130, "open")]))

def H_trao():
    """Nhiều năm sau, bên bến sông: bác Ba trao chiếc lược ngà cho Thu, nay là cô giao liên."""
    lib.SCENE = "H"; TOD_MAP["H"] = "day"
    return (song(440, "day") + bo_song(-20, 1300, 540) + dua(120, 580, 0.9) + dua_nuoc(1160, 590, 0.6)
            + figure(500, 690, 0.95, "bacba", "sad", "stand", arms=[(30, 40, 130, 110, "comb")])
            + figure(780, 690, 0.95, "thulon", "smilecry", "stand", flip=True, arms=[(30, 40, 130, 120, "open"), (40, 40, 120, 130, "open")]))

def I_luoc():
    """Cận cảnh chiếc lược ngà với dòng chữ khắc, nắng chiếu."""
    lib.SCENE = "I"; TOD_MAP["I"] = "day"
    return lib.rect(0, 0, 1280, 720, "#5A4430") + "".join(ST([(0, 80 + k * 90), (1280, 70 + k * 90)], 3, "#3E2E20", 0.6) for k in range(8)) + luoc_to(640, 330, 1.5) + glow(500, 260, 300, "#FFF0C0", 0.2)

K = {"0_nhan_vat": CAST, "0b_bieu_cam": CAST2, "A_cap_ben": A_ben, "B_bua_com": B_com, "C_boi_xuong": C_xuong, "D_nha_ngoai": D_ngoai,
     "E_chia_tay": E_chiatay, "F_cua_luoc": F_cancu, "G_hi_sinh": G_hisinh, "H_trao_luoc": H_trao, "I_chiec_luoc": I_luoc}
