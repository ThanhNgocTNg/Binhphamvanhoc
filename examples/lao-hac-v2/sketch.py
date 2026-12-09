# Phác thảo nhân vật + 5 cảnh tiêu biểu — Lão Hạc (chờ người dùng duyệt)
from helpers import *
import lib, minhhoa as M

def CAST():
    """Bảng nhân vật: lão Hạc, cậu Vàng, ông giáo, bà giáo, con trai lão Hạc, cô gái, Binh Tư, Mục, Xiên."""
    o = lib.rect(0, 0, 1280, 720, "#E9DFC8") + lib.rect(0, 600, 1280, 120, "#D6C8A8")
    row = [(80, "lao", "Lão Hạc"), (225, "giao", "Ông giáo"), (360, "bagiao", "Bà giáo"), (490, "conlh", "Con trai"),
           (620, "cogai", "Cô gái"), (755, "binhtu", "Binh Tư"), (885, "muc", "Mục"), (1010, "xien", "Xiên")]
    for x, w, n in row:
        o += figure(x + 10, 610, 0.62, w, "calm" if w != "binhtu" else "sly", "stand") + label(x + 10, 660, n, 18)
    o += M.cho(1170, 605, 0.62, flip=True, mood="happy") + label(1160, 660, "Cậu Vàng", 18)
    o += label(640, 40, "Lão Hạc · bảng nhân vật (nét minh họa cổ điển)", 26)
    return o

def DOG():
    """Các tư thế của cậu Vàng: đứng vẫy đuôi, cúi ăn, ngồi, nằm buồn, bị trói (không đau đớn trực diện)."""
    o = lib.rect(0, 0, 1280, 720, "#E9DFC8") + lib.rect(0, 520, 1280, 200, "#D6C8A8")
    for x, p, m, n in [(150, "stand", "happy", "vẫy đuôi"), (400, "eat", "calm", "ăn cơm"), (640, "sit", "calm", "ngồi nghe"), (880, "lie", "sad", "buồn"), (1120, "bound", "sad", "bị trói")]:
        o += M.cho(x, 520, 0.8, pose=p, mood=m) + label(x + 20, 580, n, 20)
    return o + label(640, 60, "Cậu Vàng", 28)

def A_cho_an():
    """Chiều, trước hiên nhà tranh: lão Hạc ngồi xổm gắp thức ăn cho cậu Vàng ăn trong bát; mảnh vườn phía sau."""
    lib.SCENE = "A"; TOD_MAP["A"] = "dusk"
    return (bg_lang("dusk", house_x=520, house_s=0.95) + vuon(560, "dusk") + rao(860, 1280, 610)
            + figure(450, 680, 0.95, "lao", "smile", "squat", arms=[(30, 40, 170, 200, "open")])
            + M.cho(800, 700, 0.85, flip=True, pose="eat", mood="happy") + bat(640, 702, 1.0, "com"))

def B_khoc():
    """Hiên nhà ông giáo: lão Hạc ngồi chõng, mặt co rúm khóc; ông giáo ngồi cạnh, đặt tay lên vai; ấm chè, chiếc bát trống."""
    lib.SCENE = "B"; TOD_MAP["B"] = "day"
    return (bg_lang("day", house_x=980, house_s=0.85) + rao(0, 300, 600)
            + figure(480, 600, 0.95, "lao", "sad", "sit", nod=12, arms=[(30, 40, 60, 110, "fist")])
            + figure(760, 600, 0.95, "giao", "worry", "sit", flip=True, arms=[(30, 40, 150, 40, "open")])
            + am_che(630, 570, 0.7) + bat(260, 700, 0.9))

def C_gui_gam():
    """Trong nhà ông giáo, ánh chiều qua cửa: lão Hạc trao gói vải đựng ba mươi đồng; ông giáo ngồi, tay phải cầm bút, tay trái giữ tờ văn tự."""
    lib.SCENE = "C"; TOD_MAP["C"] = "dusk"
    return (interior("dusk") + lib.rect(900, 140, 260, 300, "#E8B47A", 4) + glow(1030, 290, 260, "#FFC880", 0.4)
            + lib.rect(300, 470, 520, 26, "#6A4A2E", 4) + lib.line(320, 496, 320, 600, 8, "#5A3E26") + lib.line(800, 496, 800, 600, 8, "#5A3E26")
            + figure(420, 620, 0.92, "giao", "focus", "sit", arms=[(30, 40, 150, 90, "pen"), (40, 40, 180, 110, "paper")])
            + figure(860, 700, 0.95, "lao", "calm", "stand", flip=True, arms=[(30, 40, 140, 70, "fist")]) + goi_vai(700, 500, 0.8)
            + den_dau(560, 470, 0.8, False))

def D_binh_tu():
    """Đường làng chiều tối: Binh Tư tựa cổng tre, cười nhếch mép kể chuyện; ông giáo đứng chết lặng; lũy tre đen, trăng lên."""
    lib.SCENE = "D"; TOD_MAP["D"] = "night"
    return (bg_lang("night", house_x=None) + nha_tranh(1000, 470, 0.8, lit=True, tod="night") + rao(0, 520, 650, tod="night")
            + lib.rect(520, 520, 14, 150, "#4A4434") + lib.rect(660, 520, 14, 150, "#4A4434") + ST([(520, 530), (674, 524)], 8, "#4A4434")
            + figure(600, 690, 0.95, "binhtu", "sly", "stand", arms=[(30, 40, 110, 40, "open")])
            + figure(880, 690, 0.95, "giao", "shock", "stand", flip=True)
            + glow(1000, 400, 200, "#FFC870", 0.2))

def E_bep():
    """Gian bếp tối nhà ông giáo: bà giáo ngồi thổi lửa, ngoảnh lại nói gắt; ông giáo đứng lặng ở cửa; ánh lửa hắt lên tường."""
    lib.SCENE = "E"; TOD_MAP["E"] = "night"
    return (interior("night") + bep(460, 640, 1.0) + glow(460, 560, 420, "#FFA040", 0.25)
            + figure(640, 660, 0.9, "bagiao", "angry", "squat", flip=True, arms=[(30, 40, 120, 120, "open")])
            + lib.rect(960, 160, 220, 420, "#14141C", 4) + figure(1040, 690, 0.95, "giao", "sad", "stand", flip=True))

K = {"0_nhan_vat": CAST, "0b_cau_vang": DOG, "A_cho_an": A_cho_an, "B_khoc": B_khoc, "C_gui_gam": C_gui_gam, "D_binh_tu": D_binh_tu, "E_bep": E_bep}
