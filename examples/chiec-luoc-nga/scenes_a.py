# Chiếc lược ngà — phân cảnh khớp TỪNG CÂU lời dẫn. Mỗi mục: (câu đầu, câu cuối, cỡ, mô tả, thời điểm, hàm vẽ).
# Quy tắc: quỳ = kneel2; nằm = lie; ngồi bộ ván = sit_cross (y = mặt ván) / sit_bench; ngồi xổm = squat; trong nhà = nhà lá Nam Bộ.
# Đoạn bình phẩm / lời chào / kết: người dẫn chuyện chiếm bên trái → nội dung đặt x > 450. Không đặt chữ ở y > 560 (vùng phụ đề).
# Cái chết: không vẽ máu, không vết thương. Chạy `python3 scenes_a.py` để sinh shots.py.
from helpers import *
import lib, math, minhhoa as M
S = {}

# ---------------- bối cảnh dựng sẵn ----------------
def BEN(tod="day", house=True, boat=False):
    """Bến nhà ông Sáu: sông rộng, bờ đất, nhà lá dưới hàng dừa, bụi dừa nước."""
    return (song(440, tod) + bo_song(-20, 760, 520, tod) + dua(90, 560, 0.9, tod=tod) + (nha_la(330, 530, 0.75, tod) if house else "")
            + dua_nuoc(720, 560, 0.5, tod) + ben(600, 540, 0.9, tod))
def BEN2(tod="day"):
    """Sân trước nhà lá nhìn rộng: bờ sông phía sau, nhà lá bên trái, cây dừa bên phải."""
    return song(420, tod) + bo_song(-20, 1300, 520, tod) + nha_la(200, 520, 0.7, tod) + dua(1180, 560, 0.85, tod=tod)
def tram(x, y, s=1.0, tod=None):
    """Cây tràm: thân mảnh vỏ trắng xám bong từng mảng, tán lá nhỏ thưa."""
    tod = tod or TOD(); tr = "#B8B0A0" if tod != "night" else "#5A5A5E"; lf = "#5A7040" if tod != "night" else "#1E2A22"
    o = SH([(-8, 0), (8, 0), (5, -300), (-5, -300)], tr, 3) + "".join(ST([(-6, -30 - k * 40), (6, -40 - k * 40)], 2, None, 0.4) for k in range(7))
    o += "".join(lib.ell(dx, -300 + dy, 50, 26, lf, 2.5) for dx, dy in ((-30, 10), (24, 0), (0, -30), (-50, -20), (44, -30)))
    return lib.g(o, f"translate({x},{y}) scale({s})")
def TRAM(tod="night"):
    """Kênh giữa rừng tràm (trạm giao liên): hai bờ tràm, mặt kênh, trời sao."""
    o = sky_v(tod)
    if tod == "night": o += "".join(lib.circ((i * 137) % 1280, (i * 53) % 300, 2, "#F2ECD8", 0, 0.8) for i in range(40))
    o += "".join(tram(40 + i * 110 + (i % 2) * 30, 440, 0.6 + (i % 3) * 0.08, tod) for i in range(12))
    o += lib.rect(0, 440, 1280, 280, {"night": "#18222E", "dawn": "#7A8A96"}.get(tod, "#6E8A84"))
    o += "".join(ST([((i * 173) % 1300 - 40 + 20 * math.sin(tt() * 0.6 + i), 480 + (i * 37) % 220), ((i * 173) % 1300 + 30, 480 + (i * 37) % 220)], 2.5, "#5A6A80" if tod == "night" else "#E8ECE4", 0.45) for i in range(18))
    return o
def xuong_may(x, y, s=1.0, tod=None, front=False):
    """Xuồng máy đuôi tôm: xuồng dài, máy nổ phía lái, cần đuôi tôm chúi xuống nước."""
    o = xuong(x, y, s * 1.25, tod=tod, front=front)
    if front:
        vib = 2 * math.sin(tt() * 30)
        o += lib.g(SH([(-20, -40 + vib), (40, -44 + vib), (44, -10), (-16, -8)], "#3A3E44", 3) + ST([(30, -14), (170, 50)], 6, "#4A4E56") + lib.circ(176, 54, 10, "#8A8E96", 2.5), f"translate({x - 236 * s},{y}) scale({-s},{s})")
        o += "".join(lib.circ(x - 520 * s - k * 30, y + 40 + 4 * math.sin(tt() * 6 + k), 12 - k * 2, "#E8ECE4", 0, 0.5) for k in range(4))
    return o
def balo(xf, yf, s, h=1.0, flip=False):
    """Ba lô vải sau lưng người đứng (vẽ TRƯỚC hình người)."""
    f = -1 if flip else 1; top = yf - 330 * h * s
    return lib.g(SH([(-70, 40), (-20, 30), (-16, 150), (-74, 156)], "#5E6440", 4) + ST([(-66, 70), (-22, 66)], 3, "#3E4428") + lib.rect(-60, 100, 30, 26, "#4E5434", 2), f"translate({xf},{top}) scale({f*s},{s})")
def sung_lung(xf, yf, s, flip=False):
    """Cây súng đeo chéo sau lưng (chỉ là bóng mảnh, vẽ TRƯỚC hình người)."""
    f = -1 if flip else 1
    return lib.g(ST([(-60, -320), (-10, -120)], 7, "#3A2E22") + ST([(-14, -140), (0, -100)], 11, "#5A4430"), f"translate({xf},{yf}) scale({f*s},{s})")
def noi_com(x, y, s=1.0, boil=True):
    o = bep(x, y + 10, 0.6) + SH([(-60, -110), (60, -110), (52, -30), (-52, -30)], "#3A3A40", 3.5) + lib.ell(0, -112, 62, 12, "#2A2A30", 3) + SH([(-20, -126), (20, -126), (16, -116), (-16, -116)], "#2A2A30", 2.5)
    if boil: o += "".join(ST([(-20 + k * 20, -130), (-20 + k * 20 + 10 * math.sin(tt() * 2 + k), -170), (-26 + k * 20, -210)], 3, "#ECE8E0", 0.55) for k in range(3)) + "".join(lib.circ(-40 + k * 24, -110, 5, "#F4F0E8", 1.5) for k in range(4))
    return lib.g(o, f"translate({x},{y}) scale({s})")
def vong(x, y, w=360, who="ongsau2", expr="sad", tod="night"):
    """Võng mắc giữa hai thân cây, người nằm trong võng."""
    o = lib.rect(x - w / 2 - 20, y - 300, 22, 420, "#4A3E2E", 3) + lib.rect(x + w / 2, y - 300, 22, 420, "#4A3E2E", 3)
    o += figure(x + 120, y + 4, 0.6, who, expr, "lie")
    sw = 6 * math.sin(tt() * 1.2)
    o += SH([(x - w / 2, y - 60 + sw), (x - w / 4, y + 30 + sw), (x + w / 4, y + 32 + sw), (x + w / 2, y - 60 + sw), (x + w / 4, y + 6 + sw), (x - w / 4, y + 4 + sw)], "#4E5A3A", 3)
    o += ST([(x - w / 2, y - 60 + sw), (x - w / 2 - 10, y - 120)], 3) + ST([(x + w / 2, y - 60 + sw), (x + w / 2 + 10, y - 120)], 3)
    return o
def mo(x, y, s=1.0):
    """Nấm mồ giữa rừng: ụ đất, tấm bia gỗ, vài nhánh lá."""
    o = SH([(-150, 0), (-90, -60), (90, -64), (150, 0)], "#6A5434", 4) + lib.rect(-14, -170, 28, 120, "#8A6A44", 3) + lib.rect(-40, -150, 80, 18, "#8A6A44", 3)
    o += "".join(ST([(-120 + k * 50, -4), (-110 + k * 50, -40)], 3, "#5A7A3A") for k in range(5))
    return lib.g(o, f"translate({x},{y}) scale({s})")
def khung_anh(x, y, s=1.0, cut=False, op=1):
    """Khung ảnh cũ: hai vợ chồng chụp chung (ông Sáu khi CHƯA có thẹo, má bé Thu). cut=True: ảnh nứt đôi."""
    o = lib.rect(-130, -170, 260, 340, "#3A2416", 6) + lib.rect(-110, -150, 220, 300, "#D8C8A8", 0)
    o += lib.g(figure(0, 0, 0.4, "mathu", "calm", "bust", flip=True), "translate(52,150)") + lib.g(figure(0, 0, 0.42, "ongsau_cu", "smile", "bust"), "translate(-50,150)")
    o += lib.rect(-110, -150, 220, 300, "#C8B08A", 0, 0.25)
    if cut: o += ST([(10, -150), (-10, -40), (16, 40), (-4, 150)], 5, "#1A1410")
    return lib.g(o, f"translate({x},{y}) scale({s})", op)
def dong_ho_cat(x, y, s=1.0, frac=0.8):
    """Đồng hồ cát: phần trên còn frac."""
    o = SH([(-80, -200), (80, -200), (10, 0), (80, 200), (-80, 200), (-10, 0)], "#E8F0F0", 4, op=0.6)
    o += SH([(-70 * frac, -190 + 180 * (1 - frac)), (70 * frac, -190 + 180 * (1 - frac)), (6, -6), (-6, -6)], "#D8B060", 2)
    o += SH([(-70, 190), (70, 190), (60 * (1 - frac) + 10, 190 - 160 * (1 - frac)), (-60 * (1 - frac) - 10, 190 - 160 * (1 - frac))], "#D8B060", 2) + ST([(0, 0), (0, 186)], 2, "#D8B060", 0.8)
    o += lib.rect(-100, -220, 200, 22, "#5A3E26", 3) + lib.rect(-100, 200, 200, 22, "#5A3E26", 3)
    return lib.g(o, f"translate({x},{y}) scale({s})")
def sach(x, y, s=1.0, title="Chiếc lược ngà", col="#6A3A2A", open_=False):
    if open_:
        o = SH([(-200, -120), (0, -100), (200, -120), (200, 120), (0, 140), (-200, 120)], "#F2ECDC", 4) + ST([(0, -100), (0, 140)], 3)
        o += "".join(ST([(-180, -80 + k * 26), (-20, -70 + k * 26)], 2, None, 0.4) + ST([(20, -70 + k * 26), (180, -80 + k * 26)], 2, None, 0.4) for k in range(8))
    else:
        o = lib.rect(-120, -160, 240, 320, col, 5) + lib.rect(-120, -160, 26, 320, M._mix(col, "#000000", 0.3), 3) + lib.text(14, -40, title, 26, "#F2E6C8", bold=True) + lib.text(14, 0, "Nguyễn Quang Sáng", 16, "#E8D8B0")
        o += lib.g(luoc_to(0, 0, 0.25, chu=False), "translate(14,90)")
    return lib.g(o, f"translate({x},{y}) scale({s})")
def truc_thang(x, y, s=1.0):
    r = 120 * math.cos(tt() * 20)
    o = SH([(-80, -10), (40, -30), (70, 0), (40, 20), (-80, 10)], "#4A4E44", 3) + ST([(-80, 0), (-170, -10)], 8, "#4A4E44") + ST([(-r, -40), (r, -40)], 4, "#2A2A2A") + ST([(0, -30), (0, -40)], 4)
    return lib.g(o, f"translate({x},{y}) scale({s})")
def hug(x, yf=700, ex_s="smilecry", ex_t="cry", kiss=False, s=1.0):
    """Ông Sáu bế bé Thu, con ôm chặt cổ ba; kiss: má con kề vết thẹo.
    Đúng HAI tay: tay xa vòng sau lưng con (bị người con che), tay gần khai báo "none" rồi vẽ riêng
    sau cùng, đỡ dưới mông con (đè lên chân con)."""
    dx = 92 if not kiss else 82
    o = figure(x, yf, s, "ongsau", ex_s, "stand", arms=[(30, 40, 0, 0, "none"), (40, 40, 150, 70, "open")])
    o += figure(x + dx * s, yf - 180 * s, 0.85 * s, "bethu", ex_t, "stand", flip=True, arms=[(30, 40, 96, 10, "open"), (40, 40, 100, 0, "open")])
    o += M.arm(x - 54 * s, yf - 308 * s, x + 104 * s, yf - 212 * s, "#26241F", w=34 * s, skin="#B98A5E")   # tay gần đỡ con
    return o
def bubble(x, y, w, h, body=""):
    return SH([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], "#F4EEDE", 3) + "".join(lib.circ(x - w / 2 + 20 - i * 18, y + h / 2 + 16 + i * 14, 8 - i * 2, "#F4EEDE", 2.5) for i in range(3)) + body
def giay(col="#E9DFC8"):
    return lib.rect(0, 0, 1280, 720, col) + "".join(ST([(0, 90 + k * 80), (1280, 84 + k * 80)], 2, "#C8B898", 0.35) for k in range(8))
def NHA(tod="day", lamp=False, photo=True):
    o = trong_nha_la(tod, lamp, photo)
    if tod == "night" and lamp: o += glow(300, 460, 640, "#FFC870", 0.18)   # đêm có đèn: hắt sáng ấm cả gian nhà
    return o

# ---------------- PHÂN CẢNH ----------------
PLAN = [
# 1 Mở đầu
(1, 1, "Trung", "Bé Thu tám tuổi đứng khoanh tay, quay mặt đi; ông Sáu đứng phía sau nhìn con", "day",
 lambda: BEN2() + figure(560, 700, 0.95, "ongsau", "sad", "stand") + figure(820, 700, 0.95, "bethu", "angry", "stand")),
(2, 2, "Trung", "Ông Sáu ngồi xổm dỗ dành, chìa tay; bé Thu quay mặt đi", "day",
 lambda: NHA() + figure(520, 700, 0.95, "ongsau", "smile", "squat", arms=[(30, 40, 150, 120, "open")]) + figure(780, 700, 0.95, "bethu", "angry", "stand")),
(3, 3, "Trung", "Ông Sáu khoác ba lô; bé Thu chạy xô tới ôm cổ ba", "dawn",
 lambda: BEN2("dawn") + balo(640, 700, 1.0) + hug(640, ex_t="cry")),
(4, 5, "Trung", "Ông Sáu gật đầu hứa, tay chỉ lên mái tóc con; bé Thu ngước nhìn", "dawn",
 lambda: BEN2("dawn") + balo(560, 700, 1.0) + figure(560, 700, 1.0, "ongsau", "smile", "stand", nod=10, arms=[(30, 40, 150, 90, "open")]) + figure(780, 700, 0.95, "bethu", "cry", "stand", flip=True)),
(6, 6, "Cận", "Dưới lán rừng: ông Sáu cưa khúc ngà, khắc chữ", "day",
 lambda: rung("day") + lan(640, 640, 1.05) + figure(560, 640, 1.0, "ongsau2", "focus", "sit_cross", arms=[(30, 40, 150 + 12 * math.sin(tt() * 9), 120, "saw"), (40, 40, 140, 110, "ivory")])),
(7, 7, "Trung", "Chiếc lược nằm trên lá rừng, khói xa; không ai cầm", "dusk",
 lambda: rung("dusk") + khoi(300, 300, 1.0, 0.4) + lib.ell(640, 600, 300, 40, "#4A3A24", 0, 0.6) + luoc_to(640, 520, 0.6, chu=False)),
(8, 9, "Trung", "Cuốn Chiếc lược ngà trên bàn gỗ; nhãn câu hỏi", "day",
 lambda: lib.rect(0, 0, 1280, 720, "#5A4430") + sach(640, 330, 1.1) + label(640, 80, "vì sao bé Thu chỉ gọi \"ba\" khi đã quá muộn?", 26)),
# 2 Giới thiệu
(10, 10, "Trung", "Lời chào kênh; bến sông Nam Bộ; nhãn Bình phẩm văn học", "day",
 lambda: song(440) + bo_song(-20, 1300, 540) + dua(1180, 580, 0.9) + dua_nuoc(700, 580, 0.6) + label(840, 110, "Bình phẩm văn học · Chiếc lược ngà", 26)),
(11, 11, "Toàn", "Kênh rạch miền Tây: xuồng ba lá, hàng dừa nước", "day",
 lambda: song(420) + "".join(dua_nuoc(x, 470, 0.5) for x in (100, 1180)) + xuong(640, 600, 0.9) + figure(640, 596, 0.8, "langnam", "calm", "stand", arms=[(30, 40, 70, 90, "oar")]) + xuong(640, 600, 0.9, front=True)),
(12, 13, "Trung", "Bản đồ vẽ tay: Chợ Mới, An Giang; mũi tên ra Bắc 1955", "day",
 lambda: giay() + SH([(500, 120), (620, 80), (700, 200), (760, 400), (660, 560), (560, 540), (520, 360)], "#C8D8B0", 4) + ST([(640, 260), (700, 440), (630, 540)], 6, "#7AA0C0")
         + lib.circ(650, 480, 10, "#B83A2A", 3) + label(840, 470, "Chợ Mới, An Giang · 1932", 22) + ST([(640, 420), (600, 160)], 5, "#8A3A2A") + label(560, 120, "1955 · tập kết ra Bắc", 22)),
(14, 15, "Trung", "Đoàn người đi bộ dưới rừng vào Nam, ba lô trên lưng; nhãn 1966", "day",
 lambda: rung("day") + balo(560, 690, 0.8) + figure(560, 690, 0.8, "langnam", "stern", "stand", flip=True) + balo(800, 690, 0.8) + figure(800, 690, 0.8, "bacba", "stern", "stand", flip=True) + label(840, 110, "1966 · trở vào Nam", 26)),
(16, 16, "Toàn", "Đồng nước mênh mông, chiếc ghe, tấm ván kê ngang làm bàn viết, xấp giấy", "day",
 lambda: song(380) + xuong(760, 600, 1.3) + lib.rect(620, 520, 260, 16, "#8A6A44", 3) + lib.rect(680, 498, 90, 22, "#F2ECDC", 2) + figure(820, 594, 0.75, "langnam", "focus", "sit_cross", flip=True, op=0.85) + xuong(760, 600, 1.3, front=True)),
(17, 18, "Trung", "Cuộn phim, bảng clap; nhãn Cánh đồng hoang; 1932 – 2014", "day",
 lambda: giay() + "".join(lib.rect(560 + k * 70, 260, 56, 40, "#2A2A2E", 3) for k in range(6)) + lib.rect(560, 300, 420, 140, "#3A3A3E", 4) + "".join(lib.rect(570 + k * 70, 445, 40, 14, "#E8E2D2", 0) for k in range(6))
         + label(770, 190, "Cánh đồng hoang", 28) + label(770, 520, "1932 – 2014", 24)),
(19, 20, "Trung", "Rạp chiếu: màn ảnh có chiếc lược ngà, hàng ghế khán giả", "night",
 lambda: lib.rect(0, 0, 1280, 720, "#1E1A20") + lib.rect(460, 100, 700, 360, "#E8DCC0", 4) + luoc_to(810, 270, 0.7) + cone(810, 700, 300, 700, 260, "#FFF0C8", 0.06)
         + "".join(lib.ell(480 + k * 90 + (r % 2) * 40, 560 + r * 60, 40, 30, "#2A2228", 3) for k in range(8) for r in range(3)) + label(810, 70, "phim điện ảnh · đang phát triển", 22)),
# 3 Lưu ý
(21, 22, "Trung", "Ngọn đèn dầu bên cuốn sách đang mở; nhãn lưu ý", "night",
 lambda: NHA("night", lamp=False, photo=False) + den_dau(420, 520, 1.2) + glow(420, 450, 300, "#FFC870", 0.3) + sach(820, 450, 0.8, open_=True) + label(760, 120, "kể toàn bộ truyện, kể cả đoạn kết", 26) + label(760, 190, "cái chết chỉ kể vừa đủ", 22)),
(23, 24, "Trung", "Ô bình luận trên nền bến sông", "day",
 lambda: song(440) + bo_song(-20, 1300, 540) + dua(1180, 580, 0.9) + bubble(640, 280, 520, 200, text(640, 270, "Bạn nghĩ sao?", 40, INK, bold=True) + text(640, 325, "Để lại bình luận nhé", 24, "#6A4A2E"))),
# 4 Trạm giao liên
(25, 26, "Trung", "Trạm giao liên trong rừng tràm, đêm: bác Ba ngồi kể bên đèn dầu, mấy người lính trẻ ngồi nghe", "night",
 lambda: TRAM("night") + lib.rect(0, 560, 1280, 160, "#2A2620") + lan(640, 600, 1.0, "night") + den_dau(640, 590, 0.9) + glow(640, 520, 300, "#FFC870", 0.3)
         + figure(470, 640, 0.9, "bacba", "talk", "sit_cross", arms=[(30, 40, 130, 80, "open")]) + figure(820, 640, 0.85, "langnam", "calm", "sit_cross", flip=True)),
(27, 27, "Toàn", "Rừng tràm hai bên kênh dưới trời sao; nhãn những năm chống Mỹ", "night",
 lambda: TRAM("night") + label(640, 90, "trạm giao liên giữa rừng tràm", 24)),
(28, 28, "Trung", "Xuồng máy đuôi tôm chạy trên kênh đêm, đoàn người ngồi trên xuồng", "night",
 lambda: TRAM("night") + xuong_may(700, 620, 1.0, "night") + figure(640, 610, 0.7, "bacba", "calm", "sit_cross") + figure(780, 610, 0.68, "langnam", "calm", "sit_cross") + xuong_may(700, 620, 1.0, "night", front=True)),
(29, 29, "Trung", "Cô giao liên đứng lái ở cuối xuồng, khăn quấn đầu, súng đeo lưng", "night",
 lambda: TRAM("night") + xuong_may(640, 640, 1.0, "night") + sung_lung(440, 640, 0.9) + figure(440, 640, 0.9, "thulon", "stern", "stand", arms=[(30, 40, 90, 140, "fist")]) + xuong_may(640, 640, 1.0, "night", front=True)),
(30, 31, "Trung", "Bóng trực thăng trên trời đêm; cô giao liên ngẩng nhìn, mắt sắc", "night",
 lambda: TRAM("night") + truc_thang(900, 140, 0.9) + figure(560, 700, 1.0, "thulon", "focus", "bust")),
(32, 32, "Cận", "Bác Ba ngồi trên xuồng nhìn gương mặt cô gái dưới ánh sao, nhíu mày cố nhớ", "night",
 lambda: TRAM("night") + figure(420, 720, 1.0, "bacba", "think", "bust") + figure(880, 720, 0.95, "thulon", "calm", "bust", flip=True)),
(33, 34, "Cận", "Túi áo ngực bác Ba cài kim băng; gói ni lông, bên trong là chiếc lược ngà", "night",
 lambda: lib.rect(0, 0, 1280, 720, "#3A3A30") + lib.rect(360, 120, 560, 460, "#5A4A38", 6) + lib.rect(480, 220, 320, 260, "#6A5A46", 4) + ST([(500, 230), (780, 228)], 4, "#C8C8C8")
         + SH([(520, 260), (760, 256), (770, 450), (510, 456)], "#E8F0F4", 3, op=0.55) + luoc_to(640, 330, 0.42, chu=False)),
(35, 35, "Trung", "Bác Ba nhìn xa, hồi tưởng; bóng mờ ông Sáu hiện bên cạnh", "night",
 lambda: TRAM("night") + figure(760, 700, 0.9, "ongsau", "smile", "stand", op=0.45) + figure(460, 700, 1.0, "bacba", "sad", "stand")),
# 5 Người cha đi kháng chiến
(36, 36, "Toàn", "Vàm kinh nhỏ đổ ra sông lớn; hai nhà lá gần nhau", "day",
 lambda: song(420) + bo_song(-20, 1300, 520) + nha_la(260, 520, 0.6) + nha_la(760, 520, 0.6) + dua(1100, 560, 0.85) + label(640, 80, "vàm kinh đổ ra sông Cửu Long", 22)),
(37, 37, "Trung", "Ông Sáu và bác Ba khoác ba lô lên đường", "day",
 lambda: BEN2() + balo(560, 700, 0.95, flip=True) + figure(560, 700, 0.95, "ongsau_cu", "stern", "stand", flip=True) + balo(780, 700, 0.95, flip=True) + figure(780, 700, 0.95, "bacba_tre", "stern", "stand", flip=True)),
(38, 39, "Trung", "Má Thu bế bé Thu chưa đầy một tuổi đứng ở bến nhìn theo", "day",
 lambda: BEN(boat=False) + figure(420, 690, 1.0, "mathu", "sad", "stand", arms=[(30, 40, 110, 140, "baby")])),
(40, 40, "Cận", "Tấm ảnh nhỏ ba chụp chung với má", "day",
 lambda: lib.rect(0, 0, 1280, 720, "#5A4430") + khung_anh(640, 340, 1.4)),
(41, 42, "Trung", "Ông Sáu ở chiến khu ngồi nhìn tấm ảnh, nhớ con", "night",
 lambda: rung("night") + lan(640, 640, 1.0, "night") + figure(600, 640, 1.0, "ongsau_cu", "sad", "sit_cross", arms=[(30, 40, 140, 100, "photo")])),
(43, 45, "Cận", "Cận mặt ông Sáu với vết thẹo dài trên má phải", "dusk",
 lambda: rung("dusk") + khoi(300, 300, 1.0, 0.4) + figure(640, 720, 1.15, "ongsau", "sad", "bust")),
# 6 Tám năm sau
(46, 48, "Toàn", "Xuồng ba lá chở ông Sáu và bác Ba trên sông, nhãn tám năm sau · ba ngày phép", "day",
 lambda: song(420) + dua_nuoc(140, 480, 0.5) + xuong(700, 610, 1.0) + balo(640, 606, 0.85) + figure(640, 606, 0.85, "ongsau", "smile", "stand") + figure(820, 606, 0.85, "bacba", "calm", "stand", flip=True, arms=[(30, 40, 70, 90, "oar")]) + xuong(700, 610, 1.0, front=True)
         + label(640, 90, "tám năm sau · ba ngày phép", 26)),
(49, 50, "Trung", "Từ xuồng nhìn vào bờ: bé Thu áo đỏ chơi trước sân nhà lá", "day",
 lambda: BEN() + figure(300, 660, 0.9, "bethu", "smile", "stand", arms=[(30, 40, 80, 150, "open")]) + xuong(1040, 650, 0.9) + figure(1000, 646, 0.9, "ongsau", "shock", "stand", flip=True) + xuong(1040, 650, 0.9, front=True)),
(51, 52, "Trung", "Ông Sáu nhảy lên bờ, khom người dang tay chờ con", "day",
 lambda: BEN() + figure(300, 660, 0.9, "bethu", "shock", "stand") + figure(620, 650, 0.95, "ongsau", "smile", "stand", flip=True, arms=[(30, 40, 120, 120, "open"), (40, 40, 110, 130, "open")])
         + xuong(1010, 640, 0.9) + figure(1060, 640, 0.9, "bacba", "smile", "stand", flip=True, arms=[(30, 40, 70, 90, "oar")]) + xuong(1010, 640, 0.9, front=True)),
(53, 54, "Cận", "Bé Thu giật mình, tròn mắt nhìn người lạ", "day",
 lambda: BEN() + figure(560, 720, 1.1, "bethu", "shock", "bust")),
(55, 55, "Trung", "Bé Thu vụt chạy vào nhà gọi má", "day",
 lambda: BEN() + figure(200 + (tt() * 30) % 60, 660, 0.9, "bethu", "fear", "stand", flip=True, arms=[(30, 40, 100, 20, "open")]) + figure(640, 650, 0.95, "ongsau", "shock", "stand", flip=True)),
(56, 58, "Trung", "Ông Sáu đứng sững, hai tay buông thõng, vết thẹo giần giật", "day",
 lambda: BEN() + figure(640, 690, 1.05, "ongsau", "sad", "stand", flip=True)),
(59, 59, "Toàn", "Bến sông lặng; ông Sáu đứng một mình trên bờ, xa xa ngôi nhà", "dusk",
 lambda: BEN("dusk") + figure(620, 650, 0.8, "ongsau", "sad", "stand", flip=True)),
# 7 Bình phẩm 1
(60, 61, "Trung", "Người dẫn chuyện; con sông chia hai bờ: một bên người đi, một bên mẹ con ở nhà", "day",
 lambda: giay() + lib.rect(820, 0, 120, 720, "#9AB0A8") + figure(700, 600, 0.6, "ongsau", "calm", "stand") + figure(1100, 600, 0.6, "mathu", "sad", "stand", flip=True) + label(880, 80, "khoảng cách", 24)),
(62, 64, "Trung", "Người dẫn chuyện; tấm ảnh ba khi chưa có thẹo và khuôn mặt có vết thẹo đặt cạnh nhau", "day",
 lambda: giay() + khung_anh(700, 300, 0.85) + figure(1010, 560, 0.62, "ongsau", "sad", "bust") + label(860, 520, "chiến tranh vẽ lại khuôn mặt", 22)),
(65, 66, "Trung", "Người dẫn chuyện; bé Thu áp tấm ảnh vào ngực, mỉm cười", "day",
 lambda: giay() + figure(860, 700, 1.0, "bethu", "smile", "stand", arms=[(30, 40, 60, 80, "photo")])),
(67, 68, "Trung", "Người dẫn chuyện; người đàn ông bước lên từ xuồng, bóng vết thẹo phủ lên; bé Thu lùi lại", "day",
 lambda: giay() + figure(720, 700, 0.95, "ongsau", "smile", "stand") + figure(1040, 700, 0.9, "bethu", "fear", "stand", flip=True)),
(69, 70, "Cận", "Người dẫn chuyện; ông Sáu đưa tay sờ vết thẹo trên má", "day",
 lambda: giay() + figure(880, 720, 1.05, "ongsau", "sad", "bust", arms=[(30, 40, 30, -10, "open")])),
# 8 Ba ngày không một tiếng ba
(71, 72, "Trung", "Trong nhà lá: ông Sáu ngồi xổm cạnh bé Thu, vỗ về", "day",
 lambda: NHA() + figure(560, 700, 0.95, "ongsau", "smile", "squat", arms=[(30, 40, 140, 120, "open")]) + figure(780, 700, 0.9, "bethu", "stern", "stand")),
(73, 73, "Trung", "Bé Thu gạt tay, đẩy ông ra rồi lùi lại", "day",
 lambda: NHA() + figure(560, 700, 0.95, "ongsau", "sad", "squat") + figure(820, 700, 0.9, "bethu", "angry", "stand", flip=True, arms=[(30, 40, 110, 110, "open")])),
(74, 74, "Trung", "Má Thu cầm roi dọa, bé Thu đứng cúi mặt", "day",
 lambda: NHA() + figure(540, 700, 1.0, "mathu", "angry", "stand", arms=[(30, 40, 130, 60, "point"), (40, 40, 30, 150, "cane")]) + figure(780, 700, 0.9, "bethu", "angry", "stand", flip=True)),
(75, 75, "Trung", "Bé Thu đứng ở góc bếp, nói vọng ra, không nhìn ai", "day",
 lambda: NHA() + bep(1050, 680, 0.7) + figure(920, 700, 0.9, "bethu", "talk", "stand", flip=True) + figure(360, 700, 0.95, "ongsau", "calm", "sit_bench") + bo_van(360, 700, 260)),
(76, 77, "Trung", "Ông Sáu ngồi im trên bộ ván, giả vờ không nghe; bé Thu ở bếp nói tiếp", "day",
 lambda: NHA() + bo_van(400, 700, 360) + figure(400, 636, 0.95, "ongsau", "think", "sit_cross") + bep(1050, 680, 0.7) + figure(920, 700, 0.9, "bethu", "stern", "stand", flip=True)),
(78, 79, "Trung", "Nồi cơm to sôi sùng sục trên bếp; bé Thu đứng nhìn, lo lắng", "day",
 lambda: NHA(photo=False) + noi_com(760, 680, 1.4) + figure(480, 700, 0.95, "bethu", "worry", "stand")),
(80, 80, "Trung", "Bé Thu quay nhìn ông Sáu, nói trống không", "day",
 lambda: NHA(photo=False) + noi_com(900, 680, 1.2) + figure(700, 700, 0.9, "bethu", "talk", "stand", flip=True) + bo_van(330, 700, 300) + figure(330, 636, 0.95, "ongsau", "calm", "sit_cross")),
(81, 82, "Trung", "Bác Ba ngồi bên dụ, ngón tay chỉ về ông Sáu; bé Thu lắc đầu", "day",
 lambda: NHA(photo=False) + bo_van(400, 700, 440) + figure(300, 636, 0.9, "ongsau", "calm", "sit_cross") + figure(480, 636, 0.9, "bacba", "smile", "sit_cross", arms=[(30, 40, 140, 60, "point")])
         + figure(850, 700, 0.9, "bethu", "angry", "stand", flip=True, nod=8 * math.sin(tt() * 6))),
(83, 84, "Trung", "Bé Thu loay hoay lấy vá múc từng vá nước cơm, mặt nhăn nhó", "day",
 lambda: NHA(photo=False) + noi_com(760, 680, 1.3) + figure(560, 700, 0.95, "bethu", "angry", "stand", arms=[(30, 40, 140, 80, "ladle")])),
(85, 87, "Cận", "Ông Sáu ngồi nhìn con, lắc đầu, cười mà mắt buồn", "day",
 lambda: NHA() + figure(640, 720, 1.1, "ongsau", "smilecry", "bust", nod=6 * math.sin(tt() * 2))),
# 9 Trứng cá
(88, 88, "Trung", "Bữa cơm trên bộ ván: ông Sáu gắp cái trứng cá to vàng bỏ vào chén con", "dusk",
 lambda: NHA("dusk") + bo_van(640, 700, 780) + mam_com(590, 632, 0.9) + figure(400, 636, 0.88, "ongsau", "smile", "sit_cross", arms=[(30, 40, 190, 90, "chopegg")])
         + figure(800, 636, 0.62, "bethu", "stern", "sit_cross", flip=True, arms=[(30, 40, 90, 60, "bowl")]) + figure(1000, 636, 0.86, "mathu", "calm", "sit_cross", flip=True)),
(89, 90, "Trung", "Bé Thu hất cái trứng ra khỏi chén, cơm văng tung tóe", "dusk",
 lambda: NHA("dusk") + bo_van(640, 700, 780) + mam_com(590, 632, 0.9) + figure(400, 636, 0.88, "ongsau", "shock", "sit_cross")
         + figure(800, 636, 0.62, "bethu", "angry", "sit_cross", flip=True, arms=[(30, 40, 90, 60, "bowl")]) + figure(1000, 636, 0.86, "mathu", "shock", "sit_cross", flip=True)
         + lib.ell(700 + 30 * math.sin(tt() * 2), 430 - 20 * abs(math.sin(tt() * 2)), 13, 9, "#E8B040", 2.5) + "".join(lib.ell(620 + k * 30, 560 - (k % 3) * 20, 5, 4, "#F4F0E4", 1.5) for k in range(6))),
(91, 92, "Trung", "Ông Sáu nổi giận vung tay đánh vào mông con, miệng quát", "dusk",
 lambda: NHA("dusk") + bo_van(640, 700, 780) + mam_com(560, 632, 0.9) + figure(640, 700, 0.95, "ongsau", "angry", "stand", arms=[(30, 40, 150, 140 + 20 * math.sin(tt() * 4), "open")])
         + figure(820, 636, 0.62, "bethu", "angry", "sit_cross", flip=True)),
(93, 94, "Trung", "Ba khả năng thoáng hiện mờ: khóc, ném đũa, bỏ chạy; rồi gạch đi", "dusk",
 lambda: NHA("dusk") + "".join(lib.g(figure(x, 640, 0.6, "bethu", e, "stand"), "", 0.35) + label(x, 300, t, 18) for x, e, t in ((380, "cry", "khóc?"), (640, "angry", "ném đũa?"), (900, "fear", "bỏ chạy?")))
         + (ST([(260, 470), (1020, 370)], 8, "#8A2A1E") if tt() > 3 else "")),
(95, 95, "Cận", "Bé Thu ngồi im, đầu cúi gằm, không khóc", "dusk",
 lambda: NHA("dusk") + figure(640, 720, 1.1, "bethu", "stern", "bust", nod=18)),
(96, 96, "Trung", "Bé Thu gắp lại cái trứng cá vào chén, lặng lẽ đứng dậy rời mâm", "dusk",
 lambda: NHA("dusk") + bo_van(560, 700, 620) + mam_com(520, 632, 0.9) + figure(300, 636, 0.88, "ongsau", "sad", "sit_cross") + figure(820, 700, 0.9, "bethu", "stern", "stand", flip=False, arms=[(30, 40, 70, 90, "bowl")])),
(97, 98, "Trung", "Bé Thu ở bến, mở sợi lòi tói khua rổn rảng rồi bơi xuồng qua sông", "dusk",
 lambda: song(430, "dusk") + bo_song(-20, 420, 540, "dusk") + dua(80, 580, 0.95, tod="dusk") + ben(300, 560, 1.0, "dusk") + ST([(320, 560), (360, 600 + 6 * math.sin(tt() * 12)), (420, 620)], 4, "#8A8A90")
         + xuong(780, 640, 0.8, tod="dusk") + figure(800, 636, 0.62, "bethu", "angry", "stand", arms=[(30, 40, 60, 70, "oar")]) + xuong(780, 640, 0.8, tod="dusk", front=True)),
(99, 99, "Trung", "Má Thu đứng trên bến gọi với theo; chiếc xuồng nhỏ dần giữa sông", "dusk",
 lambda: song(430, "dusk") + bo_song(-20, 420, 540, "dusk") + ben(300, 560, 1.0, "dusk") + figure(360, 548, 0.9, "mathu", "worry", "stand", flip=False, arms=[(30, 40, 40, 30, "open")])
         + xuong(1000, 560, 0.45, tod="dusk") + figure(1010, 556, 0.32, "bethu", "angry", "stand", arms=[(30, 40, 60, 70, "oar")]) + xuong(1000, 560, 0.45, tod="dusk", front=True)),
# 10 Bình phẩm 2
(100, 101, "Trung", "Người dẫn chuyện; nhãn \"bướng\", \"hư\" dán lên hình bé Thu", "day",
 lambda: giay() + figure(860, 690, 0.95, "bethu", "angry", "stand") + label(1060, 260, "bướng?", 26) + label(680, 330, "hư?", 26)),
(102, 104, "Trung", "Người dẫn chuyện; bé Thu dang tay che chắn tấm ảnh ba", "day",
 lambda: giay() + khung_anh(1000, 330, 0.8) + figure(760, 690, 0.95, "bethu", "stern", "stand", arms=[(30, 40, 150, 80, "open"), (40, 40, 140, 100, "open")])),
(105, 106, "Trung", "Người dẫn chuyện; chữ BA treo trên tấm ảnh; người có thẹo đứng ngoài khung", "day",
 lambda: giay() + khung_anh(760, 330, 0.8) + label(760, 80, "ba", 34) + figure(1080, 690, 0.8, "ongsau", "sad", "stand", flip=True, op=0.7)),
(107, 108, "Trung", "Người dẫn chuyện; bé Thu bị đánh mà không khóc, môi mím chặt", "day",
 lambda: giay() + figure(860, 720, 1.05, "bethu", "angry", "bust")),
(109, 110, "Trung", "Người dẫn chuyện; cái trứng cá trong chén và sợi xích lòi tói", "day",
 lambda: giay() + lib.g(M._prop("bowl", 0, 0, 0, lambda u, v: (u, v))[0], "translate(620,380) scale(3)") + lib.ell(700, 290, 26, 18, "#E8B040", 3)
         + "".join(lib.ell(900 + k * 34, 330 + 10 * math.sin(k + tt() * 6), 18, 12, "none", 5) for k in range(6))),
(111, 112, "Trung", "Người dẫn chuyện; bé Thu tám tuổi đứng cạnh bóng cô giao liên mười tám tuổi", "day",
 lambda: giay() + figure(720, 690, 0.8, "bethu", "stern", "stand") + figure(1000, 690, 0.95, "thulon", "stern", "stand", op=0.6) + label(860, 120, "cứng cỏi", 26)),
# 11 Đêm nhà ngoại
(113, 114, "Trung", "Đêm nhà ngoại: bé Thu nằm trằn trọc trên bộ ván, đèn dầu leo lét", "night",
 lambda: NHA("night", lamp=True, photo=False) + bo_van(620, 700, 560) + figure(640, 636, 0.62, "bethu", "worry", "lie")),
(115, 116, "Trung", "Bà ngoại ngồi mép ván hỏi; bé Thu nằm nghiêng trả lời, tay chỉ lên má mình", "night",
 lambda: NHA("night", lamp=True, photo=False) + bo_van(600, 700, 560) + figure(620, 636, 0.62, "bethu", "talk", "lie") + figure(880, 700, 0.86, "bangoai", "calm", "sit_bench", flip=True, arms=[(30, 40, 100, 80, "fan")])),
(117, 119, "Trung", "Bà ngoại kể chuyện, tay khoa; bong bóng: ông Sáu trúng đạn giặc Pháp (không máu)", "night",
 lambda: NHA("night", lamp=True, photo=False) + bo_van(560, 700, 520) + figure(560, 636, 0.62, "bethu", "worry", "lie") + figure(840, 700, 0.86, "bangoai", "talk", "sit_bench", flip=True)
         + bubble(860, 200, 380, 220, khoi(800, 250, 0.4, 0.5) + figure(900, 300, 0.5, "ongsau_cu", "shock", "bust", arms=[(30, 40, 20, -10, "open")]))),
(120, 121, "Trung", "Bà ngoại xoa đầu bé Thu; tấm ảnh hiện mờ trên vách", "night",
 lambda: NHA("night", lamp=True, photo=False) + khung_anh(640, 260, 0.6, op=0.6) + bo_van(600, 700, 560) + figure(620, 636, 0.62, "bethu", "sad", "lie") + figure(860, 700, 0.86, "bangoai", "smile", "sit_bench", flip=True, arms=[(30, 40, 120, 130, "open")])),
(122, 123, "Trung", "Bé Thu nằm im rồi trở mình qua lại, thở dài", "night",
 lambda: NHA("night", lamp=True, photo=False) + bo_van(620, 700, 560) + figure(640, 636, 0.62, "bethu", "think", "lie", flip=int(tt()) % 2 == 1)),
(124, 125, "Toàn", "Ngoài trời, sông đêm chuyển sang hừng đông; nhà lá ngoại le lói đèn", "dawn",
 lambda: song(440, "dawn") + bo_song(-20, 760, 520, "dawn") + nha_la(380, 530, 0.75, "dawn", lit=True) + dua(90, 560, 0.9, tod="dawn")),
# 12 Tiếng thét gọi ba
(126, 127, "Toàn", "Sáng: bà con tiễn đông trước sân; bà ngoại dắt bé Thu về", "dawn",
 lambda: BEN2("dawn") + figure(560, 690, 0.8, "langnu", "calm", "stand") + figure(660, 690, 0.82, "langnam", "smile", "stand", flip=True) + balo(800, 690, 0.85) + figure(800, 690, 0.85, "ongsau", "smile", "stand", flip=True)
         + figure(300, 700, 0.8, "bangoai", "calm", "stand", arms=[(30, 40, 90, 150, "open")]) + figure(400, 700, 0.62, "bethu", "think", "stand")),
(128, 129, "Trung", "Bé Thu đứng nép góc nhà lá, lặng lẽ nhìn mọi người vây quanh ba", "dawn",
 lambda: BEN2("dawn") + figure(300, 690, 0.8, "bethu", "think", "stand") + figure(760, 690, 0.85, "langnu", "smile", "stand") + balo(900, 690, 0.9) + figure(900, 690, 0.9, "ongsau", "smile", "stand", flip=True) + figure(1040, 690, 0.85, "langnam", "smile", "stand", flip=True)),
(130, 132, "Cận", "Cận mặt bé Thu: đôi mắt to, nghĩ ngợi sâu xa", "dawn",
 lambda: BEN2("dawn") + figure(640, 720, 1.15, "bethu", "think", "bust")),
(133, 135, "Trung", "Ông Sáu quay lại nhìn con, muốn ôm mà không dám, khẽ chào", "dawn",
 lambda: BEN2("dawn") + balo(560, 700, 1.0) + figure(560, 700, 1.0, "ongsau", "sad", "stand", arms=[(30, 40, 70, 150, "open")]) + figure(880, 700, 0.85, "bethu", "think", "stand", flip=True)),
(136, 137, "Cận", "Bé Thu thét lên gọi ba, miệng há to, nước mắt", "dawn",
 lambda: BEN2("dawn") + figure(640, 720, 1.15, "bethu", "cry", "bust") + "".join(ST([(820 + k * 30, 300 - k * 20), (860 + k * 30, 280 - k * 20)], 4, None, 0.5 + 0.4 * abs(math.sin(tt() * 6 + k))) for k in range(3))),
(138, 138, "Trung", "Bé Thu chạy xô tới, nhảy thót lên ôm cổ ba", "dawn",
 lambda: BEN2("dawn") + balo(560, 700, 1.0) + hug(560)),
# 13 Nụ hôn lên vết thẹo
(139, 139, "Trung", "Bé Thu ôm chặt cổ ba, vừa khóc vừa nói không cho ba đi", "dawn",
 lambda: BEN2("dawn") + balo(600, 700, 1.0) + hug(600) + figure(950, 690, 0.88, "mathu", "cry", "stand", flip=True)),
(140, 142, "Cận", "Bé Thu hôn lên vết thẹo dài trên má ba", "dawn",
 lambda: BEN2("dawn") + balo(600, 780, 1.4) + hug(600, 780, kiss=True, s=1.4)),
(143, 144, "Trung", "Hai tay siết cổ, hai chân quắp lấy người ba, đôi vai nhỏ run run", "dawn",
 lambda: BEN2("dawn") + balo(640, 700, 1.0) + hug(640, ex_t="cry")),
(145, 145, "Toàn", "Bà con đứng quanh quay đi lau nước mắt", "dawn",
 lambda: BEN2("dawn") + hug(640) + figure(330, 690, 0.8, "langnu", "cry", "stand", arms=[(30, 40, 30, -10, "towel")]) + figure(440, 690, 0.82, "langnam", "sad", "stand", flip=True)
         + figure(900, 690, 0.88, "mathu", "cry", "stand", flip=True) + figure(1040, 690, 0.88, "bacba", "sad", "stand", arms=[(30, 40, 30, -10, "open")])),
(146, 147, "Cận", "Ông Sáu một tay ôm con, một tay rút khăn lau nước mắt, hôn lên tóc con", "dawn",
 lambda: BEN2("dawn") + figure(600, 760, 1.3, "ongsau", "smilecry", "stand", arms=[(30, 40, 40, -20, "towel"), (40, 40, 140, 150, "open")]) + figure(720, 520, 1.1, "bethu", "closed", "stand", flip=True, arms=[(30, 40, 96, 10, "open")])),
# 14 Lời hứa
(148, 149, "Trung", "Bà ngoại và má Thu dỗ bé Thu buông ba", "dawn",
 lambda: BEN2("dawn") + hug(560) + figure(820, 690, 0.88, "mathu", "sad", "stand", flip=True, arms=[(30, 40, 120, 100, "open")]) + figure(980, 700, 0.8, "bangoai", "sad", "stand", flip=True)),
(150, 152, "Trung", "Ông Sáu hứa với con; bé Thu thôi giữ, nước mắt còn đọng", "dawn",
 lambda: BEN2("dawn") + hug(600, ex_s="smile", ex_t="sad")),
(153, 153, "Cận", "Bé Thu nói, tay chạm lên mái tóc mình: ba mua cho con một cây lược", "dawn",
 lambda: BEN2("dawn") + figure(640, 720, 1.15, "bethu", "smilecry", "bust", arms=[(30, 40, 40, -150, "open")]) + bubble(1000, 200, 260, 140, luoc_to(1000, 200, 0.3, chu=False))),
(154, 154, "Trung", "Bé Thu từ từ tuột xuống, đứng bên ba", "dawn",
 lambda: BEN2("dawn") + balo(560, 700, 1.0) + figure(560, 700, 1.0, "ongsau", "smilecry", "stand", arms=[(30, 40, 150, 160, "open")]) + figure(740, 700 - max(0, 120 - tt() * 40), 0.85, "bethu", "sad", "stand", flip=True)),
(155, 157, "Trung", "Ông Sáu khoác ba lô bước xuống xuồng; bé Thu đứng trên bờ vẫy theo", "dawn",
 lambda: song(440, "dawn") + bo_song(-20, 760, 520, "dawn") + dua(90, 560, 0.9, tod="dawn") + figure(420, 660, 0.85, "bethu", "sad", "stand", arms=[(30, 40, 90, -40, "open")])
         + xuong(1000, 640, 0.9, tod="dawn") + balo(980, 636, 0.9, flip=True) + figure(980, 636, 0.9, "ongsau", "smilecry", "stand", flip=True) + xuong(1000, 640, 0.9, tod="dawn", front=True)),
# 15 Bình phẩm 3
(158, 160, "Trung", "Người dẫn chuyện; nhãn câu hỏi; bé Thu đứng giữa", "day",
 lambda: giay() + figure(860, 690, 0.9, "bethu", "think", "stand") + label(860, 100, "vì sao quá muộn?", 28)),
(161, 163, "Trung", "Người dẫn chuyện; dòng tuổi thơ bình thường mờ nhạt bên trên; bé Thu chỉ có ba ngày", "day",
 lambda: giay() + "".join(lib.g(figure(560 + k * 120, 330, 0.36, "bethu", "smile", "stand"), "", 0.35) for k in range(6)) + label(860, 80, "cả tuổi thơ", 22)
         + figure(760, 690, 0.6, "bethu", "think", "stand") + figure(880, 690, 0.6, "bethu", "stern", "stand") + figure(1000, 690, 0.6, "bethu", "cry", "stand") + label(880, 420, "ba ngày", 22)),
(164, 166, "Trung", "Người dẫn chuyện; đồng hồ cát: tám năm chảy hết, ba ngày còn vài hạt", "day",
 lambda: giay() + dong_ho_cat(860, 330, 1.0, max(0.05, 0.6 - tt() * 0.06)) + label(1080, 200, "8 năm", 22) + label(1080, 460, "3 ngày", 22)),
(167, 169, "Trung", "Người dẫn chuyện; nhiều mái nhà lá dọc sông, mỗi nhà một ngọn đèn chờ", "night",
 lambda: song(440, "night") + "".join(nha_la(520 + k * 200, 520, 0.32, "night", lit=True) for k in range(4)) + label(860, 100, "cả triệu gia đình", 24)),
# 16 Chiến khu
(170, 172, "Toàn", "Rừng miền Đông: đơn vị ngồi ăn bắp luộc dưới lán", "day",
 lambda: rung("day") + lan(640, 640, 1.05) + figure(480, 640, 0.9, "ongsau2", "tired", "sit_cross", arms=[(30, 40, 120, 90, "open")]) + figure(800, 640, 0.9, "bacba", "tired", "sit_cross", flip=True)
         + "".join(SH([(620 + k * 26, 610), (636 + k * 26, 580), (650 + k * 26, 610)], "#E8C050", 2) for k in range(3)) + label(640, 80, "chiến trường miền Đông", 24)),
(173, 174, "Trung", "Đêm, ông Sáu nằm võng giữa rừng, mắt mở trằn trọc", "night",
 lambda: rung("night") + vong(640, 520, 380, "ongsau2", "sad")),
(175, 176, "Trung", "Ông Sáu ngồi dậy trên võng tâm sự với bác Ba, tay ôm đầu", "night",
 lambda: rung("night") + figure(520, 640, 0.95, "ongsau2", "sad", "sit_cross", arms=[(30, 40, 40, -10, "open")]) + figure(800, 640, 0.92, "bacba", "worry", "sit_cross", flip=True)),
(177, 179, "Trung", "Ông Sáu nhìn bàn tay trống; bóng mờ bé Thu chỉ lên tóc; giữa rừng sâu", "night",
 lambda: rung("night") + figure(520, 700, 1.0, "ongsau2", "think", "stand", arms=[(30, 40, 130, 100, "open")]) + figure(880, 700, 0.85, "bethu", "smile", "stand", flip=True, op=0.4, arms=[(30, 40, 40, -150, "open")])),
# 17 Khúc ngà voi
(180, 181, "Trung", "Ông Sáu về căn cứ, mặt hớn hở, giơ khúc ngà khoe bác Ba", "day",
 lambda: rung("day") + lan(820, 640, 0.9) + figure(520, 700, 1.0, "ongsau2", "smile", "stand", arms=[(30, 40, 130, 40, "ivory")]) + figure(860, 700, 0.95, "bacba", "shock", "stand", flip=True)),
(182, 183, "Cận", "Ông Sáu đập dẹp vỏ đạn trên hòn đá thành cây cưa nhỏ", "day",
 lambda: rung("day") + lib.ell(640, 620, 160, 40, "#7A7A70", 4) + figure(480, 640, 1.0, "ongsau2", "focus", "squat", arms=[(30, 40, 150, 90 + 30 * abs(math.sin(tt() * 5)), "fist")])
         + lib.rect(620, 572, 90, 14, "#B8902A", 2.5)),
(184, 184, "Cận", "Ông Sáu cưa từng chiếc răng lược, mạt ngà rơi", "day",
 lambda: rung("day") + lan(640, 640, 1.05) + figure(560, 640, 1.0, "ongsau2", "focus", "sit_cross", arms=[(30, 40, 150 + 12 * math.sin(tt() * 9), 120, "saw"), (40, 40, 140, 110, "ivory")])
         + "".join(lib.circ(640 + (k * 17) % 60, 600 + (k * 7 + tt() * 20) % 30, 2.5, "#EEE4C8", 0) for k in range(10))),
(185, 186, "Trung", "Bác Ba ngồi nhìn ông Sáu tỉ mẩn như người thợ bạc", "day",
 lambda: rung("day") + lan(640, 640, 1.05) + figure(500, 640, 0.95, "ongsau2", "focus", "sit_cross", arms=[(30, 40, 150 + 12 * math.sin(tt() * 9), 120, "saw"), (40, 40, 140, 110, "comb")]) + figure(860, 640, 0.92, "bacba", "smile", "sit_cross", flip=True)),
(187, 187, "Trung", "Ông Sáu dừng tay, cầm cây lược dở dang ngắm, mỉm cười nghĩ về con", "dusk",
 lambda: rung("dusk") + figure(560, 640, 1.0, "ongsau2", "smile", "sit_cross", arms=[(30, 40, 150, 60, "comb")]) + figure(900, 620, 0.6, "bethu", "smile", "stand", flip=True, op=0.35)),
(188, 189, "Đặc tả", "Cận cảnh chiếc lược ngà, dòng chữ khắc hiện dần", "day",
 lambda: lib.rect(0, 0, 1280, 720, "#5A4430") + "".join(ST([(0, 80 + k * 90), (1280, 70 + k * 90)], 3, "#3E2E20", 0.6) for k in range(8)) + luoc_to(640, 300, 1.5, chu=tt() > 2) + label(640, 80, "hơn một tấc · ngang ba phân rưỡi", 22)),
# 18 Bình phẩm 4
(190, 192, "Trung", "Người dẫn chuyện; vỏ đạn và cây cưa nhỏ đặt cạnh nhau", "day",
 lambda: giay() + lib.g(SH([(-20, -90), (20, -90), (22, 60), (-22, 60)], "#C89A3A", 4) + lib.ell(0, -90, 20, 6, "#A07A2A", 3), "translate(720,330) scale(1.6)")
         + lib.g(SH([(-10, -12), (120, -12), (120, 10), (-10, 10)], "#C89A3A", 3) + "".join(ST([(0 + k * 12, 10), (6 + k * 12, 22)], 2.5) for k in range(10)), "translate(900,330) scale(1.6)")),
(193, 195, "Trung", "Người dẫn chuyện; vỏ đạn biến dần thành cưa, rồi thành chiếc lược", "day",
 lambda: giay() + lib.g(SH([(-20, -90), (20, -90), (22, 60), (-22, 60)], "#C89A3A", 4), "translate(620,330)") + ST([(680, 330), (740, 330)], 5) + ST([(730, 320), (744, 330), (730, 340)], 5)
         + lib.g(SH([(-10, -12), (100, -12), (100, 10), (-10, 10)], "#C89A3A", 3), "translate(780,330)") + ST([(910, 330), (960, 330)], 5) + ST([(950, 320), (964, 330), (950, 340)], 5) + luoc_to(1100, 320, 0.4, chu=False)),
(196, 197, "Trung", "Người dẫn chuyện; giữa khói rừng, một khoảng nắng nhỏ chiếu lên đôi bàn tay cầm lược", "dusk",
 lambda: rung("dusk") + khoi(600, 300, 1.0, 0.5) + khoi(1100, 260, 1.0, 0.5) + glow(860, 420, 200, "#FFF0C0", 0.5) + luoc_to(860, 420, 0.45, chu=False)),
(198, 199, "Trung", "Người dẫn chuyện; đêm, ông Sáu ngồi bên võng, mài nhẹ cây lược lên tóc cho bóng", "night",
 lambda: rung("night") + figure(860, 640, 1.0, "ongsau", "smilecry", "sit_cross", arms=[(30, 40, 30, -120 + 10 * math.sin(tt() * 3), "comb")])),
# 19 Trận càn
(200, 201, "Toàn", "Trận càn cuối 1958: rừng khói, máy bay lao qua; nhãn năm", "dusk",
 lambda: rung("dusk") + khoi(260, 300, 1.3, 0.55) + khoi(900, 280, 1.2, 0.5) + may_bay(300 + (tt() * 160) % 1100, 120, 0.9) + label(640, 80, "cuối năm 1958", 26)),
(202, 203, "Trung", "Ông Sáu nằm dưới gốc cây, móc cây lược trong túi đưa lên; bác Ba quỳ bên đón (không máu)", "dusk",
 lambda: rung("dusk") + khoi(980, 260, 1.0, 0.45) + figure(1010, 640, 0.92, "ongsau2", "tired", "lie", arms=[(30, 40, 170, 80, "comb"), (40, 40, 40, 150, "open")])
         + figure(330, 690, 0.95, "bacba", "cry", "kneel2", arms=[(30, 40, 170, 120, "open"), (40, 40, 160, 130, "open")])),
(204, 206, "Cận", "Cận đôi mắt ông Sáu nhìn bác Ba thật lâu", "dusk",
 lambda: rung("dusk") + figure(560, 720, 1.15, "ongsau2", "tired", "bust", flip=False) + figure(980, 720, 0.95, "bacba", "cry", "bust", flip=True)),
(207, 208, "Trung", "Bác Ba cúi sát hứa; ông Sáu nhắm mắt, bàn tay buông nhẹ", "dusk",
 lambda: rung("dusk") + figure(900, 640, 0.92, "ongsau2", "closed", "lie") + figure(420, 690, 0.95, "bacba", "cry", "kneel2", nod=14, arms=[(30, 40, 150, 110, "comb")])),
(209, 209, "Toàn", "Nấm mồ giữa rừng, đồng đội đứng nghiêng đầu", "dawn",
 lambda: rung("dawn") + mo(640, 640, 1.2) + figure(330, 700, 0.85, "bacba", "sad", "stand", nod=14) + figure(950, 700, 0.85, "langnam", "sad", "stand", flip=True, nod=14)),
# 20 Người giữ lời hứa
(210, 212, "Trung", "Nhà lá bên sông bỏ trống, cửa đóng; bác Ba đứng hỏi thăm một người hàng xóm", "day",
 lambda: BEN() + figure(820, 650, 0.9, "bacba", "worry", "stand", flip=True) + figure(1000, 650, 0.85, "langnu", "sad", "stand", flip=True, arms=[(30, 40, 120, 20, "point")])),
(213, 213, "Trung", "Bác Ba đi trên đường dài qua năm tháng, tay đặt lên túi áo ngực", "day",
 lambda: song(440) + bo_song(-20, 1300, 520) + "".join(dua(x, 560, 0.7) for x in (120, 1160)) + figure(640, 700, 1.0, "bacba", "stern", "stand", arms=[(30, 40, 60, 70, "open")])),
(214, 216, "Trung", "Đêm trên kênh tràm: xuồng đụng địch, cô giao liên nằm phục bên bờ chặn đánh, đoàn rút đi", "night",
 lambda: TRAM("night") + "".join(glow(200 + k * 120, 300, 30, "#FFD070", 0.6 * abs(math.sin(tt() * 8 + k))) for k in range(3))
         + xuong_may(980, 640, 0.8, "night") + figure(980, 630, 0.6, "bacba", "worry", "sit_cross") + xuong_may(980, 640, 0.8, "night", front=True)
         + lib.rect(0, 560, 560, 160, "#1E1E1A") + tram(120, 600, 0.9, "night") + figure(360, 690, 0.95, "thulon", "angry", "kneel", arms=[(30, 40, 150, 60, "fist"), (40, 40, 140, 70, "fist")])),
(217, 218, "Trung", "Sáng hôm sau bên bờ kênh: cô giao liên tươi tỉnh, cười; bác Ba bước tới", "dawn",
 lambda: TRAM("dawn") + lib.rect(0, 560, 1280, 160, "#7A6A4A") + sung_lung(760, 700, 0.95, flip=True) + figure(760, 700, 0.95, "thulon", "smile", "stand", flip=True) + figure(480, 700, 0.95, "bacba", "calm", "stand")),
(219, 220, "Trung", "Bác Ba hỏi tên; cô gái trả lời; nhãn cù lao Giêng, Chợ Mới", "dawn",
 lambda: TRAM("dawn") + lib.rect(0, 560, 1280, 160, "#7A6A4A") + figure(760, 700, 0.95, "thulon", "talk", "stand", flip=True) + figure(480, 700, 0.95, "bacba", "think", "stand") + label(640, 90, "Thu · cù lao Giêng, Chợ Mới", 24)),
(221, 222, "Cận", "Bác Ba hỏi về ba cô; cô gái gật đầu, mắt sững lại", "dawn",
 lambda: TRAM("dawn") + figure(420, 720, 1.0, "bacba", "shock", "bust") + figure(880, 720, 1.0, "thulon", "shock", "bust", flip=True, nod=8 * math.sin(tt() * 3))),
# 21 Chiếc lược đến tay
(223, 223, "Trung", "Bác Ba run run mở túi áo, trao cây lược ngà cho cô gái", "dawn",
 lambda: TRAM("dawn") + lib.rect(0, 560, 1280, 160, "#7A6A4A") + figure(500, 700, 0.95, "bacba", "sad", "stand", arms=[(30, 40, 130, 110, "comb")])
         + figure(780, 700, 0.95, "thulon", "shock", "stand", flip=True, arms=[(30, 40, 130, 120, "open"), (40, 40, 120, 130, "open")])),
(224, 225, "Cận", "Cô giao liên cầm cây lược bằng hai tay, đọc dòng chữ khắc", "dawn",
 lambda: TRAM("dawn") + figure(560, 720, 1.1, "thulon", "sad", "bust") + luoc_to(920, 360, 0.55)),
(226, 226, "Cận", "Cô gái khóc, áp cây lược vào ngực", "dawn",
 lambda: TRAM("dawn") + figure(640, 720, 1.15, "thulon", "cry", "bust", arms=[(30, 40, 50, 60, "comb")])),
(227, 228, "Trung", "Lúc chia tay: bác Ba đặt tay lên vai cô gái, nói thôi ba đi nghe con", "dawn",
 lambda: TRAM("dawn") + lib.rect(0, 560, 1280, 160, "#7A6A4A") + figure(520, 700, 0.95, "bacba", "smilecry", "stand", arms=[(30, 40, 160, 20, "open")]) + figure(760, 700, 0.95, "thulon", "cry", "stand", flip=True, arms=[(30, 40, 60, 80, "comb")])),
(229, 230, "Trung", "Bóng mờ ông Sáu đứng sau lưng bác Ba, đặt tay lên vai bạn", "dawn",
 lambda: TRAM("dawn") + lib.rect(0, 560, 1280, 160, "#7A6A4A") + figure(400, 700, 0.95, "ongsau", "smile", "stand", op=0.4) + figure(560, 700, 0.95, "bacba", "smilecry", "stand") + figure(820, 700, 0.95, "thulon", "sad", "stand", flip=True, arms=[(30, 40, 60, 80, "comb")])),
(231, 232, "Toàn", "Bác Ba bước đi, ngoảnh lại; cô gái đứng bên bờ kênh cầm lược, giữa hàng dừa xơ xác và đọt non", "dawn",
 lambda: song(440, "dawn") + bo_song(-20, 1300, 520, "dawn") + "".join(ST([(x, 560), (x + 10, 330)], 8, "#6A5A44") + ST([(x + 10, 330), (x - 40, 360)], 3, "#6A5A44") + ST([(x + 10, 330), (x + 60, 370)], 3, "#6A5A44") for x in (120, 300, 1000, 1180))
         + "".join(SH([(x - 10, 560), (x, 500), (x + 10, 560)], "#7AAA4A", 2.5) for x in (200, 360, 1080, 1220))
         + figure(500, 690, 0.95, "thulon", "sad", "stand", arms=[(30, 40, 60, 80, "comb")]) + figure(900, 690, 0.8, "bacba", "sad", "stand", flip=False, nod=-6)),
# 22 Bình phẩm 5
(233, 234, "Trung", "Người dẫn chuyện; cuốn sách mở: phần giữa sáng, đầu và cuối bị che", "day",
 lambda: giay() + sach(860, 330, 1.2, open_=True) + lib.rect(620, 200, 90, 280, "#3A3A3A", 0, 0.6) + lib.rect(1010, 200, 90, 280, "#3A3A3A", 0, 0.6) + label(860, 90, "sách giáo khoa chỉ in phần giữa", 22)),
(235, 236, "Trung", "Người dẫn chuyện; một đường thẳng đứt đoạn khép lại thành vòng tròn", "day",
 lambda: giay() + f'<circle cx="860" cy="340" r="200" fill="none" stroke="#6A4A2E" stroke-width="8" stroke-dasharray="{min(1257, tt() * 260):.0f} 2000"/>' + luoc_to(860, 330, 0.35, chu=False)),
(237, 239, "Trung", "Người dẫn chuyện; bé Thu tám tuổi, cô giao liên, bóng ông Sáu thành một hàng", "day",
 lambda: giay() + figure(640, 690, 0.75, "ongsau", "smile", "stand", op=0.45) + figure(840, 690, 0.6, "bethu", "stern", "stand") + sung_lung(1040, 690, 0.8) + figure(1040, 690, 0.8, "thulon", "stern", "stand")),
(240, 240, "Trung", "Người dẫn chuyện; chiếc lược đi qua ba bàn tay", "day",
 lambda: giay() + luoc_to(860, 260, 0.45, chu=False) + label(640, 470, "ông Sáu", 22) + label(860, 470, "bác Ba", 22) + label(1080, 470, "Thu", 22) + ST([(700, 470), (790, 470)], 4) + ST([(920, 470), (1030, 470)], 4)),
# 23 Bình phẩm 6
(241, 243, "Trung", "Người dẫn chuyện; bác Ba đứng bên ông Sáu và bé Thu, nhìn mà không thể giúp", "day",
 lambda: giay() + hug(760, 690, s=0.75) + figure(1080, 690, 0.8, "bacba", "sad", "stand", flip=True)),
(244, 246, "Trung", "Người dẫn chuyện; ba tấm ảnh của bác Ba: chứng kiến, nhận lời ủy thác, trao lược", "day",
 lambda: giay() + "".join(lib.rect(560 + k * 220, 200, 200, 230, "#F2ECDC", 4) for k in range(3))
         + figure(660, 400, 0.4, "bacba", "sad", "stand") + figure(880, 400, 0.4, "bacba", "cry", "kneel2") + figure(1100, 400, 0.4, "bacba", "smilecry", "stand")
         + label(660, 470, "chứng kiến", 18) + label(880, 470, "ủy thác", 18) + label(1100, 470, "giữ lời", 18)),
(247, 248, "Trung", "Người dẫn chuyện; những người lính đi trên đường, trong túi áo là lá thư, kỷ vật", "day",
 lambda: rung("day") + "".join(balo(560 + k * 200, 690, 0.65) + figure(560 + k * 200, 690, 0.65, w, "stern", "stand") for k, w in enumerate(("bacba", "langnam", "ongsau2", "langnam")))),
# 24 Bình phẩm 7
(249, 250, "Trung", "Người dẫn chuyện; bản đồ chiến trường với mũi tên, nhãn 1966", "day",
 lambda: giay() + SH([(560, 120), (1160, 100), (1180, 500), (580, 520)], "#D8CCA8", 4) + "".join(ST([(620 + k * 120, 460), (680 + k * 120, 260)], 6, "#8A2A1E") for k in range(4)) + label(860, 80, "1966", 26)),
(251, 252, "Trung", "Người dẫn chuyện; bản đồ mờ đi, chỉ còn chiếc lược nhỏ giữa trang", "day",
 lambda: giay() + lib.g(SH([(560, 120), (1160, 100), (1180, 500), (580, 520)], "#D8CCA8", 4), "", max(0.1, 1 - tt() * 0.2)) + luoc_to(860, 300, 0.5)),
(253, 255, "Trung", "Người dẫn chuyện; một người cha bế con gái trên bến sông, nắng chiều", "dusk",
 lambda: song(440, "dusk") + bo_song(-20, 1300, 520, "dusk") + dua(1180, 560, 0.85, tod="dusk") + hug(800, 690, ex_s="smile", ex_t="smile", s=0.9)),
# 25 Kết
(256, 257, "Trung", "Người dẫn chuyện; nhãn câu hỏi; bé Thu ôm ba", "day",
 lambda: BEN2() + hug(860, 690, ex_s="smile", ex_t="smile", s=0.9) + label(860, 90, "vì sao quá muộn?", 28)),
(258, 259, "Trung", "Người dẫn chuyện; hai mặt: bé Thu ôm tấm ảnh / đồng hồ cát và vết thẹo", "day",
 lambda: giay() + lib.rect(860, 0, 6, 720, "#8A7A5A") + figure(700, 690, 0.7, "bethu", "stern", "stand", arms=[(30, 40, 60, 80, "photo")]) + dong_ho_cat(1060, 330, 0.6, 0.1)),
(260, 262, "Trung", "Người dẫn chuyện; chiếc lược đi từ rừng về bến sông, tới tay cô gái", "dawn",
 lambda: song(440, "dawn") + bo_song(-20, 1300, 520, "dawn") + figure(860, 690, 0.95, "thulon", "smilecry", "stand", arms=[(30, 40, 60, 80, "comb")]) + glow(880, 450, 120, "#FFF0C0", 0.4)),
(263, 265, "Trung", "Người dẫn chuyện; cuốn sách Chiếc lược ngà và ô bình luận", "day",
 lambda: giay() + sach(700, 340, 0.8) + bubble(1040, 230, 320, 170, text(1040, 225, "Bạn muốn nói", 26, INK, bold=True) + text(1040, 265, "gì với ba?", 26, INK, bold=True))),
(266, 266, "Trung", "Người dẫn chuyện; nút đăng ký trên nền bến sông", "day",
 lambda: song(440) + bo_song(-20, 1300, 520) + dua(1180, 560, 0.85) + lib.rect(720, 230, 280, 80, "#B8302A", 10) + text(860, 282, "ĐĂNG KÝ", 34, "#F8F0E0", bold=True) + label(860, 140, "Bình phẩm văn học", 26)),
(267, 268, "Toàn", "Người dẫn chuyện; cô gái đứng bên bờ kênh cầm cây lược ngà; nhãn Hẹn gặp lại", "dawn",
 lambda: song(440, "dawn") + bo_song(-20, 1300, 520, "dawn") + dua(1180, 560, 0.85, tod="dawn") + figure(860, 690, 0.95, "thulon", "smile", "stand", arms=[(30, 40, 60, 80, "comb")])
         + (label(860, 100, "Hẹn gặp lại!", 40) if tt() > 4 else label(860, 100, "Bình phẩm văn học", 30))),
]

for a, b, sz, desc, tod, f in PLAN:
    TOD_MAP[a] = tod
    S[a] = f

if __name__ == "__main__":
    cur = 1
    for a, b, *_ in PLAN:
        assert a == cur, (a, cur); cur = b + 1
    assert cur == 269, cur
    out = ["# (câu_đầu, câu_cuối, cỡ, hình ảnh, chuyển động, máy quay, âm thanh) — sinh từ scenes_a.PLAN, khớp từng câu lời dẫn",
           "# Cái chết của ông Sáu: không máu, không vết thương; chỉ gợi bằng khói, máy bay xa, bàn tay buông.", "SHOTS = ["]
    for a, b, sz, desc, tod, f in PLAN:
        out.append(f"({a},{b},{sz!r},{desc!r},'',{'Cố định'!r},''),")
    out.append("]"); open("shots.py", "w").write("\n".join(out) + "\n"); print(len(PLAN), "cảnh")
