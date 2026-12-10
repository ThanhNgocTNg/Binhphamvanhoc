# Phác thảo nhân vật + 5 cảnh tiêu biểu — Tắt đèn (chờ duyệt)
from helpers import *
import lib, minhhoa as M

def CAST():
    o = lib.rect(0, 0, 1280, 720, "#E9DFC8") + lib.rect(0, 600, 1280, 120, "#D6C8A8")
    row1 = [(70, "chidau", "Chị Dậu"), (190, "anhdau", "Anh Dậu"), (285, "caity", "Cái Tý"), (380, "thangdan", "Thằng Dần"),
            (490, "nghique", "Nghị Quế"), (620, "banghi", "Bà Nghị"), (750, "lytruong", "Lý trưởng"), (870, "caile", "Cai lệ"),
            (990, "nguoinha", "Người nhà lý"), (1110, "quanphu", "Quan phủ"), (1220, "cuco", "Cụ cố")]
    for x, w, n in row1:
        e = {"nghique": "smile", "banghi": "sly", "caile": "angry", "nguoinha": "stern", "quanphu": "sly", "cuco": "calm", "anhdau": "tired", "caity": "sad", "thangdan": "worry"}.get(w, "calm")
        arms = [(30, 40, 110, 70, "baby")] if w == "chidau" else ([(30, 40, 60, 60, "cane")] if w == "caile" else None)
        o += figure(x, 610, 0.55, w, e, "stand", arms=arms) + label(x, 650 + (18 if w in ("thangdan", "banghi", "caile", "quanphu") else 0), n, 14)
    o += figure(1220, 400, 0.0001, "cuco", "calm", "stand")
    return o + label(640, 40, "Tắt đèn · bảng nhân vật (nét minh họa)", 24)

def CAST2():
    """Nhân vật phụ + cận mặt chị Dậu với các biểu cảm."""
    o = lib.rect(0, 0, 1280, 720, "#E9DFC8")
    for i, (e, n) in enumerate([("calm", "hiền"), ("worry", "lo"), ("cry", "khóc"), ("angry", "vùng lên"), ("fear", "sợ")]):
        o += figure(140 + i * 250, 470, 0.55, "chidau", e, "bust") + label(140 + i * 250, 392, n, 18)
    o += figure(300, 700, 0.45, "balao", "calm", "stand") + label(300, 560, "Bà lão hàng xóm", 15)
    o += figure(560, 700, 0.45, "ngotatto", "calm", "stand") + label(560, 560, "Ngô Tất Tố", 15)
    o += ro_cho(860, 700, 0.8) + label(860, 600, "Ổ chó con", 15)
    return o + label(640, 40, "Chị Dậu: biểu cảm · nhân vật phụ", 24)

def A_dinh():
    """Đình làng mùa sưu: lý trưởng ngồi sập lật sổ; trống cái; anh Dậu bị trói ngồi bệt; cai lệ cầm roi song."""
    lib.SCENE = "A"; TOD_MAP["A"] = "dusk"
    return (sky_v("dusk") + ground(560, tod="dusk") + dinh(640, 560, 1.0, "dusk") + trong(1100, 640, 0.9, True)
            + sap(600, 640, 300) + figure(600, 640, 0.85, "lytruong", "stern", "sit_bench", arms=[(30, 40, 120, 70, "ledger")])
            + figure(300, 690, 0.85, "anhdau", "tired", "kneel2", nod=12, arms=[(30, 40, -40, 150, "fist"), (40, 40, -50, 150, "fist")])
            + ST([(250, 470), (330, 486)], 6, "#9A7A44") + ST([(246, 500), (326, 512)], 6, "#9A7A44") + ST([(262, 506), (236, 590), (260, 680)], 4, "#9A7A44")
            + figure(880, 700, 0.85, "caile", "angry", "stand", flip=True, arms=[(30, 40, 60, 60, "cane")]))

def B_nghique():
    """Sân gạch nhà Nghị Quế: bà Nghị soi cái Tý; ông Nghị cầm văn tự; chị Dậu cúi đầu, rổ chó con dưới chân."""
    lib.SCENE = "B"; TOD_MAP["B"] = "day"
    return (sky_v("day") + nha_ngoi(640, 520, 1.0) + san_gach(520)
            + figure(860, 700, 0.95, "banghi", "sly", "stand", flip=True, arms=[(30, 40, 140, 80, "point")]) + figure(1080, 700, 0.95, "nghique", "smile", "stand", flip=True, arms=[(30, 40, 110, 70, "paper")])
            + figure(660, 700, 0.6, "caity", "sad", "stand") + figure(380, 700, 0.95, "chidau", "sad", "stand", nod=12) + ro_cho(500, 700, 0.7))

def C_chao():
    """Trong lều tranh: anh Dậu ngồi mép chõng tre run rẩy kề bát cháo; chị Dậu ngồi xổm bên cạnh phe phẩy quạt nan."""
    lib.SCENE = "C"; TOD_MAP["C"] = "day"
    return (trong_nha_tranh("day", bep_=False) + bep(1180, 680, 0.6) + chong(470, 690, 420)
            + figure(430, 690, 0.95, "anhdau", "tired", "sit_bench", arms=[(30, 40, 110, 60, "bowl")])
            + figure(760, 690, 0.95, "chidau", "worry", "squat", flip=True, arms=[(30, 40, 110, 70, "fan")]))

def F_nam():
    """Trong lều tranh, đêm: anh Dậu NẰM NGỬA trên chõng tre, đắp chiếu; chị Dậu quỳ hai gối bên chõng, đèn dầu leo lét."""
    lib.SCENE = "F"; TOD_MAP["F"] = "night"
    return (trong_nha_tranh("night", lamp=True, door=False, bep_=False) + chong(560, 690, 560)
            + figure(760, 620, 0.85, "anhdau", "closed", "lie", flip=False)
            + lib.poly([(560, 560), (790, 560), (800, 624), (560, 628)], "#6A5A3A")
            + figure(860, 700, 0.9, "chidau", "worry", "kneel2", flip=True, arms=[(30, 40, 150, 120, "open")]))

def G_tu_the():
    """Bảng tư thế: đứng, ngồi ghế, ngồi mép chõng, ngồi xếp bằng, ngồi xổm, quỳ hai gối, quỳ một gối, nằm ngửa."""
    o = lib.rect(0, 0, 1280, 720, "#E9DFC8") + lib.rect(0, 560, 1280, 160, "#D6C8A8")
    for i, (p, n) in enumerate([("sit_bench", "ngồi mép chõng"), ("sit_cross", "xếp bằng"), ("squat", "ngồi xổm"), ("kneel2", "quỳ hai gối")]):
        x = 150 + i * 300
        if p == "sit_bench": o += chong(x, 560, 200)
        o += figure(x, 560, 0.7, "chidau" if i % 2 else "anhdau", "calm", p) + label(x, 610, n, 18)
    o += chong(640, 700, 520, 0.7) + figure(780, 655, 0.6, "anhdau", "closed", "lie") + label(640, 650, "nằm ngửa trên chõng", 18)
    return o + label(640, 40, "Tư thế", 24)

def D_tuc_nuoc():
    """Tức nước vỡ bờ: chị Dậu túm cổ cai lệ ấn dúi ra cửa; người nhà lý trưởng ngã nhào ở thềm; anh Dậu hoảng hốt."""
    lib.SCENE = "D"; TOD_MAP["D"] = "day"
    return (bg_lang("day", house_x=None) + nha_tranh(520, 470, 0.95) + figure(560, 700, 1.0, "chidau", "angry", "stand", arms=[(30, 40, 170, 50, "fist"), (40, 40, 150, 70, "fist")])
            + lib.g(figure(0, 0, 0.95, "caile", "fear", "stand", flip=True), "translate(860,700) rotate(22)")
            + lib.g(figure(0, 0, 0.9, "nguoinha", "shock", "stand"), "translate(1080,720) rotate(-64)")
            + figure(250, 690, 0.8, "anhdau", "fear", "sit", flip=True))

def E_tat_den():
    """Đêm tắt đèn: dinh thự tối om, đèn tắt; chị Dậu chạy ra cổng vào màn đêm đen đặc."""
    lib.SCENE = "E"; TOD_MAP["E"] = "night"
    return (sky_v("night") + ground(560, tod="night") + nha_ngoi(380, 560, 0.9, "night") + cong_gach(820, 600, 0.9)
            + figure(1000, 700, 0.95, "chidau", "fear", "stand", arms=[(30, 40, 100, 60, "open")]) + lib.rect(0, 0, 1280, 720, "#000000", 0, 0.12) + glow(1000, 480, 200, "#8090B0", 0.18)
            + label(640, 80, "trời tối đen như mực", 26))

def B2_van_tu():
    """Trong gian giữa nhà Nghị Quế: ông Nghị ngồi xếp bằng trên sập gụ, tay cầm tờ văn tự; bà Nghị ngồi mép sập;
    ông giáo ngồi ghế bên bàn viết văn tự (tay phải bút, tay trái giữ giấy); chị Dậu quỳ hai gối dưới nền gạch, chìa hai ngón tay điểm chỉ; cái Tý đứng nép sau."""
    lib.SCENE = "B2"; TOD_MAP["B2"] = "day"
    return (trong_nha_giau("day", "nghi") + sap_gu(560, 640, 420)
            + figure(520, 566, 0.85, "nghique", "smile", "sit_cross", arms=[(30, 40, 110, 70, "paper")]) + figure(700, 566, 0.85, "banghi", "sly", "sit_bench", flip=True)
            + lib.rect(940, 520, 200, 20, "#4A2A1C", 3) + figure(1080, 690, 0.85, "giao", "focus", "sit", flip=True, arms=[(30, 40, 140, 90, "pen"), (40, 40, 160, 110, "paper")])
            + figure(320, 700, 0.85, "chidau", "sad", "kneel2", arms=[(30, 40, 150, 60, "point")]) + figure(160, 700, 0.55, "caity", "fear", "stand"))

def G_buong():
    """Buồng chị Dậu trong dinh quan cụ, đêm: đèn đã tắt; chị Dậu bật dậy khỏi giường tre; cửa buồng hé, bóng ông cụ cố đứng ở khe cửa (không tả gì thêm)."""
    lib.SCENE = "G"; TOD_MAP["G"] = "night"
    return (buong_ngu("night", False) + figure(420, 690, 0.95, "chidau", "fear", "stand", arms=[(30, 40, 100, 30, "open")])
            + lib.rect(1060, 160, 100, 400, "#0E0A08", 0) + figure(1110, 700, 0.95, "cuco", "sly", "stand", flip=True, op=0.6))

def H_cong_duong():
    """Công đường huyện: quan phủ ngồi xếp bằng trên sập sau án thư phủ đỏ; hai lính lệ đứng hầu cầm roi; chị Dậu bị trói hai tay, đứng giữa sân gạch."""
    lib.SCENE = "H"; TOD_MAP["H"] = "day"
    return (cong_duong() + sap_gu(800, 520, 360) + figure(800, 446, 0.8, "quanphu", "sly", "sit_cross", flip=True)
            + lib.rect(600, 420, 400, 110, "#8A1E1A", 4) + lib.rect(600, 420, 400, 16, "#C8A040", 0)
            + figure(200, 700, 0.85, "caile", "stern", "stand", arms=[(30, 40, 60, 60, "cane")]) + figure(1130, 700, 0.85, "caile", "stern", "stand", flip=True, arms=[(30, 40, 60, 60, "cane")])
            + figure(420, 710, 0.95, "chidau", "stern", "stand", arms=[(30, 40, 40, 150, "fist"), (40, 40, 30, 150, "fist")]) + ST([(384, 560), (456, 560)], 6, "#9A7A44"))

K = {"0_nhan_vat": CAST, "0b_bieu_cam": CAST2, "0c_tu_the": G_tu_the, "F_nam_chong": F_nam, "B2_van_tu": B2_van_tu, "G_buong": G_buong, "H_cong_duong": H_cong_duong, "A_dinh": A_dinh, "B_nghi_que": B_nghique, "C_bat_chao": C_chao, "D_tuc_nuoc": D_tuc_nuoc, "E_tat_den": E_tat_den}
