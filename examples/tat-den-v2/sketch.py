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
            + sap(600, 640, 300) + figure(600, 620, 0.85, "lytruong", "stern", "sit", arms=[(30, 40, 120, 90, "ledger")])
            + figure(300, 690, 0.85, "anhdau", "tired", "kneel", nod=10, arms=[(30, 40, -10, 130, "fist"), (40, 40, -20, 130, "fist")]) + ST([(250, 470), (340, 490)], 6, "#9A7A44") + ST([(250, 500), (340, 520)], 6, "#9A7A44") + ST([(260, 480), (230, 560), (250, 620)], 4, "#9A7A44")
            + figure(880, 700, 0.85, "caile", "angry", "stand", flip=True, arms=[(30, 40, 60, 60, "cane")]))

def B_nghique():
    """Sân gạch nhà Nghị Quế: bà Nghị soi cái Tý; ông Nghị cầm văn tự; chị Dậu cúi đầu, rổ chó con dưới chân."""
    lib.SCENE = "B"; TOD_MAP["B"] = "day"
    return (sky_v("day") + nha_ngoi(640, 520, 1.0) + san_gach(520)
            + figure(860, 700, 0.95, "banghi", "sly", "stand", flip=True, arms=[(30, 40, 140, 80, "point")]) + figure(1080, 700, 0.95, "nghique", "smile", "stand", flip=True, arms=[(30, 40, 110, 70, "paper")])
            + figure(660, 700, 0.6, "caity", "sad", "stand") + figure(380, 700, 0.95, "chidau", "sad", "stand", nod=12) + ro_cho(500, 700, 0.7))

def C_chao():
    """Bát cháo: anh Dậu run rẩy ngồi trên chõng kề bát cháo; chị Dậu ngồi xổm quạt cháo."""
    lib.SCENE = "C"; TOD_MAP["C"] = "day"
    return (bg_lang("day", house_x=None) + nha_tranh(1000, 470, 0.85) + chong(460, 690, 340)
            + figure(420, 680, 0.95, "anhdau", "tired", "sit", arms=[(30, 40, 110, 60, "bowl")])
            + figure(780, 690, 0.95, "chidau", "worry", "squat", flip=True, arms=[(30, 40, 110, 60, "fan")]))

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

K = {"0_nhan_vat": CAST, "0b_bieu_cam": CAST2, "A_dinh": A_dinh, "B_nghi_que": B_nghique, "C_bat_chao": C_chao, "D_tuc_nuoc": D_tuc_nuoc, "E_tat_den": E_tat_den}
