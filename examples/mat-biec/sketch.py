# Phác thảo nhân vật + cảnh tiêu biểu — Mắt biếc (chờ duyệt)
from helpers import *
import lib, minhhoa as M

def CAST():
    o = lib.rect(0, 0, 1280, 720, "#EDE4D2") + lib.rect(0, 330, 1280, 10, "#D6C8A8") + lib.rect(0, 660, 1280, 60, "#D6C8A8")
    r1 = [(90, "ngan_nho", "Ngạn (nhỏ)", "smile"), (250, "halan_nho", "Hà Lan (nhỏ)", "smile"), (430, "banoi", "Bà nội Ngạn", "calm"), (620, "cothung", "Cô Thung", "smile"),
          (820, "baco", "Bà cô Hà Lan", "calm"), (1020, "tralong_nho", "Trà Long (nhỏ)", "smile")]
    for i, (x, w, n, e) in enumerate(r1):
        o += figure(x, 320, 0.5, w, e, "stand") + label(x, 34, n, 15)
    r2 = [(110, "ngan", "Ngạn (học trò)", "calm"), (290, "halan", "Hà Lan (nữ sinh)", "calm"), (470, "dung", "Dũng", "sly"), (660, "halan_lon", "Hà Lan (ở phố)", "sad"),
          (860, "ngan_lon", "Ngạn (thầy giáo)", "calm"), (1060, "tralong", "Trà Long (thiếu nữ)", "smile")]
    for i, (x, w, n, e) in enumerate(r2):
        o += figure(x, 650, 0.5, w, e, "stand") + label(x, 372, n, 15)
    return o

def CAST2():
    o = lib.rect(0, 0, 1280, 720, "#EDE4D2")
    for i, (w, e, n) in enumerate([("halan_nho", "calm", "mắt biếc (nhỏ)"), ("halan", "calm", "nữ sinh"), ("halan", "smile", "bên Dũng"), ("halan_lon", "sad", "ở phố"), ("tralong", "calm", "Trà Long"), ("ngan_lon", "sad", "Ngạn")]):
        o += figure(110 + i * 212, 360, 0.5, w, e, "bust") + label(110 + i * 212, 375, n, 16)
    o += lib.rect(0, 400, 1280, 320, "#DCCFB2") + xe_dap(200, 650, 0.85) + label(200, 690, "xe đạp", 16) + xe_may(520, 650, 0.85) + label(520, 690, "Yamaha của Dũng", 16)
    o += bui_sim(820, 630, 0.9) + label(820, 690, "bụi sim", 16) + tang_da(1080, 650, 0.8) + label(1080, 690, "tảng đá cũ", 16)
    return o + label(640, 30, "Đôi mắt biếc · đạo cụ", 22)

def A_dasim():
    """Rừng sim: Ngạn và Hà Lan nhỏ ngồi trên tảng đá cũ; Ngạn kể chuyện, Hà Lan nghe say sưa."""
    lib.SCENE = "A"; TOD_MAP["A"] = "day"
    return (rung_sim("day") + tang_da(640, 640, 1.2) + bui_sim(220, 650, 0.9) + bui_sim(1080, 660, 1.0)
            + figure(570, 532, 0.62, "ngan_nho", "talk", "sit_cross", arms=[(30, 40, 110, 60, "open")]) + figure(720, 532, 0.6, "halan_nho", "smile", "sit_cross", flip=True))

def B_banoi():
    """Ngạn nhỏ mếu máo chạy đến bên bà nội nằm trên sập nhai trầu, phe phẩy quạt mo cau."""
    lib.SCENE = "B"; TOD_MAP["B"] = "day"
    return (trong_nha_tranh("day", door=True, bep_=False) + sap(520, 690, 460) + figure(700, 624, 0.82, "banoi", "smile", "lie", arms=[(30, 40, 110, 70, "fan"), (40, 40, 20, 160, "open")])
            + figure(860, 700, 0.62, "ngan_nho", "cry", "stand", flip=True))

def C_dan():
    """Đêm ở phố: Ngạn ngồi xếp bằng trước hiên nhà trọ, cây đàn đặt trên đùi; tay xa bấm phím, tay gần gảy dây (vẽ đè lên thân đàn)."""
    lib.SCENE = "C"; TOD_MAP["C"] = "night"
    x, y, s = 560, 600, 0.95
    g, (nx, ny), (sx, sy) = guitar(x + 40 * s, y - 60 * s, s, -16)
    top = y - 193.6 * s
    return (hien_tro("night") + figure(x, y, s, "ngan", "sad", "sit_cross", arms=[(30, 40, 0, 0, "none"), (40, 40, (nx - x) / s, (ny - top) / s, "open")])
            + g + M.near_arm(sx - 10, sy + 4 * math.sin(tt() * 8)))

def D_truongnu():
    """Cổng trường Nữ: Hà Lan áo dài trắng dắt xe đạp ra; Ngạn đứng lóng ngóng bên xe đạp phía xa."""
    lib.SCENE = "D"; TOD_MAP["D"] = "dusk"
    return (pho("dusk") + cong_truong_nu(560, 560) + xe_dap(380, 690, 0.8) + figure(320, 690, 0.95, "halan", "calm", "stand", arms=[(30, 40, 130, 150, "open")])
            + xe_dap(1040, 690, 0.8, flip=True) + figure(1120, 690, 0.95, "ngan", "worry", "stand", flip=True))

def E_dung():
    """Dũng chở Hà Lan trên chiếc Yamaha qua phố đêm: Dũng cầm ghi đông, Hà Lan ngồi sau vịn eo Dũng; Ngạn đứng bên vỉa hè nhìn theo."""
    lib.SCENE = "E"; TOD_MAP["E"] = "night"
    bx, by, bs = 820, 700, 1.25
    return (pho("night") + figure(220, 600, 0.95, "ngan", "sad", "stand") + xe_may(bx, by, bs, flip=True)
            + figure(bx - 30, by - 70, 0.9, "dung", "sly", "sit_bench", flip=True, arms=[(30, 40, 0, 0, "none"), (40, 40, 150, 80, "fist")]) + M.near_arm(bx - 110 * bs, by - 200 * bs, "fist")
            + figure(bx + 110, by - 66, 0.86, "halan", "smile", "sit_bench", flip=True, arms=[(30, 40, 90, 110, "open")]))

def F_baico():
    """Chiều tà ở bãi cỏ ngoại ô gần cầu đá: Ngạn lao vào Dũng (không máu)."""
    lib.SCENE = "F"; TOD_MAP["F"] = "dusk"
    return (bai_co("dusk") + figure(600, 690, 1.0, "ngan", "angry", "stand", nod=-6, arms=[(30, 40, 200, -10 + 10 * math.sin(tt() * 6), "fist"), (40, 40, 90, 90, "fist")]) + figure(830, 690, 1.0, "dung", "angry", "stand", flip=True, nod=8, arms=[(30, 40, 70, -30, "fist"), (40, 40, 60, 0, "fist")]))

def G_lop():
    """Ngạn thành thầy giáo làng đứng lớp, cô Thung đứng ở cửa mỉm cười."""
    lib.SCENE = "G"; TOD_MAP["G"] = "day"
    return (lop_hoc("day") + figure(560, 640, 1.0, "ngan_lon", "talk", "stand", arms=[(30, 40, 130, 20, "point")]) + figure(1000, 640, 0.95, "cothung", "smile", "stand", flip=True)
            + "".join(figure(140 + k * 220, 760, 0.5, "ngan_nho" if k % 2 else "halan_nho", "calm", "bust") for k in range(5)))

def H_simtralong():
    """Ngạn dẫn bé Trà Long đi giữa rừng sim, con bé cầm cành hoa sim."""
    lib.SCENE = "H"; TOD_MAP["H"] = "day"
    return rung_sim("day") + bui_sim(1050, 650, 1.0) + figure(560, 700, 1.0, "ngan_lon", "smile", "stand", arms=[(30, 40, 120, 170, "open")]) + figure(720, 700, 0.85, "tralong_nho", "smile", "stand", arms=[(30, 40, 90, 60, "simflower")])

def I_suoi():
    """Mùa hè: Ngạn và Trà Long thiếu nữ ngồi bên bờ suối Lá câu cá, cánh hoa trôi."""
    lib.SCENE = "I"; TOD_MAP["I"] = "day"
    return (sky_v("day") + lib.rect(0, 360, 1280, 360, "#8AA05A") + bui_sim(120, 420, 0.6) + bui_sim(1180, 430, 0.6) + suoi(590, "day")
            + figure(400, 590, 0.86, "tralong", "smile", "sit_cross") + figure(620, 590, 0.9, "ngan_lon", "calm", "sit_cross", arms=[(30, 40, 150, 90, "rod")])
            + "".join(lib.ell(300 + k * 170 + (tt() * 20) % 80, 640 + (k % 2) * 30, 7, 4, "#E0A8D8", 1.5) for k in range(5)))

def J_tangda():
    """Tảng đá cũ: Trà Long thiếu nữ ngồi tựa vào Ngạn; bóng mờ hai đứa trẻ năm xưa trên cùng tảng đá."""
    lib.SCENE = "J"; TOD_MAP["J"] = "dusk"
    return (rung_sim("dusk") + tang_da(640, 650, 1.3) + lib.g(lib.ell(1040, 180, 170, 110, "#F4EEDE", 3) + figure(990, 260, 0.42, "ngan_nho", "smile", "sit_cross") + figure(1090, 260, 0.4, "halan_nho", "smile", "sit_cross", flip=True), "", 0.75)
            + figure(580, 534, 0.88, "ngan_lon", "sad", "sit_cross") + figure(720, 534, 0.85, "tralong", "closed", "sit_cross", flip=True, nod=10))

def K_roilang():
    """Sáng sớm, Ngạn xách va li ra đầu làng, ngoái nhìn lại đồi sim."""
    lib.SCENE = "K"; TOD_MAP["K"] = "dawn"
    return rung_sim("dawn") + tre(140, 560, 300, tod="dawn") + nha_tranh(300, 560, 0.6, tod="dawn") + figure(820, 700, 1.0, "ngan_lon", "sad", "stand", flip=True, arms=[(30, 40, 40, 150, "valise")])

K = {"0_nhan_vat": CAST, "0b_mat_bieC": CAST2, "A_tang_da": A_dasim, "B_ba_noi": B_banoi, "C_cay_dan": C_dan, "D_truong_nu": D_truongnu,
     "E_dung": E_dung, "F_bai_co": F_baico, "G_thay_giao": G_lop, "H_rung_sim": H_simtralong, "I_suoi_la": I_suoi, "J_tang_da_cu": J_tangda, "K_roi_lang": K_roilang}
