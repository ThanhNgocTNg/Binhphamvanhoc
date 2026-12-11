# Mắt biếc — phân cảnh khớp TỪNG CÂU lời dẫn. Mỗi mục: (câu đầu, câu cuối, cỡ, mô tả, thời điểm, hàm vẽ).
# Quy tắc: tay cầm đồ vật vẽ đè lên đồ vật; đàn ghi ta dùng guitar() + near_arm(); xe máy: người lái nắm đúng ghi đông;
# nằm sập: x = tâm_sập + 175*s; đồ dài không xuyên qua người. Bình phẩm / chào / kết: người dẫn chuyện bên trái → nội dung x > 450.
# Không đặt chữ ở y > 560. Không nhắc tập khác của kênh. Chạy `python3 scenes_a.py` để sinh shots.py.
from helpers import *
import lib, math, minhhoa as M
S = {}

# ---------------- bối cảnh dựng sẵn ----------------
def LANG(tod="day", house=True):
    """Làng Đo Đo: lũy tre, nhà tranh, đồi sim xa."""
    o = sky_v(tod) + SH([(-20, 470), (400, 400), (900, 430), (1300, 390), (1300, 480), (-20, 480)], {"night": "#22302A", "dusk": "#6A6A40"}.get(tod, "#7A9050"), 0)
    o += "".join(bui_sim(100 + i * 170, 450 - (i % 2) * 20, 0.3, tod) for i in range(8)) + ground(470, tod=tod)
    o += tre(120, 480, 300, tod=tod) + tre(1170, 480, 260, tod=tod)
    if house: o += nha_tranh(330, 520, 0.7, tod=tod)
    return o
def NHA(tod="day"): return trong_nha_tranh(tod, door=True, bep_=False)
def NHAGIAU(tod="day"):
    """Phòng khách nhà bà cô ở phố, thập niên 70: tường sơn, sàn gạch bông, bộ ghế salon gỗ, tủ kính, quạt máy, đồng hồ treo."""
    o = lib.rect(0, 0, 1280, 720, "#E2D6BC") + lib.rect(0, 560, 1280, 160, "#B8A88A") + "".join(lib.rect(k * 80, 560, 78, 78, "#C8B898" if k % 2 else "#A89878", 0) for k in range(17))
    o += lib.rect(80, 200, 220, 340, "#6A4A2E", 5) + "".join(lib.rect(96, 220 + k * 100, 188, 86, "#B8C8C8", 3) for k in range(3))
    o += lib.rect(560, 120, 160, 120, "#F2ECDC", 5) + lib.circ(640, 180, 40, "#F8F4E8", 3) + ST([(640, 180), (640, 150)], 3) + ST([(640, 180), (664, 188)], 3)
    o += lib.rect(1040, 160, 180, 240, "#C8D8E0", 4) + "".join(lib.rect(1040 + k * 45, 160, 5, 240, "#6A4A2E", 0) for k in range(5))
    o += lib.rect(400, 560, 18, 120, "#6A6A6A", 2) + lib.circ(409, 520, 50, "#D8D8D0", 4) + "".join(ST([(409, 520), (409 + 40 * math.cos(tt() * 8 + k * 2.1), 520 + 40 * math.sin(tt() * 8 + k * 2.1))], 6, "#A8A8A0") for k in range(3))
    if tod == "night": o += lib.rect(0, 0, 1280, 720, "#101830", 0, 0.3)
    return o
def ghe_salon(x, y, w=360):
    """Ghế salon gỗ: mặt ngồi cao 84 (sit_bench y = y)."""
    return lib.rect(x - w / 2, y - 84, w, 22, "#7A4A2A", 4) + lib.rect(x - w / 2, y - 190, w, 106, "#8A5A3A", 5) + lib.rect(x - w / 2 - 20, y - 130, 26, 130, "#6A3A1E", 4) + lib.rect(x + w / 2 - 6, y - 130, 26, 130, "#6A3A1E", 4)
def PHONGTRO(tod="night"):
    """Phòng trọ đơn sơ: vách ván, giường sắt nhỏ, bàn học gỗ, đèn bàn, cửa sổ."""
    night = tod == "night"
    o = lib.rect(0, 0, 1280, 720, "#8A7A62" if not night else "#3E3830") + "".join(ST([(k * 70, 0), (k * 70, 560)], 2, None, 0.3) for k in range(19)) + lib.rect(0, 560, 1280, 160, "#6A5A46" if not night else "#2A2620")
    o += lib.rect(900, 160, 200, 180, "#C8D8E0" if not night else "#1A2232", 4) + ST([(1000, 160), (1000, 340)], 4) + ST([(900, 250), (1100, 250)], 4)
    o += lib.rect(80, 500, 340, 26, "#5A5A60", 3) + lib.rect(80, 420, 18, 200, "#5A5A60", 2) + lib.rect(402, 460, 18, 160, "#5A5A60", 2) + lib.rect(100, 480, 300, 22, "#E8E2D2", 2)
    if night: o += glow(640, 440, 300, "#FFD080", 0.3)
    return o
def ban_hoc(x, y, lamp=True):
    """Bàn học gỗ (mặt bàn cao 150) + đèn bàn."""
    o = lib.rect(x - 140, y - 150, 280, 18, "#7A5A38", 3) + lib.rect(x - 130, y - 132, 16, 132, "#5A3E26", 2) + lib.rect(x + 114, y - 132, 16, 132, "#5A3E26", 2)
    if lamp: o += ST([(x + 80, y - 150), (x + 80, y - 230), (x + 50, y - 250)], 5, "#3A3A3A") + SH([(x + 20, y - 262), (x + 70, y - 270), (x + 60, y - 236), (x + 30, y - 232)], "#2E5A4A", 3) + glow(x + 46, y - 220, 120, "#FFE0A0", 0.5)
    return o
def ghe(x, y):
    """Ghế đẩu gỗ, mặt ngồi cao 84."""
    return lib.rect(x - 40, y - 84, 80, 14, "#7A5A38", 3) + lib.rect(x - 34, y - 70, 10, 70, "#5A3E26", 2) + lib.rect(x + 24, y - 70, 10, 70, "#5A3E26", 2)
def vuon_rau(tod="dusk"):
    """Vườn rau dền sau nhà trọ: luống đất, rau dền đỏ tía."""
    o = sky_v(tod) + lib.rect(0, 420, 1280, 300, "#7A6A4A") + "".join(lib.rect(0, 470 + k * 70, 1280, 34, "#6A5A3A", 0) for k in range(4))
    o += "".join(lib.ell((i * 61) % 1280, 470 + (i % 4) * 70, 22, 16, "#9A3A5A" if i % 3 else "#6A8A3A", 2) for i in range(60))
    return o
def lo_co(x, y, s=1.0):
    """Ô lò cò vẽ phấn trên sân đất."""
    o = "".join(lib.rect(-60 + (k % 2) * 0, -k * 70, 120, 64, "none", 0) for k in range(1))
    cells = [(0, 0), (0, -70), (-60, -140), (60, -140), (0, -210), (-60, -280), (60, -280), (0, -350)]
    o = "".join(f'<rect x="{cx - 56}" y="{cy - 60}" width="112" height="62" fill="none" stroke="#F2ECDC" stroke-width="5" opacity="0.85"/>' for cx, cy in cells)
    return lib.g(o, f"translate({x},{y}) scale({s},{s * 0.35})")
def song_dem():
    """Sông đêm có con đò nhỏ và ánh trăng (ẩn dụ Trương Chi)."""
    o = sky_v("night") + trang(1000, 120) + lib.rect(0, 420, 1280, 300, "#1A2A3A") + "".join(ST([((i * 151) % 1280, 470 + (i * 29) % 220), ((i * 151) % 1280 + 40, 470 + (i * 29) % 220)], 2, "#6A7A9A", 0.5) for i in range(18))
    o += lib.g(SH([(-180, -30), (-120, 10), (120, 10), (190, -36), (150, -10), (-150, -10)], "#3A2E22", 3.5), f"translate(760,{560 + 4 * math.sin(tt() * 1.5)})")
    return o
def giay(col="#EDE4D2"):
    return lib.rect(0, 0, 1280, 720, col) + "".join(ST([(0, 90 + k * 80), (1280, 84 + k * 80)], 2, "#C8B898", 0.35) for k in range(8))
def bubble(x, y, w, h, body=""):
    return SH([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], "#F4EEDE", 3) + "".join(lib.circ(x - w / 2 + 20 - i * 18, y + h / 2 + 16 + i * 14, 8 - i * 2, "#F4EEDE", 2.5) for i in range(3)) + body
def sach(x, y, s=1.0, title="Mắt biếc", col="#3E6A7A", open_=False):
    if open_:
        o = SH([(-200, -120), (0, -100), (200, -120), (200, 120), (0, 140), (-200, 120)], "#F2ECDC", 4) + ST([(0, -100), (0, 140)], 3)
        o += "".join(ST([(-180, -80 + k * 26), (-20, -70 + k * 26)], 2, None, 0.4) + ST([(20, -70 + k * 26), (180, -80 + k * 26)], 2, None, 0.4) for k in range(8))
    else:
        o = lib.rect(-120, -160, 240, 320, col, 5) + lib.rect(-120, -160, 26, 320, M._mix(col, "#000000", 0.3), 3) + lib.text(14, -50, title, 32, "#F2E6C8", bold=True) + lib.text(14, -10, "Nguyễn Nhật Ánh", 16, "#E8D8B0")
        o += lib.g(bui_sim(0, 0, 0.6), "translate(14,110)")
    return lib.g(o, f"translate({x},{y}) scale({s})")
def mat_bieC(x, y, s=1.0, child=False):
    """Đôi mắt biếc cận cảnh (một mắt to): tròng xanh biếc, hàng mi."""
    o = SH([(-200, 0), (-100, -80), (60, -86), (200, -10), (90, 60), (-90, 60)], "#F6F0E2", 6)
    o += lib.circ(0, -10, 72, "#3E8AA8", 0) + lib.circ(0, -10, 34, "#141820", 0) + lib.circ(-24, -34, 14, "#FFFFFF", 0)
    o += "".join(ST([(-150 + k * 60, -60 - (k % 2) * 6), (-170 + k * 66, -120)], 6) for k in range(6)) + ST([(-200, 0), (-100, -80), (60, -86), (200, -10)], 9)
    return lib.g(o, f"translate({x},{y}) scale({s})")
def dong_ho_cat(x, y, s=1.0, frac=0.5):
    o = SH([(-80, -200), (80, -200), (10, 0), (80, 200), (-80, 200), (-10, 0)], "#E8F0F0", 4, op=0.6)
    o += SH([(-70 * frac, -190 + 180 * (1 - frac)), (70 * frac, -190 + 180 * (1 - frac)), (6, -6), (-6, -6)], "#D8B060", 2)
    o += SH([(-70, 190), (70, 190), (60 * (1 - frac) + 10, 190 - 160 * (1 - frac)), (-60 * (1 - frac) - 10, 190 - 160 * (1 - frac))], "#D8B060", 2)
    o += lib.rect(-100, -220, 200, 22, "#5A3E26", 3) + lib.rect(-100, 200, 200, 22, "#5A3E26", 3)
    return lib.g(o, f"translate({x},{y}) scale({s})")
def cay_bat_re(x, y, s=1.0):
    """Ẩn dụ: cái cây bị bật rễ, rễ lơ lửng."""
    o = SH([(-14, 0), (14, 0), (10, -220), (-10, -220)], "#6A5434", 3) + "".join(lib.ell(dx, -240 + dy, 70, 44, "#5A7A44", 3) for dx, dy in ((-50, 10), (40, 0), (0, -40)))
    o += "".join(ST([(0, 0), (-60 + k * 30, 40 + (k % 2) * 30), (-80 + k * 36, 90)], 4, "#6A5434") for k in range(5))
    return lib.g(o, f"translate({x},{y + 6 * math.sin(tt())}) scale({s})")
def guitar_seat(x, y, s, who="ngan", expr="sad", pose="sit_cross", strum=True):
    """Người ngồi ôm đàn: thân đàn trên đùi, tay xa bấm cần, tay gần gảy dây (đè lên đàn)."""
    g, (nx, ny), (sx, sy) = guitar(x + 40 * s, y - 60 * s, s, -16)
    top = y - 193.6 * s
    return figure(x, y, s, who, expr, pose, arms=[(30, 40, 0, 0, "none"), (40, 40, (nx - x) / s, (ny - top) / s, "open")]) + g + M.near_arm(sx - 10, sy + (4 * math.sin(tt() * 8) if strum else 0))
def yamaha(bx=820, by=700, bs=1.25, ex_d="sly", ex_h="smile", rider2="halan"):
    """Dũng chở người ngồi sau trên Yamaha (hướng sang trái): tay gần của Dũng nắm đúng ghi đông."""
    o = xe_may(bx, by, bs, flip=True)
    o += figure(bx - 30, by - 70, 0.9, "dung", ex_d, "sit_bench", flip=True, arms=[(30, 40, 0, 0, "none"), (40, 40, 150, 80, "fist")]) + M.near_arm(bx - 110 * bs, by - 200 * bs, "fist")
    if rider2: o += figure(bx + 110, by - 66, 0.86, rider2, ex_h, "sit_bench", flip=True, arms=[(30, 40, 90, 110, "open")])
    return o
def xe_ba_ngan(bx=700, by=700, bs=1.2):
    """Xe gắn máy cũ của ba Ngạn: Ngạn lái, Hà Lan ngồi sau, đi về làng."""
    o = xe_may(bx, by, bs, flip=True, col="#6A7A6A")
    o += figure(bx - 30, by - 70, 0.85, "ngan", "smile", "sit_bench", flip=True, arms=[(30, 40, 0, 0, "none"), (40, 40, 150, 80, "fist")]) + M.near_arm(bx - 110 * bs, by - 200 * bs, "fist")
    o += figure(bx + 110, by - 66, 0.84, "halan", "smile", "sit_bench", flip=True, arms=[(30, 40, 90, 110, "open")])
    return o
def dap_xe(x, y, who, expr="calm", s=0.95, col="#3A5A7A"):
    """Người đạp xe đạp sang trái: ngồi yên, tay gần nắm ghi đông."""
    o = xe_dap(x, y, 0.85 * s / 0.95, flip=True, col=col)
    o += figure(x + 10, y - 64, 0.85 * s, who, expr, "sit_bench", flip=True, arms=[(30, 40, 0, 0, "none"), (40, 40, 140, 90, "fist")]) + M.near_arm(x - 80 * s, y - 165 * s, "fist")
    return o

# ---------------- PHÂN CẢNH ----------------
PLAN = [
# 1 Mở đầu
(1, 1, "Toàn", "Đồi sim tím, người đàn ông đứng nhìn xa về phía làng", "day",
 lambda: rung_sim("day") + figure(640, 700, 1.0, "ngan_lon", "sad", "stand")),
(2, 2, "Trung", "Ngạn và Hà Lan nhỏ nhảy lò cò; rồi Hà Lan áo dài ngồi sau Yamaha đi xa", "day",
 lambda: LANG() + lo_co(640, 690, 1.2) + figure(560, 690, 0.62, "ngan_nho", "smile", "stand") + figure(720, 690 - 30 * abs(math.sin(tt() * 3)), 0.6, "halan_nho", "smile", "stand", flip=True)),
(3, 4, "Trung", "Ngạn thầy giáo dắt tay bé Trà Long qua ngõ làng", "day",
 lambda: LANG() + figure(560, 700, 1.0, "ngan_lon", "calm", "stand", arms=[(30, 40, 120, 170, "open")]) + figure(720, 700, 0.85, "tralong_nho", "smile", "stand")),
(5, 6, "Cận", "Cận mặt Trà Long thiếu nữ, đôi mắt biếc giống mẹ", "day",
 lambda: rung_sim("day") + figure(640, 720, 1.15, "tralong", "calm", "bust")),
(7, 7, "Trung", "Trà Long nhìn Ngạn trìu mến; Ngạn quay đi", "dusk",
 lambda: rung_sim("dusk") + figure(520, 700, 1.0, "ngan_lon", "sad", "stand", flip=True) + figure(760, 700, 0.95, "tralong", "smile", "stand", flip=True)),
(8, 8, "Trung", "Sáng sớm, Ngạn xách va li ra đầu làng", "dawn",
 lambda: rung_sim("dawn") + tre(140, 560, 300, tod="dawn") + nha_tranh(300, 560, 0.6, tod="dawn") + figure(840 - tt() * 14, 700, 1.0, "ngan_lon", "sad", "stand", flip=True, arms=[(30, 40, 40, 150, "valise")])),
(9, 10, "Trung", "Cuốn Mắt biếc trên bàn gỗ; nhãn câu hỏi", "day",
 lambda: lib.rect(0, 0, 1280, 720, "#5A4430") + sach(640, 330, 1.1) + label(640, 80, "vì sao Ngạn bỏ đi đúng lúc được yêu?", 26)),
# 2 Giới thiệu
(11, 11, "Trung", "Lời chào kênh trên nền đồi sim", "day",
 lambda: rung_sim("day") + label(860, 110, "Bình phẩm văn học · Mắt biếc", 26)),
(12, 13, "Trung", "Bản đồ vẽ tay: Đo Đo, Thăng Bình, Quảng Nam; chồng sách", "day",
 lambda: giay() + SH([(560, 140), (760, 100), (900, 220), (880, 420), (700, 520), (580, 400)], "#C8D8B0", 4) + lib.circ(740, 300, 10, "#B83A2A", 3) + label(740, 560 - 20, "Đo Đo · Quảng Nam · 1955", 22)
         + "".join(lib.rect(960, 470 - k * 34, 200, 30, ["#8A3A2A", "#3E6A7A", "#C89A3A", "#5A7A44"][k % 4], 3) for k in range(6)) + label(1060, 210, "gần 100 đầu sách", 20)),
(14, 15, "Toàn", "Làng Đo Đo: đồi sim tím, con suối, mái nhà nép dưới lũy tre", "day",
 lambda: LANG() + suoi(600, "day")),
(16, 16, "Trung", "Cuốn Mắt biếc và nhãn 1990", "day",
 lambda: giay() + sach(860, 320, 1.0) + label(860, 540, "in lần đầu 1990", 22)),
(17, 19, "Trung", "Rạp chiếu: màn ảnh có đôi mắt biếc, hàng ghế; nhãn phim 2019 / sách gốc", "night",
 lambda: lib.rect(0, 0, 1280, 720, "#1E1A20") + lib.rect(460, 100, 700, 360, "#E8DCC0", 4) + mat_bieC(810, 290, 0.9) + "".join(lib.ell(480 + k * 90 + (r % 2) * 40, 560 + r * 60, 40, 30, "#2A2228", 3) for k in range(8) for r in range(3)) + label(810, 70, "phim 2019 · hôm nay đi theo sách gốc", 22)),
# 3 Lưu ý
(20, 21, "Trung", "Cuốn sách mở dưới đèn; nhãn lưu ý", "night",
 lambda: PHONGTRO("night") + ban_hoc(860, 700) + sach(820, 520, 0.5, open_=True) + label(860, 120, "kể toàn bộ truyện, kể cả đoạn kết", 24)),
(22, 22, "Trung", "Ô bình luận trên nền đồi sim", "day",
 lambda: rung_sim("day") + bubble(860, 280, 460, 190, lib.text(860, 270, "Bạn nghĩ sao?", 40, INK, bold=True) + lib.text(860, 325, "Để lại bình luận nhé", 24, "#6A4A2E"))),
# 4 Cậu bé không có bạn gái
(23, 24, "Trung", "Ngạn nhỏ ngồi một mình ở sân, chơi một mình", "day",
 lambda: LANG() + figure(640, 700, 0.75, "ngan_nho", "sad", "squat")),
(25, 26, "Trung", "Bà nội nằm trên sập, nhai trầu, phe phẩy quạt mo cau", "day",
 lambda: NHA() + sap(520, 690, 460) + figure(700, 624, 0.82, "banoi", "smile", "lie", arms=[(30, 40, 110, 70 + 10 * math.sin(tt() * 3), "fan"), (40, 40, 20, 160, "open")])),
(27, 27, "Trung", "Ngạn nhỏ mếu máo chạy đến bên sập của bà", "day",
 lambda: NHA() + sap(520, 690, 460) + figure(700, 624, 0.82, "banoi", "worry", "lie", arms=[(30, 40, 110, 70, "fan"), (40, 40, 20, 160, "open")]) + figure(880, 700, 0.62, "ngan_nho", "cry", "stand", flip=True)),
(28, 30, "Trung", "Bà ngồi trên sập kể chuyện, Ngạn nhỏ nằm nghiêng bên cạnh nghe say sưa", "day",
 lambda: NHA() + sap(560, 690, 520) + figure(820, 624, 0.6, "ngan_nho", "smile", "lie") + figure(380, 690, 0.84, "banoi", "talk", "sit_bench", arms=[(30, 40, 110, 70, "fan")])),
(31, 31, "Trung", "Hà Lan nhỏ xuất hiện ở ngõ, Ngạn nhỏ ngẩn ra nhìn", "day",
 lambda: LANG() + figure(480, 700, 0.62, "ngan_nho", "shock", "stand") + figure(800, 700, 0.6, "halan_nho", "smile", "stand", flip=True)),
(32, 32, "Đặc tả", "Cận đôi mắt biếc của Hà Lan nhỏ", "day",
 lambda: rung_sim("day") + mat_bieC(640, 320, 1.6)),
# 5 Tuổi thơ ở Đo Đo
(33, 33, "Trung", "Lớp học trường làng: cô Thung đứng bảng, Ngạn và Hà Lan ngồi chung bàn đầu", "day",
 lambda: lop_hoc("day", kid=False) + figure(640, 600, 0.95, "cothung", "talk", "stand", arms=[(30, 40, 120, 30, "point")]) + lib.rect(200, 600, 320, 20, "#7A5A38", 3)
         + figure(300, 760, 0.55, "ngan_nho", "calm", "bust") + figure(420, 760, 0.55, "halan_nho", "calm", "bust")),
(34, 34, "Trung", "Hai đứa đi học trên đường làng, cặp sách trong tay", "day",
 lambda: LANG() + figure(560 - tt() * 10, 700, 0.62, "ngan_nho", "smile", "stand", flip=True, arms=[(30, 40, 60, 140, "book")]) + figure(680 - tt() * 10, 700, 0.6, "halan_nho", "talk", "stand", flip=True)),
(35, 35, "Trung", "Ngạn đánh bi với đám con trai trên sân", "day",
 lambda: LANG(house=False) + figure(520, 700, 0.62, "ngan_nho", "focus", "squat", arms=[(30, 40, 130, 150, "open")]) + figure(780, 700, 0.6, "ngan_nho", "smile", "squat", flip=True) + "".join(lib.circ(600 + k * 30, 690, 7, ["#C83A2A", "#3A6AC8", "#E8C040"][k % 3], 2) for k in range(4))),
(36, 37, "Trung", "Ngạn nhảy lò cò cùng Hà Lan; Hà Lan chống nạnh dọa nghỉ chơi", "day",
 lambda: LANG() + lo_co(560, 690, 1.2) + figure(560, 690 - 30 * abs(math.sin(tt() * 3)), 0.62, "ngan_nho", "worry", "stand") + figure(820, 690, 0.6, "halan_nho", "angry", "stand", flip=True)),
(38, 39, "Trung", "Ngạn bưng ly nước đi, nước sóng sánh đổ bớt", "day",
 lambda: lop_hoc("day", kid=False) + figure(560, 700, 0.66, "ngan_nho", "worry", "stand", arms=[(30, 40, 100, 110, "cup")]) + "".join(lib.circ(640 + k * 8, 690 - k * 4, 4, "#8AB8D0", 0, 0.8) for k in range(3))),
(40, 40, "Trung", "Hà Lan đỡ ly nước, mắt sáng ngời, đặt lên bàn cô Thung", "day",
 lambda: lop_hoc("day", kid=False) + figure(420, 700, 0.62, "ngan_nho", "smile", "stand") + figure(620, 700, 0.62, "halan_nho", "smile", "stand", arms=[(30, 40, 100, 110, "cup")]) + lib.rect(800, 600, 260, 20, "#7A5A38", 3) + figure(1000, 700, 0.9, "cothung", "smile", "stand", flip=True)),
(41, 41, "Trung", "Hai đứa hái sim trong rừng sim", "day",
 lambda: rung_sim("day") + bui_sim(640, 640, 1.2) + figure(480, 700, 0.62, "ngan_nho", "smile", "stand", arms=[(30, 40, 130, 70, "open")]) + figure(820, 700, 0.6, "halan_nho", "smile", "stand", flip=True, arms=[(30, 40, 110, 80, "simflower")])),
(42, 43, "Trung", "Trên tảng đá cũ: Ngạn kể chuyện, Hà Lan nghe say sưa", "day",
 lambda: rung_sim("day") + tang_da(640, 640, 1.2) + bui_sim(220, 650, 0.9) + bui_sim(1080, 660, 1.0)
         + figure(570, 532, 0.62, "ngan_nho", "talk", "sit_cross", arms=[(30, 40, 110, 60, "open")]) + figure(720, 532, 0.6, "halan_nho", "shock", "sit_cross", flip=True)),
(44, 44, "Đặc tả", "Đôi mắt biếc dưới tán sim tím", "day",
 lambda: rung_sim("day") + "".join(bui_sim(200 + k * 220, 160, 0.8) for k in range(5)) + figure(640, 740, 1.3, "halan_nho", "calm", "bust")),
# 6 Lời của bà nội
(45, 45, "Trung", "Bà nội xoa đầu Hà Lan nhỏ, mỉm cười", "day",
 lambda: LANG() + figure(560, 700, 0.84, "banoi", "smile", "stand", arms=[(30, 40, 120, 130, "open")]) + figure(720, 700, 0.6, "halan_nho", "smile", "stand", flip=True)),
(46, 46, "Trung", "Bà nội ngồi trên sập nhìn theo Hà Lan chạy ra ngõ, mặt trầm ngâm", "dusk",
 lambda: NHA("dusk") + sap(420, 690, 380) + figure(420, 690, 0.84, "banoi", "worry", "sit_bench") + figure(900 + tt() * 20, 700, 0.6, "halan_nho", "smile", "stand")),
(47, 48, "Trung", "Ngạn nhỏ gãi đầu ngơ ngác, rồi ngắm Hà Lan", "day",
 lambda: LANG() + figure(520, 700, 0.62, "ngan_nho", "think", "stand", arms=[(30, 40, 30, -10, "open")]) + figure(780, 700, 0.6, "halan_nho", "smile", "stand", flip=True)),
(49, 50, "Trung", "Ẩn dụ: con đường làng dẫn ra phố xa, bóng mây đen treo phía trên", "dusk",
 lambda: LANG("dusk") + SH([(560, 720), (720, 720), (680, 470), (660, 470)], "#C8A878", 0) + lib.ell(670, 140, 220, 60, "#4A4A52", 0, 0.6) + figure(660, 520, 0.4, "halan_nho", "calm", "stand", flip=True)),
# 7 Bình phẩm 1
(51, 51, "Trung", "Người dẫn chuyện; cuốn sách mở ở trang tuổi thơ", "day",
 lambda: giay() + sach(860, 330, 1.0, open_=True) + bui_sim(780, 300, 0.4)),
(52, 53, "Trung", "Người dẫn chuyện; làng Đo Đo trong một khung tròn sáng như khu vườn", "day",
 lambda: giay("#3A3A40") + '<clipPath id="vuon"><circle cx="860" cy="300" r="240"/></clipPath>' + f'<g clip-path="url(#vuon)">{lib.g(LANG(), "translate(540,60) scale(0.5)")}</g>' + lib.circ(860, 300, 240, "none", 6) + label(860, 545, "khu vườn địa đàng", 22)),
(54, 56, "Trung", "Người dẫn chuyện; hai đứa trẻ cao bằng nhau đứng trên cán cân thăng bằng", "day",
 lambda: giay() + ST([(640, 420), (1080, 420)], 8, "#6A4A2E") + SH([(840, 420), (880, 420), (860, 520)], "#6A4A2E", 3) + figure(700, 420, 0.5, "ngan_nho", "smile", "stand") + figure(1020, 420, 0.5, "halan_nho", "smile", "stand", flip=True)),
(57, 59, "Trung", "Người dẫn chuyện; khu vườn tròn rạn vỡ, một người lớn đứng ngoài nhìn vào", "dusk",
 lambda: giay("#3A3A40") + lib.circ(800, 300, 210, "#E8E0C8", 6, 0.6) + ST([(700, 110), (780, 260), (760, 420)], 6, "#1A1A1A") + figure(1110, 690, 0.8, "ngan_lon", "sad", "stand", flip=True)),
# 8 Lên thành phố
(60, 60, "Toàn", "Phố thị thập niên 70; nhãn lên thành phố", "day",
 lambda: pho("day") + label(640, 80, "hết tiểu học · lên thành phố", 24)),
(61, 62, "Trung", "Phòng khách nhà bà cô giàu có; bà cô ngồi salon, Hà Lan đứng bên", "day",
 lambda: NHAGIAU() + ghe_salon(640, 690, 360) + figure(600, 690, 0.9, "baco", "smile", "sit_bench") + figure(880, 700, 0.9, "halan", "smile", "stand", flip=True)),
(63, 64, "Trung", "Bà cô trao cho Hà Lan đôi giày mới, hộp quà; Hà Lan vui", "day",
 lambda: NHAGIAU() + figure(520, 700, 0.9, "baco", "smile", "stand", arms=[(30, 40, 130, 100, "packet")]) + figure(780, 700, 0.9, "halan", "smile", "stand", flip=True, arms=[(30, 40, 110, 100, "open")])),
(65, 65, "Trung", "Ngạn trong phòng trọ đơn sơ, ngồi học bên bàn", "night",
 lambda: PHONGTRO("night") + ban_hoc(700, 700) + ghe(560, 700) + figure(560, 700, 0.95, "ngan", "focus", "sit_bench", arms=[(30, 40, 150, 70, "pen")])),
(66, 66, "Trung", "Ngạn theo bà cụ chủ trọ hái rau dền ngoài vườn, bà than vãn", "dusk",
 lambda: vuon_rau("dusk") + figure(520, 700, 0.95, "ngan", "tired", "squat", arms=[(30, 40, 130, 150, "open")]) + figure(800, 700, 0.84, "banamtu", "talk", "stand", flip=True)),
(67, 67, "Trung", "Cuối tuần, Ngạn chở Hà Lan trên xe gắn máy cũ của ba về làng", "dusk",
 lambda: LANG("dusk", house=False) + xe_ba_ngan(700, 700, 1.2)),
(68, 69, "Trung", "Hà Lan đạp chiếc xe đạp mới đi trước; Ngạn đứng bên xe gắn máy nhìn theo", "day",
 lambda: pho("day") + dap_xe(520 - tt() * 30, 690, "halan", "smile") + xe_may(1000, 700, 1.0, col="#6A7A6A") + figure(900, 700, 0.95, "ngan", "sad", "stand", flip=True)),
(70, 71, "Cận", "Cận bánh xe đạp lăn đi; vết nứt vẽ ngang khung hình", "day",
 lambda: pho("day") + xe_dap(640 - tt() * 40, 700, 1.6, flip=True) + ST([(0, 360), (400, 330), (560, 400), (900, 340), (1280, 380)], 5, "#1A1A1A", 0.7)),
# 9 Chàng Trương Chi
(72, 72, "Trung", "Ngạn ngồi một mình bên cửa sổ phòng trọ, nhớ Hà Lan", "night",
 lambda: PHONGTRO("night") + figure(900, 700, 0.95, "ngan", "sad", "stand", flip=True) + figure(640, 300, 0.5, "halan", "smile", "bust", op=0.35)),
(73, 73, "Cận", "Ngạn ngồi bàn chép thơ vào cuốn sổ tay", "night",
 lambda: PHONGTRO("night") + ban_hoc(700, 700) + ghe(560, 700) + figure(560, 700, 0.95, "ngan", "focus", "sit_bench", arms=[(30, 40, 150, 70, "pen"), (40, 40, 140, 80, "notebook")])),
(74, 74, "Trung", "Ngạn đứng ôm cây đàn ghi ta mới mua, ngắm nghía", "day",
 lambda: PHONGTRO("day") + figure(640, 700, 1.0, "ngan", "smile", "stand", arms=[(30, 40, 120, 120, "open"), (40, 40, 210, 70, "guitar")])),
(75, 75, "Trung", "Đêm, Ngạn ngồi trước hiên nhà trọ ôm đàn gảy", "night",
 lambda: hien_tro("night") + guitar_seat(560, 600, 0.95)),
(76, 77, "Trung", "Bà cụ chủ nhà ló đầu ra cửa lắc đầu; Ngạn cười", "night",
 lambda: hien_tro("night") + guitar_seat(460, 600, 0.95, expr="smile", strum=False) + figure(900, 600, 0.84, "banamtu", "worry", "stand", flip=True, nod=6 * math.sin(tt() * 4))),
(78, 78, "Toàn", "Ẩn dụ Trương Chi: con đò nhỏ trên sông đêm dưới trăng, lầu son xa trên bờ", "night",
 lambda: song_dem() + figure(760, 556, 0.7, "ngan", "sad", "stand") + lib.rect(160, 220, 160, 200, "#8A3A2A", 4) + lib.poly([(140, 220), (240, 160), (340, 220)], "#5A2A1E") + lib.rect(200, 280, 80, 60, "#E8C070", 3)),
(79, 79, "Trung", "Cổng trường Nữ, nữ sinh áo dài trắng", "day",
 lambda: pho("day") + cong_truong_nu(640, 560) + figure(300, 690, 0.9, "halan", "calm", "stand") + figure(980, 690, 0.88, "bichhoang", "smile", "stand", flip=True)),
(80, 80, "Trung", "Ngạn đứng lóng ngóng bên xe đạp trước cổng trường chờ", "dusk",
 lambda: pho("dusk") + cong_truong_nu(520, 560) + xe_dap(1040, 690, 0.8, flip=True) + figure(1120, 690, 0.95, "ngan", "worry", "stand", flip=True, nod=4 * math.sin(tt() * 2))),
(81, 81, "Toàn", "Hà Lan đạp xe phía trước, Ngạn đạp xe lẽo đẽo phía sau cách xa", "dusk",
 lambda: pho("dusk") + dap_xe(360 - tt() * 20, 690, "halan", "calm", 0.8) + dap_xe(1040 - tt() * 20, 690, "ngan", "worry", 0.8)),
(82, 82, "Trung", "Xa cổng trường, Ngạn đạp lên đi song song với Hà Lan", "dusk",
 lambda: LANG("dusk", house=False) + dap_xe(520, 690, "halan", "smile", 0.85) + dap_xe(820, 700, "ngan", "smile", 0.85)),
# 10 Bình phẩm 2
(83, 84, "Trung", "Người dẫn chuyện; hai chiếc xe đạp trên con đường dài, khoảng cách như vạch kẻ", "day",
 lambda: giay() + dap_xe(640, 560, "halan", "calm", 0.6) + dap_xe(1100, 560, "ngan", "worry", 0.6) + "".join(ST([(720 + k * 40, 590), (740 + k * 40, 590)], 4, "#8A2A1E") for k in range(8))),
(85, 86, "Trung", "Người dẫn chuyện; cuốn sổ chép thơ và mặt nạ Trương Chi", "day",
 lambda: giay() + lib.g(M._prop("notebook", 0, 0, 0, lambda u, v: (u, v))[0], "translate(760,360) scale(3)") + label(1040, 260, "thơ của người khác", 20) + label(1040, 440, "vai Trương Chi", 20)),
(87, 88, "Trung", "Người dẫn chuyện; cây đàn, cuốn sổ, cổng trường đặt trong khung kính", "day",
 lambda: giay() + lib.rect(560, 120, 600, 400, "#E8F0F4", 5, 0.5) + guitar(700, 360, 0.7, -10)[0] + lib.g(M._prop("notebook", 0, 0, 0, lambda u, v: (u, v))[0], "translate(900,400) scale(1.8)") + lib.g(cong_truong_nu(0, 0), "translate(1060,430) scale(0.3)")),
(89, 89, "Trung", "Người dẫn chuyện; Ngạn đứng ngoài một vòng tròn, Hà Lan đứng trong", "day",
 lambda: giay() + lib.circ(1000, 470, 170, "none", 5) + figure(1000, 600, 0.6, "halan", "calm", "stand", flip=True) + figure(660, 690, 0.8, "ngan", "worry", "stand")),
(90, 92, "Trung", "Người dẫn chuyện; nhiều cậu học trò mười lăm tuổi đứng ngập ngừng; một người lớn vẫn mang dáng học trò", "day",
 lambda: giay() + "".join(lib.g(figure(560 + k * 120, 600, 0.5, "ngan", "worry", "stand"), "", 0.4) for k in range(4)) + figure(1080, 690, 0.8, "ngan_lon", "worry", "stand", flip=True)),
# 11 Dũng
(93, 94, "Trung", "Dũng dựng chiếc Yamaha đỏ trước cổng, áo sơ mi màu, tóc dài, tự tin", "day",
 lambda: pho("day") + xe_may(500, 700, 1.15) + figure(780, 700, 1.0, "dung", "sly", "stand", flip=True, arms=[(30, 40, 60, 150, "open")])),
(95, 95, "Trung", "Dũng đứng giữa hai cô gái cười nói", "day",
 lambda: pho("day") + figure(480, 700, 0.9, "bichhoang", "smile", "stand") + figure(680, 700, 1.0, "dung", "sly", "stand", arms=[(30, 40, 130, 60, "open")]) + figure(880, 700, 0.9, "halan_lon", "smile", "stand", flip=True)),
(96, 96, "Cận", "Hà Lan nhìn Dũng, má ửng hồng", "day",
 lambda: pho("day") + figure(480, 720, 1.0, "halan", "smile", "bust") + figure(900, 720, 1.0, "dung", "sly", "bust", flip=True)),
(97, 98, "Trung", "Dũng chở Hà Lan trên Yamaha qua phố đêm; Ngạn đứng bên đường nhìn theo", "night",
 lambda: pho("night") + figure(220, 600, 0.95, "ngan", "sad", "stand") + yamaha(840 - tt() * 20, 700)),
(99, 100, "Trung", "Dũng chở cô gái khác; Hà Lan đứng một mình bên đường", "night",
 lambda: pho("night") + figure(300, 600, 0.9, "halan", "sad", "stand") + yamaha(860, 700, rider2="bichhoang")),
(101, 101, "Trung", "Hà Lan ngồi khóc trên bậc thềm; Ngạn đứng xa, tay siết lại", "night",
 lambda: hien_tro("night") + figure(420, 600, 0.9, "halan", "cry", "squat") + figure(900, 600, 0.95, "ngan", "sad", "stand", flip=True, arms=[(30, 40, 60, 150, "fist")])),
# 12 Trận đánh
(102, 103, "Trung", "Bãi cỏ vắng ngoại ô gần cầu đá lúc chiều: Ngạn và Dũng đến", "dusk",
 lambda: bai_co("dusk") + figure(520, 690, 1.0, "ngan", "stern", "stand") + figure(880, 690, 1.0, "dung", "smile", "stand", flip=True)),
(104, 105, "Trung", "Ngạn chỉ tay trách; Dũng khoanh tay cười cợt", "dusk",
 lambda: bai_co("dusk") + figure(540, 690, 1.0, "ngan", "angry", "stand", arms=[(30, 40, 160, 60, "point")]) + figure(860, 690, 1.0, "dung", "sly", "stand", flip=True, arms=[(30, 40, 60, 110, "open"), (40, 40, 70, 100, "open")])),
(106, 107, "Trung", "Ngạn lao vào đấm Dũng (không máu)", "dusk",
 lambda: bai_co("dusk") + figure(600, 690, 1.0, "ngan", "angry", "stand", nod=-6, arms=[(30, 40, 200, -10 + 10 * math.sin(tt() * 6), "fist"), (40, 40, 90, 90, "fist")]) + figure(830, 690, 1.0, "dung", "angry", "stand", flip=True, nod=8, arms=[(30, 40, 70, -30, "fist"), (40, 40, 60, 0, "fist")])),
(108, 108, "Trung", "Dũng thủ thế võ karate, Ngạn vụng về", "dusk",
 lambda: bai_co("dusk") + figure(540, 690, 1.0, "ngan", "worry", "stand", arms=[(30, 40, 110, 70, "fist")]) + figure(860, 690, 1.0, "dung", "stern", "stand", flip=True, arms=[(30, 40, 150, 20, "open"), (40, 40, 90, 60, "fist")])),
(109, 109, "Trung", "Trời tối, Ngạn nằm ngửa trên cỏ dưới trời sao; Dũng đứng nhìn ngạc nhiên", "night",
 lambda: bai_co("night") + "".join(lib.circ((i * 137) % 1280, (i * 53) % 300, 2, "#F2ECD8", 0, 0.8) for i in range(30)) + figure(700, 680, 0.95, "ngan", "tired", "lie") + figure(1000, 690, 0.95, "dung", "shock", "stand", flip=True)),
(110, 111, "Trung", "Ngạn mặt có vết bầm nói với mọi người là bị xe đụng; Hà Lan hỏi", "day",
 lambda: PHONGTRO("day") + figure(520, 700, 0.95, "ngan", "smile", "stand", arms=[(30, 40, 60, -10, "open")]) + lib.ell(470, 450, 14, 10, "#7A5A8A", 0, 0.6) + figure(820, 700, 0.9, "halan", "shock", "stand", flip=True)),
(112, 113, "Cận", "Hà Lan cầm chai dầu xoa lên vết bầm cho Ngạn; Ngạn chợt sững lại", "day",
 lambda: PHONGTRO("day") + figure(520, 720, 1.05, "ngan", "sad", "bust") + figure(860, 720, 1.0, "halan", "worry", "bust", flip=True, arms=[(30, 40, 130, 20, "packet")])),
# 13 Bình phẩm 3
(114, 115, "Trung", "Người dẫn chuyện; Hà Lan đứng giữa: một bên Ngạn với cây đàn, một bên Dũng với xe máy", "day",
 lambda: giay() + figure(640, 690, 0.75, "ngan", "sad", "stand") + figure(860, 690, 0.75, "halan", "think", "stand") + figure(1080, 690, 0.75, "dung", "sly", "stand", flip=True)),
(116, 118, "Trung", "Người dẫn chuyện; cái cây bị bật rễ khỏi đất làng, mẹ Hà Lan đứng nhìn", "day",
 lambda: giay() + cay_bat_re(820, 420, 1.0) + figure(1100, 690, 0.8, "bahn", "sad", "stand", flip=True)),
(119, 121, "Trung", "Người dẫn chuyện; một bên đồi sim, một bên phố đèn; Hà Lan quay về phía phố", "night",
 lambda: '<clipPath id="trai"><rect x="450" y="0" width="415" height="720"/></clipPath><clipPath id="phai"><rect x="865" y="0" width="415" height="720"/></clipPath>' + f'<g clip-path="url(#trai)">{rung_sim("day")}</g><g clip-path="url(#phai)">{pho("night")}</g>' + ST([(865, 0), (865, 720)], 5) + figure(865, 690, 0.8, "halan", "smile", "stand")),
(122, 125, "Trung", "Người dẫn chuyện; Ngạn giấu mặt sau cây đàn, lời không nói thành bong bóng trống", "night",
 lambda: hien_tro("night") + guitar_seat(820, 600, 0.95, strum=False) + bubble(1060, 200, 220, 120)),
(126, 127, "Trung", "Người dẫn chuyện; Hà Lan đứng một mình dưới mưa đèn phố", "night",
 lambda: pho("night") + rain(40) + figure(860, 690, 0.95, "halan_lon", "sad", "stand")),
# 14 Hà Lan có con
(128, 130, "Trung", "Phòng học trống chỗ ngồi của Hà Lan; nhãn mười bảy tuổi", "day",
 lambda: lop_hoc("day", kid=False) + lib.rect(300, 600, 680, 20, "#7A5A38", 3) + figure(420, 760, 0.55, "bichhoang", "calm", "bust") + label(780, 470, "chỗ của Hà Lan bỏ trống", 20)),
(131, 132, "Trung", "Bà cô ngồi salon kể chuyện, Ngạn ngồi nghe sững sờ", "day",
 lambda: NHAGIAU() + ghe_salon(500, 690, 300) + figure(480, 690, 0.9, "baco", "worry", "sit_bench", arms=[(30, 40, 130, 70, "open")]) + ghe(860, 700) + figure(860, 700, 0.95, "ngan", "shock", "sit_bench", flip=True)),
(133, 134, "Cận", "Ngạn cúi đầu đau đớn rồi thở ra nhẹ nhõm", "day",
 lambda: NHAGIAU() + figure(640, 720, 1.1, "ngan", "sad", "bust", nod=12)),
(135, 135, "Trung", "Ngạn xếp đồ vào va li trong phòng trọ", "day",
 lambda: PHONGTRO("day") + figure(560, 700, 0.95, "ngan", "calm", "squat", arms=[(30, 40, 140, 140, "valise")])),
(136, 138, "Trung", "Ngạn đến thăm Hà Lan mặc áo bầu rộng bên cửa sổ; cô buồn", "day",
 lambda: NHAGIAU() + figure(520, 700, 0.95, "ngan", "sad", "stand") + figure(820, 700, 0.95, "halan_bau", "sad", "stand", flip=True, arms=[(30, 40, 80, 150, "open")])),
# 15 Thầy giáo làng
(139, 139, "Trung", "Ngạn đứng lớp ở trường làng, học trò ngồi dưới", "day",
 lambda: lop_hoc("day") + figure(560, 640, 1.0, "ngan_lon", "talk", "stand", arms=[(30, 40, 130, 20, "point")]) + "".join(figure(140 + k * 250, 760, 0.5, "ngan_nho" if k % 2 else "halan_nho", "calm", "bust") for k in range(5))),
(140, 140, "Trung", "Cô Thung mừng rỡ đón Ngạn ở cửa lớp", "day",
 lambda: lop_hoc("day", kid=False) + figure(540, 700, 1.0, "ngan_lon", "smile", "stand") + figure(800, 700, 0.95, "cothung", "smile", "stand", flip=True, arms=[(30, 40, 120, 100, "open")])),
(141, 141, "Trung", "Thầy Phu già kéo kính nhìn Ngạn trân trân", "day",
 lambda: lop_hoc("day", kid=False) + figure(540, 700, 1.0, "ngan_lon", "smile", "stand") + figure(820, 700, 0.92, "thayphu", "think", "stand", flip=True, arms=[(30, 40, 60, -10, "open")])),
(142, 142, "Trung", "Hà Lan bế bé Trà Long sơ sinh; nhãn Trà Long ra đời", "day",
 lambda: NHAGIAU() + figure(760, 700, 0.95, "halan_lon", "smilecry", "stand", arms=[(30, 40, 110, 140, "baby")]) + label(760, 90, "Trà Long ra đời", 24)),
(143, 145, "Trung", "Ngạn ngồi viết thư dưới đèn dầu ở làng", "night",
 lambda: trong_nha_tranh("night", lamp=True) + ban_hoc(700, 700, lamp=False) + den_dau(780, 550) + glow(780, 500, 200, "#FFC870", 0.4) + ghe(560, 700) + figure(560, 700, 0.95, "ngan_lon", "think", "sit_bench", arms=[(30, 40, 150, 70, "pen"), (40, 40, 140, 80, "letter")])),
(146, 147, "Trung", "Ẩn dụ: chiếc ghế trống bên bàn, tấm ảnh chỉ có hai mẹ con", "day",
 lambda: NHAGIAU() + ghe(500, 700) + lib.rect(760, 200, 220, 280, "#3A2416", 6) + lib.rect(780, 220, 180, 240, "#D8C8A8", 0) + lib.g(figure(0, 0, 0.45, "halan_lon", "sad", "bust"), "translate(870,450)")),
(148, 149, "Trung", "Ông bà ngoại bế bé Trà Long trước nhà tranh; Hà Lan lên xe đi phố", "day",
 lambda: LANG() + figure(560, 700, 0.9, "bahn", "smile", "stand", arms=[(30, 40, 110, 140, "baby")]) + figure(420, 700, 0.92, "onghn", "calm", "stand") + figure(940 + tt() * 20, 700, 0.9, "halan_lon", "sad", "stand")),
# 16 Chú Ngạn và bé Trà Long
(150, 151, "Trung", "Ngạn bế bé Trà Long, ông bà ngoại đứng cạnh", "day",
 lambda: LANG() + figure(420, 700, 0.92, "onghn", "smile", "stand") + figure(580, 700, 0.9, "bahn", "smile", "stand") + figure(820, 700, 1.0, "ngan_lon", "smile", "stand", arms=[(30, 40, 110, 140, "baby")])),
(152, 152, "Trung", "Ngạn dẫn bé Trà Long đi giữa rừng sim hoa tím", "day",
 lambda: rung_sim("day") + bui_sim(1050, 650, 1.0) + figure(560, 700, 1.0, "ngan_lon", "smile", "stand", arms=[(30, 40, 120, 170, "open")]) + figure(720, 700, 0.85, "tralong_nho", "smile", "stand", arms=[(30, 40, 90, 60, "simflower")])),
(153, 154, "Trung", "Hà Lan về làng, ngồi quanh quẩn trong nhà", "day",
 lambda: NHA() + sap(520, 690, 460) + figure(520, 690, 0.9, "halan_lon", "sad", "sit_bench") + figure(820, 700, 0.8, "tralong_nho", "smile", "stand", flip=True)),
(155, 155, "Trung", "Bé Trà Long kéo tay mẹ đòi vào rừng sim; Ngạn đứng nhìn", "day",
 lambda: NHA() + sap(460, 690, 400) + figure(460, 690, 0.9, "halan_lon", "sad", "sit_bench") + figure(700, 700, 0.8, "tralong_nho", "talk", "stand", flip=True, arms=[(30, 40, 110, 100, "open")]) + figure(1000, 700, 0.95, "ngan_lon", "smile", "stand", flip=True)),
(156, 157, "Cận", "Hà Lan thở dài liếc nhìn Ngạn; Ngạn hiểu", "day",
 lambda: NHA() + figure(480, 720, 1.0, "halan_lon", "sad", "bust") + figure(880, 720, 1.0, "ngan_lon", "sad", "bust", flip=True)),
(158, 159, "Trung", "Bé Trà Long nắm tay Ngạn hỏi về mẹ, về ba", "dusk",
 lambda: rung_sim("dusk") + figure(560, 700, 1.0, "ngan_lon", "worry", "stand", arms=[(30, 40, 110, 170, "open")]) + figure(720, 700, 0.85, "tralong_nho", "talk", "stand", flip=True, arms=[(30, 40, 90, 60, "open")])),
(160, 161, "Trung", "Bé Trà Long gục đầu vào cánh tay Ngạn khóc; Ngạn ngồi xổm ôm con bé", "dusk",
 lambda: rung_sim("dusk") + figure(560, 700, 0.95, "ngan_lon", "sad", "squat", arms=[(30, 40, 140, 140, "open")]) + figure(680, 700, 0.85, "tralong_nho", "cry", "stand", flip=True, nod=12)),
# 17 Bình phẩm 4
(162, 163, "Trung", "Người dẫn chuyện; Ngạn bế bé Trà Long trước đồi sim", "day",
 lambda: rung_sim("day") + figure(860, 700, 1.0, "ngan_lon", "smile", "stand", arms=[(30, 40, 110, 140, "baby")])),
(164, 167, "Trung", "Người dẫn chuyện; hai bóng trên cùng một lối mòn: Ngạn nhỏ với Hà Lan, Ngạn lớn với Trà Long", "day",
 lambda: rung_sim("day") + lib.g(figure(640, 560, 0.45, "ngan_nho", "smile", "stand") + figure(720, 560, 0.43, "halan_nho", "smile", "stand"), "", 0.4) + figure(880, 700, 0.9, "ngan_lon", "smile", "stand") + figure(1020, 700, 0.75, "tralong_nho", "smile", "stand")),
(168, 170, "Trung", "Người dẫn chuyện; Ngạn lớn ôm Trà Long, trong bóng của anh là cậu bé năm xưa", "day",
 lambda: giay() + figure(860, 690, 0.9, "ngan_lon", "smile", "stand", arms=[(30, 40, 110, 140, "open")]) + figure(980, 690, 0.75, "tralong_nho", "smile", "stand", flip=True) + figure(680, 690, 0.55, "ngan_nho", "smile", "stand", op=0.35)),
(171, 173, "Trung", "Người dẫn chuyện; Ngạn đứng trước trường làng, sau lưng mờ hình Hà Lan nhỏ", "day",
 lambda: LANG(house=False) + figure(900, 700, 1.0, "ngan_lon", "calm", "stand") + figure(700, 640, 0.55, "halan_nho", "smile", "stand", op=0.35)),
# 18 Trà Long lớn lên
(174, 176, "Trung", "Trà Long thiếu nữ chúi đầu học dưới đèn ở nhà bà cô", "night",
 lambda: NHAGIAU("night") + ban_hoc(700, 700) + ghe(560, 700) + figure(560, 700, 0.92, "tralong", "focus", "sit_bench", arms=[(30, 40, 150, 70, "pen"), (40, 40, 140, 80, "notebook")])),
(177, 178, "Trung", "Mùa hè: Trà Long ngồi sau Ngạn bên suối Lá, Ngạn câu cá, cánh hoa trôi", "day",
 lambda: sky_v("day") + lib.rect(0, 360, 1280, 360, "#8AA05A") + bui_sim(120, 420, 0.6) + bui_sim(1180, 430, 0.6) + suoi(590, "day")
         + figure(400, 590, 0.86, "tralong", "smile", "sit_cross") + figure(620, 590, 0.9, "ngan_lon", "calm", "sit_cross", arms=[(30, 40, 150, 90, "rod")])
         + "".join(lib.ell(300 + k * 170 + (tt() * 20) % 80, 640 + (k % 2) * 30, 7, 4, "#E0A8D8", 1.5) for k in range(5))),
(179, 180, "Trung", "Hai chú cháu đi giữa rừng sim nắng hè", "day",
 lambda: rung_sim("day") + figure(760 - tt() * 8, 700, 1.0, "ngan_lon", "smile", "stand", flip=True) + figure(540 - tt() * 8, 700, 0.95, "tralong", "smile", "stand", flip=True, arms=[(30, 40, 110, 80, "simflower")])),
# 19 Tiếng đàn và tin cưới
(181, 183, "Trung", "Ngạn cầm thiệp cưới đứng lặng trước nhà", "day",
 lambda: LANG() + figure(700, 700, 1.0, "ngan_lon", "sad", "stand", arms=[(30, 40, 120, 90, "letter")])),
(184, 185, "Trung", "Đêm, Ngạn ôm đàn hát trước hiên nhà tranh; Trà Long ngồi nghe", "night",
 lambda: LANG("night") + guitar_seat(520, 690, 0.95) + figure(860, 690, 0.86, "tralong", "sad", "sit_cross", flip=True)),
(186, 187, "Trung", "Trà Long đưa tay xin dừng, mặt sợ hãi", "night",
 lambda: LANG("night") + guitar_seat(520, 690, 0.95, expr="shock", strum=False) + figure(820, 690, 0.86, "tralong", "fear", "sit_cross", flip=True, arms=[(30, 40, 140, 60, "open")])),
(188, 189, "Trung", "Ngạn cất cây đàn tựa vào vách; Trà Long mỉm cười", "night",
 lambda: LANG("night") + guitar(300, 600, 0.9, -80)[0] + figure(560, 700, 1.0, "ngan_lon", "smilecry", "stand") + figure(800, 690, 0.86, "tralong", "smile", "sit_cross", flip=True)),
# 20 Tảng đá cũ
(190, 191, "Trung", "Trà Long xách va li về đầu làng, nói sẽ ở lại; Ngạn đón", "day",
 lambda: LANG() + figure(560, 700, 1.0, "ngan_lon", "smile", "stand") + figure(800, 700, 0.95, "tralong", "smile", "stand", flip=True, arms=[(30, 40, 40, 150, "valise")])),
(192, 193, "Cận", "Trà Long bị gai sim đâm vào ngón tay; Ngạn cầm tay con bé", "day",
 lambda: rung_sim("day") + bui_sim(1000, 660, 1.1) + figure(560, 700, 1.0, "ngan_lon", "worry", "stand", arms=[(30, 40, 140, 80, "open")]) + figure(740, 700, 0.95, "tralong", "worry", "stand", flip=True, arms=[(30, 40, 90, 80, "open")])),
(194, 194, "Trung", "Hai người ngồi trên tảng đá cũ; bóng mờ hai đứa trẻ năm xưa trong khung tròn", "dusk",
 lambda: rung_sim("dusk") + tang_da(640, 650, 1.3) + lib.g(lib.ell(1040, 180, 170, 110, "#F4EEDE", 3) + figure(990, 260, 0.42, "ngan_nho", "smile", "sit_cross") + figure(1090, 260, 0.4, "halan_nho", "smile", "sit_cross", flip=True), "", 0.75)
         + figure(580, 534, 0.88, "ngan_lon", "sad", "sit_cross") + figure(720, 534, 0.85, "tralong", "smile", "sit_cross", flip=True)),
(195, 196, "Cận", "Họ ôm nhau, Trà Long tựa đầu vào vai Ngạn, mắt nhắm", "dusk",
 lambda: rung_sim("dusk") + figure(560, 720, 1.1, "ngan_lon", "sad", "bust") + figure(760, 730, 1.05, "tralong", "closed", "bust", flip=True, nod=10)),
# 21 Buổi sáng rời làng
(197, 197, "Trung", "Đêm, Ngạn ngồi bên cửa sổ nhà tranh không ngủ", "night",
 lambda: trong_nha_tranh("night", lamp=True) + figure(640, 700, 1.0, "ngan_lon", "sad", "sit_bench") + ghe(640, 700)),
(198, 199, "Cận", "Khuôn mặt Trà Long và Hà Lan chồng lên nhau trong trí Ngạn", "night",
 lambda: lib.rect(0, 0, 1280, 720, "#1A1A24") + figure(520, 720, 1.1, "tralong", "smile", "bust", op=0.8) + figure(760, 720, 1.1, "halan", "smile", "bust", flip=True, op=0.5)),
(200, 201, "Trung", "Ngạn đứng dậy, kéo va li ra", "night",
 lambda: trong_nha_tranh("night", lamp=True) + figure(640, 700, 1.0, "ngan_lon", "stern", "stand", arms=[(30, 40, 40, 150, "valise")])),
(202, 203, "Trung", "Ẩn dụ: Trà Long ngủ yên trong ngôi nhà nhỏ có ánh đèn", "night",
 lambda: LANG("night", house=False) + nha_tranh(640, 560, 0.9, lit=True, tod="night")),
(204, 205, "Toàn", "Sáng sớm: Ngạn xách va li ra đầu làng, ngoái nhìn lại", "dawn",
 lambda: rung_sim("dawn") + tre(140, 560, 300, tod="dawn") + nha_tranh(300, 560, 0.6, tod="dawn") + figure(840 - tt() * 14, 700, 1.0, "ngan_lon", "sad", "stand", flip=True, arms=[(30, 40, 40, 150, "valise")])),
# 22 Bình phẩm 5
(206, 206, "Trung", "Người dẫn chuyện; ngã ba đầu làng: hai biển chỉ đường cao thượng / chạy trốn", "dawn",
 lambda: rung_sim("dawn") + ST([(860, 700), (860, 380)], 8, "#6A4A2E") + SH([(860, 400), (1080, 400), (1110, 430), (1080, 460), (860, 460)], "#E8DCC0", 3) + lib.text(980, 440, "cao thượng", 22, INK, bold=True)
         + SH([(860, 480), (640, 480), (610, 510), (640, 540), (860, 540)], "#E8DCC0", 3) + lib.text(740, 520, "chạy trốn", 22, INK, bold=True)),
(207, 209, "Trung", "Người dẫn chuyện; Ngạn nhìn Trà Long nhưng thấy bóng Hà Lan sau lưng cô", "day",
 lambda: giay() + figure(660, 690, 0.9, "ngan_lon", "sad", "stand") + figure(1060, 690, 0.95, "halan", "smile", "stand", flip=True, op=0.35) + figure(940, 690, 0.9, "tralong", "smile", "stand", flip=True)),
(210, 211, "Trung", "Người dẫn chuyện; Trà Long bước ra khỏi cái bóng của mẹ", "day",
 lambda: giay() + lib.ell(800, 690, 140, 20, "#3A3A40", 0, 0.5) + figure(800, 690, 0.9, "halan", "calm", "stand", op=0.3) + figure(1000 + tt() * 6, 690, 0.9, "tralong", "smile", "stand")),
(212, 212, "Trung", "Người dẫn chuyện; Trà Long đứng một mình, dáng buồn", "dusk",
 lambda: rung_sim("dusk") + figure(860, 700, 0.95, "tralong", "sad", "stand")),
(213, 214, "Trung", "Người dẫn chuyện; Ngạn đạp xe phía sau, ôm đàn, chép thơ — ba hình nhỏ", "day",
 lambda: giay() + lib.g(dap_xe(0, 0, "ngan", "worry", 0.9), "translate(660,400) scale(0.5)") + lib.g(guitar_seat(0, 0, 0.9), "translate(860,400) scale(0.5)") + lib.g(M._prop("notebook", 0, 0, 0, lambda u, v: (u, v))[0], "translate(1070,340) scale(2)")),
(215, 216, "Trung", "Người dẫn chuyện; Ngạn đứng dậy khỏi tảng đá, quay lưng; Trà Long còn ngồi", "dusk",
 lambda: rung_sim("dusk") + tang_da(820, 650, 1.1) + figure(820, 552, 0.82, "tralong", "sad", "sit_cross", flip=True) + figure(1060, 700, 0.95, "ngan_lon", "sad", "stand")),
(217, 218, "Trung", "Người dẫn chuyện; cuốn sách đóng lại trên đồi sim", "day",
 lambda: rung_sim("day") + sach(860, 360, 0.9)),
# 23 Bình phẩm 6
(219, 221, "Trung", "Người dẫn chuyện; bìa sách Mắt biếc, chữ tên hiện dần", "day",
 lambda: giay() + sach(860, 330, 1.1) + (label(860, 560 - 30, "Mắt biếc", 30) if tt() > 3 else "")),
(222, 223, "Trung", "Người dẫn chuyện; Hà Lan và Trà Long cùng đôi mắt biếc, đặt cạnh nhau", "day",
 lambda: giay() + figure(720, 720, 0.9, "halan", "calm", "bust") + figure(1020, 720, 0.9, "tralong", "calm", "bust", flip=True)),
(224, 224, "Đặc tả", "Người dẫn chuyện; đôi mắt biếc cận cảnh, phản chiếu hai đứa trẻ trên tảng đá", "day",
 lambda: giay("#2A3038") + mat_bieC(860, 330, 1.5) + lib.g(figure(-12, 0, 0.12, "ngan_nho", "smile", "sit_cross") + figure(14, 0, 0.12, "halan_nho", "smile", "sit_cross", flip=True), "translate(860,330)")),
(225, 227, "Trung", "Người dẫn chuyện; Hà Lan lớn quay đi, Trà Long nhìn lại", "day",
 lambda: giay() + figure(720, 690, 0.9, "halan_lon", "sad", "stand") + figure(1020, 690, 0.9, "tralong", "smile", "stand", flip=True)),
(228, 230, "Trung", "Người dẫn chuyện; Ngạn nhìn tấm ảnh cũ hai đứa trẻ, ảnh mờ dần", "night",
 lambda: trong_nha_tranh("night", lamp=True) + figure(1020, 700, 1.0, "ngan_lon", "sad", "stand", flip=True, arms=[(30, 40, 120, 80, "photo")]) + lib.g(figure(700, 460, 0.4, "ngan_nho", "smile", "sit_cross") + figure(790, 460, 0.38, "halan_nho", "smile", "sit_cross", flip=True), "", max(0.15, 0.8 - tt() * 0.08))),
# 24 Bình phẩm 7
(231, 233, "Trung", "Người dẫn chuyện; nhiều khung cửa sổ, sau mỗi khung một người đọc sách", "night",
 lambda: lib.rect(0, 0, 1280, 720, "#2A2A34") + "".join(lib.rect(520 + (k % 3) * 240, 80 + (k // 3) * 240, 200, 200, "#E8C070", 4) + lib.g(figure(0, 0, 0.32, ["ngan", "halan", "tralong", "dung", "cothung", "ngan_lon"][k], "calm", "bust"), f"translate({620 + (k % 3) * 240},{270 + (k // 3) * 240})") for k in range(6))),
(234, 235, "Trung", "Người dẫn chuyện; bóng một cô gái đi xa trên con đường, cậu học trò đứng nhìn", "dusk",
 lambda: LANG("dusk", house=False) + figure(640, 700, 0.9, "ngan", "sad", "stand") + figure(1000 + tt() * 10, 560, 0.45, "halan", "calm", "stand", op=0.6)),
(236, 236, "Toàn", "Người dẫn chuyện; làng quê mờ trong sương, xa xăm", "dawn",
 lambda: LANG("dawn") + lib.rect(0, 0, 1280, 720, "#E8E8E8", 0, 0.35)),
(237, 239, "Trung", "Người dẫn chuyện; cuốn sách mở trên bàn gỗ trong nhà tranh", "day",
 lambda: NHA() + ban_hoc(860, 700, lamp=False) + sach(860, 500, 0.5, open_=True)),
(240, 241, "Trung", "Người dẫn chuyện; màn ảnh và cuốn sách đặt cạnh nhau", "night",
 lambda: lib.rect(0, 0, 1280, 720, "#1E1A20") + lib.rect(500, 120, 420, 260, "#E8DCC0", 4) + mat_bieC(710, 250, 0.5) + sach(1080, 330, 0.6) + label(710, 440, "phim", 20) + label(1080, 540, "sách", 20)),
# 25 Kết
(242, 243, "Trung", "Người dẫn chuyện; nhãn câu hỏi; Ngạn đứng giữa đồi sim", "day",
 lambda: rung_sim("day") + figure(860, 700, 0.95, "ngan_lon", "think", "stand") + label(860, 90, "vì sao Ngạn bỏ đi?", 28)),
(244, 245, "Trung", "Người dẫn chuyện; cô bé năm xưa (mờ) và cô gái bây giờ cùng trên tảng đá", "dusk",
 lambda: rung_sim("dusk") + tang_da(860, 650, 1.2) + figure(800, 540, 0.6, "halan_nho", "smile", "sit_cross", flip=True, op=0.4) + figure(940, 540, 0.82, "tralong", "smile", "sit_cross", flip=True)),
(246, 247, "Trung", "Người dẫn chuyện; ngã ba hai biển chỉ đường, Ngạn đứng giữa", "dawn",
 lambda: rung_sim("dawn") + ST([(860, 700), (860, 380)], 8, "#6A4A2E") + SH([(860, 400), (1080, 400), (1110, 430), (1080, 460), (860, 460)], "#E8DCC0", 3) + lib.text(980, 440, "cao thượng", 22, INK, bold=True)
         + SH([(860, 480), (640, 480), (610, 510), (640, 540), (860, 540)], "#E8DCC0", 3) + lib.text(740, 520, "chạy trốn", 22, INK, bold=True) + figure(1190, 700, 0.8, "ngan_lon", "think", "stand", flip=True)),
(248, 250, "Trung", "Người dẫn chuyện; cuốn sách và ô bình luận", "day",
 lambda: giay() + sach(700, 340, 0.8) + bubble(1040, 230, 320, 170, lib.text(1040, 225, "Ở lại", 26, INK, bold=True) + lib.text(1040, 265, "hay ra đi?", 26, INK, bold=True))),
(251, 251, "Trung", "Người dẫn chuyện; nút đăng ký trên nền đồi sim", "day",
 lambda: rung_sim("day") + lib.rect(720, 230, 280, 80, "#B8302A", 10) + lib.text(860, 282, "ĐĂNG KÝ", 34, "#F8F0E0", bold=True) + label(860, 140, "Bình phẩm văn học", 26)),
(252, 253, "Toàn", "Người dẫn chuyện; Ngạn xách va li đi xa ở đầu làng buổi sớm, đồi sim tím sau lưng; nhãn Hẹn gặp lại", "dawn",
 lambda: rung_sim("dawn") + nha_tranh(560, 560, 0.5, lit=True, tod="dawn") + figure(1000 - tt() * 10, 700, 0.9, "ngan_lon", "sad", "stand", flip=True, arms=[(30, 40, 40, 150, "valise")])
         + (label(860, 100, "Hẹn gặp lại!", 40) if tt() > 4 else label(860, 100, "Bình phẩm văn học", 30))),
]

for a, b, sz, desc, tod, f in PLAN:
    TOD_MAP[a] = tod
    S[a] = f

if __name__ == "__main__":
    cur = 1
    for a, b, *_ in PLAN:
        assert a == cur, (a, cur); cur = b + 1
    assert cur == 254, cur
    out = ["# (câu_đầu, câu_cuối, cỡ, hình ảnh, chuyển động, máy quay, âm thanh) — sinh từ scenes_a.PLAN, khớp từng câu lời dẫn", "SHOTS = ["]
    for a, b, sz, desc, tod, f in PLAN:
        out.append(f"({a},{b},{sz!r},{desc!r},'',{'Cố định'!r},''),")
    out.append("]"); open("shots.py", "w").write("\n".join(out) + "\n"); print(len(PLAN), "cảnh")
