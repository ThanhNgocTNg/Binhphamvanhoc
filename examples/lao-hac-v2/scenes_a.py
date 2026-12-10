# Lão Hạc — phân cảnh khớp TỪNG CÂU lời dẫn. Mỗi mục: (câu đầu, câu cuối, cỡ, mô tả, thời điểm, hàm vẽ).
# Chạy `python3 scenes_a.py` để sinh shots.py từ PLAN.
from helpers import *
import lib, math, minhhoa as M
S = {}

# ---------------- đạo cụ riêng ----------------
def sepia(): return lib.rect(0, 0, 1280, 720, "#8A6A3A", 0, 0.22) + label(1150, 44, "Hồi tưởng", 22)
def fog(x, y, w, h, op=0.5, drift=0.0):
    return "".join(lib.ell(x + (i * 97) % w + drift * (i % 3 + 1), y + (i * 53) % h, 90, 34, "#E8E4DC", 0, op * 0.5) for i in range(9))
def coins(x, y, n=5, s=1.0):
    return "".join(lib.ell(x, y - i * 9 * s, 24 * s, 8 * s, "#D8C27A", 2.5) for i in range(n))
def ban_tho(x, y):
    o = lib.rect(x - 150, y - 150, 300, 22, "#6A3A22", 3) + lib.rect(x - 140, y - 128, 18, 128, "#5A3018", 2) + lib.rect(x + 122, y - 128, 18, 128, "#5A3018", 2)
    o += lib.rect(x - 34, y - 250, 68, 96, "#E8DCC0", 3) + lib.rect(x - 26, y - 242, 52, 80, "#B89A70", 0) + text(x, y - 196, "Vợ", 16, INK, bold=True)
    o += SH([(x - 70, y - 150), (x - 40, y - 150), (x - 44, y - 186), (x - 66, y - 186)], "#8A6A3A", 2.5)   # bát hương
    o += "".join(lib.line(x - 60 + i * 8, y - 186, x - 64 + i * 10, y - 240, 2.5, "#B83A2A") for i in range(3))
    o += "".join(ST([(x - 56, y - 244), (x - 56 + 12 * math.sin(tt() + i), y - 290 - i * 20)], 2, "#D8D4CC", 0.5) for i in range(2))
    o += lib.ell(x + 60, y - 160, 20, 10, "#C8A050", 2) + SH([(x + 44, y - 160), (x + 76, y - 160), (x + 70, y - 196), (x + 50, y - 196)], "#E8B060", 2)
    return o
def mam_cau(x, y):
    o = lib.ell(x, y, 120, 26, "#9A3A2A", 3) + "".join(lib.circ(x - 70 + i * 26, y - 16 - (i % 2) * 8, 13, "#6A8A3A", 2.5) for i in range(6))
    o += SH([(x + 150, y + 20), (x + 140, y - 60), (x + 160, y - 90), (x + 200, y - 90), (x + 220, y - 60), (x + 210, y + 20)], "#8A6A4A", 3) + text(x + 180, y - 30, "rượu", 15, "#F4EAD6", bold=True)
    o += coins(x - 200, y + 20, 8) + coins(x - 150, y + 20, 6) + text(x - 175, y - 100, "100 đồng", 16, INK, bold=True)
    return o
def long_(x, y, col="#B8302A"):   # lọng che đám rước
    return ST([(x, y), (x, y - 220)], 5, "#6A4A2A") + SH([(x - 70, y - 200), (x, y - 250), (x + 70, y - 200)], col, 3) + "".join(ST([(x - 60 + i * 30, y - 202), (x - 60 + i * 30, y - 184)], 3, "#E8C050") for i in range(5))
def cay_cao_su(x, y, s=1.0):
    o = SH([(-14, 0), (14, 0), (10, -300), (-10, -300)], "#6A6A58", 3) + "".join(ST([(-10, -100 - i * 26), (10, -112 - i * 26)], 2, "#E8E2D2", 0.7) for i in range(3))
    o += lib.ell(0, -116, 6, 4, "#E8E2D2", 1.5) + "".join(ST([(0, -260), (dx * 0.6, -300 - abs(dx) * 0.2)], 4, "#6A6A58") for dx in (-90, -30, 40, 100))
    for i, (cx, cy) in enumerate([(-80, -310), (-30, -350), (30, -360), (90, -320), (0, -300), (-50, -280), (60, -280)]):
        o += lib.poly([(cx - 34, cy), (cx - 10, cy - 22), (cx + 26, cy - 18), (cx + 36, cy + 4), (cx + 8, cy + 18), (cx - 24, cy + 14)], "#3E5A36" if i % 2 else "#4E6A40")
    return lib.g(o, f"translate({x},{y}) scale({s})")
def cong_lang(x, y, txt="LÀNG VŨ ĐẠI"):
    o = lib.rect(x - 160, y - 260, 40, 260, "#8A7A62", 3) + lib.rect(x + 120, y - 260, 40, 260, "#8A7A62", 3)
    o += lib.poly([(x - 200, y - 260), (x + 200, y - 260), (x + 170, y - 300), (x - 170, y - 300)], "#6A4A30") + lib.rect(x - 110, y - 246, 220, 40, "#E8DCC0", 3) + text(x, y - 218, txt, 20, INK, bold=True)
    return o
def nui_sach(x, y, n=5):
    return "".join(lib.rect(x - 50 + (i % 2) * 6, y - 18 * (i + 1), 100, 18, ["#6A3A2A", "#2E4A6A", "#5A6A3A", "#8A6A2A"][i % 4], 2.5) for i in range(n))
def va_li(x, y, s=1.0, open_=False, books=1):
    o = lib.rect(-90, -70, 180, 70, "#6A4A2E", 3) + lib.rect(-22, -84, 44, 14, "#4A3420", 2)
    if open_:
        o = lib.rect(-90, -40, 180, 40, "#6A4A2E", 3) + lib.poly([(-90, -40), (90, -40), (80, -150), (-80, -150)], "#7A5A3A") + lib.rect(-80, -36, 160, 30, "#3A2A1E", 0)
        o += "".join(lib.rect(-70 + i * 30, -36, 24, 30, "#8A3A2A", 2) for i in range(books))
    return lib.g(o, f"translate({x},{y}) scale({s})")
def can(x, y, tilt=0, left="", right=""):
    o = lib.rect(x - 8, y - 200, 16, 200, "#6A5A3A", 3) + lib.rect(x - 60, y - 10, 120, 16, "#6A5A3A", 3)
    o += lib.g(ST([(x - 200, y - 200), (x + 200, y - 200)], 7, "#6A5A3A") + left + right, f"rotate({tilt} {x} {y-200})")
    return o
def ngoi_lay(x, y, s=1.0, who="lao", flip=False, cover="#6A5A4A"):
    """Người nằm trên chõng (ốm): vẽ nhân vật xoay ngang, chăn đắp ngang người."""
    body = figure(0, 0, 1.0, who, "tired", "stand")
    return lib.g(lib.g(body, "rotate(-90)") + lib.poly([(-250, -62), (-10, -62), (-10, 64), (-250, 64)], cover) + lib.rect(-420, 30, 110, 36, "#E8E2D2", 3), f"translate({x},{y}) scale({-s if flip else s},{s})")
def nha_trong(lamp=True, tod="night"):
    o = interior(tod)
    if lamp: o += den_dau(640, 470, 0.9) + glow(640, 420, 360, "#FFC870", 0.25)
    return o
def bubble(x, y, w, h, body=""):
    return SH([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], "#F4EEDE", 3) + "".join(lib.circ(x - w / 2 + 20 - i * 18, y + h / 2 + 16 + i * 14, 8 - i * 2, "#F4EEDE", 2.5) for i in range(3)) + body
def x_mark(x, y, r=40): return ST([(x - r, y - r), (x + r, y + r)], 8, "#B83A2A") + ST([(x + r, y - r), (x - r, y + r)], 8, "#B83A2A")
def road(tod=None):
    tod = tod or TOD(); c = {"night": "#3A3A3E", "dusk": "#9A7A58"}.get(tod, "#C2A87E")
    return lib.poly([(560, 470), (720, 470), (1100, 720), (180, 720)], c)
def hand_of(x, y, s, who, flip, ax, ay):
    h = M.MH.get(who, {}).get("h", 1.0); f = -1 if flip else 1
    return x + f * s * ax, y + s * (-340 * h + ay)
def held_dog_upside(x, y, s):   # chó bị dốc ngược: hai chân sau trong tay, đầu chúc xuống đất
    return lib.g(M.cho(0, 0, s, pose="stand", mood="fear"), f"translate({x - 100 * s},{y + 70 * s}) rotate(90)")

# ---------------- kế hoạch cảnh ----------------
PLAN = [
# 1 Mở đầu
(1, 2, "Trung", "Lão Hạc ngồi bên chõng ăn bát rau, gói vải 30 đồng trên chõng, ba sào vườn phía sau", "day",
 lambda: bg_lang(None, house_x=1040, house_s=0.75) + vuon(520) + label(880, 430, "ba sào vườn", 22) + chong(560, 660, 380)
         + bat(470, 590, 0.8, "rau") + bat(530, 590, 0.7, "chuoi") + goi_vai(690, 592, 0.9) + label(700, 520, "30 đồng", 20)
         + figure(330, 680, 0.85, "lao", "tired", "sit", arms=[(30, 40, 130, 70, "chopsticks"), (40, 40, 110, 90, "bowl")])),
(3, 3, "Trung", "Lão Hạc đứng ở cổng nhà Binh Tư, nhận gói giấy nhỏ", "dusk",
 lambda: bg_lang(None, house_x=1000, house_s=0.8) + rao(0, 400, 640) + rao(760, 1280, 640)
         + figure(500, 690, 0.9, "lao", "calm", "stand", arms=[(30, 40, 120, 80, "open")])
         + figure(780, 690, 0.9, "binhtu", "sly", "stand", flip=True, arms=[(30, 40, 150, 70, "packet")]) + label(640, 60, "Xin một ít bả chó", 24)),
(4, 5, "Toàn", "Đêm, nhà tranh lão Hạc sáng đèn; dân làng tụ ngoài cửa xì xào, không ai hiểu vì sao", "night",
 lambda: bg_lang(None, house_x=640, house_s=0.95, lit=True) + glow(640, 420, 300, "#FFC870", 0.2)
         + figure(300, 700, 0.75, "danong", "worry", "stand") + figure(420, 700, 0.72, "danba", "think", "stand")
         + figure(900, 700, 0.75, "xien", "suspect", "stand", flip=True) + figure(1020, 700, 0.72, "danba", "worry", "stand", flip=True)
         + text(640, 140, "?", 90, "#F2E4B0", bold=True)),
(6, 6, "Trung", "Hai người biết: Binh Tư (kẻ trộm) và ông giáo (sát vách), cùng nhìn về nhà lão Hạc", "night",
 lambda: bg_lang(None, house_x=640, house_s=0.7, lit=True) + figure(240, 700, 0.9, "binhtu", "suspect", "stand") + label(240, 230, "kẻ trộm", 20)
         + figure(1040, 700, 0.9, "giao", "sad", "stand", flip=True) + label(1040, 230, "ông giáo", 20)),
(7, 8, "Trung", "Một bên vườn và 30 đồng, một bên gói bả; câu hỏi lớn", "day",
 lambda: sky_v("dusk") + ground(520, tod="dusk") + vuon(560, "dusk") + goi_vai(340, 470, 1.5) + label(340, 360, "có tiền, có đất", 24)
         + SH([(900, 470), (980, 466), (984, 520), (904, 524)], "#E2D6B4", 4) + label(940, 380, "gói bả", 24)
         + label(640, 120, "Chết vì nghèo,", 40) + label(640, 190, "hay vì không muốn phiền ai?", 40, "#F2D060")),
# 2 Giới thiệu
(9, 10, "Trung", "Người dẫn chuyện chào; cuốn sách Lão Hạc của Nam Cao", "day",
 lambda: sky_v("day") + tre(1180, 560, 300) + ground(560) + lib.rect(620, 220, 300, 380, "#8A5A3A", 6) + lib.rect(640, 240, 260, 340, "#E8DCC0", 0)
         + text(770, 360, "LÃO HẠC", 40, INK, bold=True) + text(770, 420, "Nam Cao", 26, "#6A3A2A") + figure(1040, 690, 0.6, "lao", "calm", "stand", flip=True)),
(11, 11, "Toàn", "Đồng chiêm trũng ngập nước, lũy tre; nhãn: làng Đại Hoàng, Lý Nhân, Hà Nam", "day",
 lambda: sky_v() + tre(200, 420, 260) + tre(1100, 420, 240) + ground(420) + "".join(ao(160 + i * 320, 560 + (i % 2) * 60, 360) for i in range(4))
         + label(640, 80, "Làng Đại Hoàng · phủ Lý Nhân · Hà Nam", 28) + label(640, 140, "đồng chiêm trũng, quanh năm nghèo đói", 22)),
(12, 12, "Trung", "Gia đình nông dân: bố mẹ già nhìn người con trai được cho ăn học, ôm chồng sách", "day",
 lambda: bg_lang(None, house_x=980, house_s=0.8) + figure(300, 700, 0.85, "danong", "smile", "stand") + figure(430, 700, 0.8, "danba", "smile", "stand")
         + figure(660, 700, 0.85, "namcao", "focus", "stand", flip=True, arms=[(30, 40, 90, 100, "book")]) + label(640, 60, "người duy nhất được ăn học", 24)),
(13, 14, "Trung", "Người thanh niên gầy xách va li đi Sài Gòn bôn ba rồi ốm yếu trở về", "day",
 lambda: sky_v("dusk") + ground(500, tod="dusk") + road("dusk") + label(980, 120, "Sài Gòn · hơn 3 năm", 26)
         + figure(520 + tt() * 25, 700, 0.9, "namcao", "tired", "stand", arms=[(30, 40, 40, 150, "bindle")])),
(15, 16, "Trung", "Lớp học trường tư ở Hà Nội; rồi biển 'Đóng cửa' khi quân Nhật vào", "day",
 lambda: interior("day") + lib.rect(160, 120, 440, 240, "#2E3A30", 6) + text(380, 250, "Bài học", 30, "#E8E4D8")
         + figure(700, 700, 0.9, "namcao", "talk" if tt() < 4 else "sad", "stand", flip=True, arms=[(30, 40, 110, 40, "point")])
         + "".join(figure(920 + i * 110, 700, 0.55, "cobe", "focus", "sit", flip=True) for i in range(3))
         + (lib.rect(0, 0, 1280, 720, "#000000", 0, 0.35) + label(500, 470, "TRƯỜNG ĐÓNG CỬA", 44, "#E8DCC0", "#7A1E1E") if tt() > 4 else "")),
(17, 18, "Toàn", "Cổng làng Vũ Đại, lũy tre; lão Hạc đi trên đường làng", "day",
 lambda: bg_lang(None, house_x=None) + cong_lang(640, 560) + road() + figure(760 + tt() * 15, 700, 0.6, "lao", "calm", "stand")),
(19, 19, "Trung", "Cuốn truyện ngắn Lão Hạc trên bàn, đèn dầu; nhãn 1943", "night",
 lambda: nha_trong(True) + lib.rect(320, 470, 640, 30, "#5A3E26", 4) + lib.rect(720, 380, 180, 90, "#8A5A3A", 3) + text(810, 432, "Lão Hạc", 22, "#F4EAD6", bold=True) + label(640, 120, "1943", 40)),
(20, 20, "Trung", "Nam Cao đi kháng chiến, tay nải trên đường rừng; nhãn 1951", "day",
 lambda: sky_v("dawn") + tre(200, 500, 300, tod="dawn") + tre(1100, 500, 280, tod="dawn") + ground(500, tod="dawn") + road("dawn")
         + figure(600 + tt() * 20, 700, 0.85, "namcao", "stern", "stand", arms=[(30, 40, 40, 150, "bindle")]) + label(640, 80, "Kháng chiến · hy sinh năm 1951", 26)),
(21, 21, "Trung", "Cuốn sách mở dưới đèn dầu: mời tìm đọc nguyên tác", "night",
 lambda: nha_trong(True) + lib.rect(320, 470, 640, 30, "#5A3E26", 4) + book(820, 440, 1.6, True) + label(640, 110, "Hãy tìm đọc nguyên tác", 30)),
# 3 Trước khi bắt đầu
(22, 23, "Trung", "Ngọn đèn dầu leo lét bên cuốn sách; nhãn: kể toàn bộ truyện, không tả nặng nề", "night",
 lambda: nha_trong(True) + label(640, 140, "Kể toàn bộ câu chuyện, kể cả đoạn kết", 28) + label(640, 210, "không đi vào chi tiết nặng nề", 22, "#E8E4D8")),
(24, 25, "Trung", "Ô bình luận trên nền làng quê", "day",
 lambda: bg_lang(None, house_x=1000, house_s=0.7) + bubble(560, 300, 520, 200, text(560, 290, "Bạn nghĩ sao?", 40, INK, bold=True) + text(560, 345, "Để lại bình luận nhé", 24, "#6A4A2E"))),
# 4 Tóm tắt 1
(26, 27, "Trung", "Lão Hạc: già, lưng còng, quấn khăn, áo nâu, vác cuốc đi làm thuê", "day",
 lambda: bg_lang(None, house_x=1020, house_s=0.75) + vuon(560) + figure(500 + tt() * 12, 700, 1.0, "lao", "calm", "stand", arms=[(30, 40, 60, 60, "hoe")]) + label(500, 70, "Lão Hạc", 28)),
(28, 28, "Trung", "Hồi tưởng: lão Hạc dắt đứa con nhỏ đứng trước mảnh vườn ba sào", "day",
 lambda: bg_lang(None, house_x=1040, house_s=0.7) + vuon(540) + figure(520, 700, 0.95, "lao", "smile", "stand", arms=[(30, 40, 70, 150, "open")])
         + figure(640, 700, 0.95, "cobe", "smile", "stand", flip=True) + label(860, 440, "ba sào vườn", 22) + sepia()),
(29, 30, "Trung", "Lão Hạc thắp hương trước bàn thờ người vợ đã khuất", "dusk",
 lambda: interior("dusk") + ban_tho(760, 560) + glow(760, 380, 260, "#FFC880", 0.3)
         + figure(440, 700, 1.0, "lao", "sad", "stand", arms=[(30, 40, 120, 60, "incense"), (40, 40, 110, 70, "fist")]) + label(760, 120, "mồ hôi của người vợ", 24)),
(31, 31, "Trung", "Nhà ông giáo sát vách: ông giáo ngồi hiên đọc sách, va li sách bên cạnh", "day",
 lambda: bg_lang(None, house_x=760, house_s=0.95) + figure(560, 700, 0.95, "giao", "focus", "sit", arms=[(30, 40, 120, 70, "book")]) + va_li(820, 700, 0.9, True, 5) + label(200, 80, "Ông giáo", 26)),
(32, 33, "Toàn", "Làng đói kém, phó lý thu sưu; lão Hạc vẫn cuốc đất bằng chính đôi tay", "day",
 lambda: sky_v("dusk") + tre(150, 460, 260, tod="dusk") + ground(460, tod="dusk") + vuon(560, "dusk")
         + figure(260, 700, 0.8, "pholy", "stern", "stand", arms=[(30, 40, 90, 70, "paper")]) + figure(450, 700, 0.75, "danong", "tired", "stand", flip=True, arms=[(30, 40, 120, 70, "money")])
         + figure(900, 700, 0.85, "lao", "focus", "stand", arms=[(30, 40, 60, 60, "hoe")]) + label(380, 70, "sưu thuế nặng nề", 24) + label(900, 360, "không nợ ai, không xin ai", 22)),
(34, 35, "Trung", "Lão Hạc sang hiên nhà ông giáo ngồi tâm sự; ông giáo lắng nghe", "day",
 lambda: bg_lang(None, house_x=1040, house_s=0.75) + am_che(640, 560, 0.7) + lib.rect(540, 560, 200, 14, "#B89A5A", 3)
         + figure(440, 690, 0.95, "lao", "talk", "sit") + figure(840, 690, 0.95, "giao", "calm", "sit", flip=True) + label(640, 70, "người kể chuyện: ông giáo", 24)),
# 5 Tóm tắt 2
(36, 36, "Trung", "Con trai lão Hạc và cô gái làng đứng hai bên hàng rào, e thẹn nhìn nhau", "day",
 lambda: bg_lang(None, house_x=None) + rao(560, 720, 680, 140) + figure(450, 700, 0.95, "conlh", "smile", "stand", arms=[(30, 40, 110, 60, "open")])
         + figure(830, 700, 0.95, "cogai", "smile", "stand", flip=True)),
(37, 38, "Trung", "Nhà gái thách cưới: mâm cau, vò rượu, 100 đồng bạc; bố mẹ cô gái nghiêm mặt", "day",
 lambda: interior("day") + mam_cau(660, 560) + figure(200, 700, 0.85, "danong", "stern", "stand") + figure(1100, 700, 0.85, "danba", "stern", "stand", flip=True)
         + label(640, 100, "Thách cưới: 100 đồng + cau + rượu ≈ 200 bạc", 26)),
(39, 40, "Trung", "Nhà tranh: người con chỉ ra mảnh vườn, muốn bán; lão Hạc nghe, lo lắng", "day",
 lambda: bg_lang(None, house_x=980, house_s=0.8) + vuon(560) + figure(430, 700, 0.95, "conlh", "talk", "stand", arms=[(30, 40, 150, 30, "point")])
         + figure(720, 700, 0.95, "lao", "worry", "stand", flip=True) + label(220, 380, "bán vườn?", 24, "#E8DCC0", "#7A1E1E")),
(41, 42, "Trung", "Lão Hạc không cho bán: tay chỉ mảnh vườn, khuyên con chờ tìm đám khác", "day",
 lambda: bg_lang(None, house_x=980, house_s=0.8) + vuon(560) + figure(430, 700, 0.95, "conlh", "angry", "stand")
         + figure(720, 700, 0.95, "lao", "stern", "stand", flip=True, arms=[(30, 40, 130, 70, "open")]) + x_mark(220, 380, 30)),
(43, 44, "Trung", "Lão nhìn con thương xót; người con quay lưng, giận bố", "dusk",
 lambda: bg_lang(None, house_x=980, house_s=0.8) + figure(420, 700, 0.95, "lao", "sad", "stand") + figure(760, 700, 0.95, "conlh", "angry", "stand")),
(45, 46, "Toàn", "Đám rước dâu nhà phó lý: lọng đỏ, chú rể, cô dâu, mâm cau", "day",
 lambda: bg_lang(None, house_x=None) + road() + "".join(figure(x + tt() * 30, 700, 0.6, w, e, "stand") for x, w, e in [(200, "pholy", "smile"), (360, "chure", "smile"), (470, "cogai", "sad"), (600, "danba", "calm"), (720, "danong", "calm")])
         + long_(380 + tt() * 30, 520) + label(640, 70, "Cô gái lấy con trai nhà phó lý", 26)),
(47, 47, "Trung", "Người con đứng ở đầu ngõ nhìn mãi theo đám rước dâu xa dần", "day",
 lambda: bg_lang(None, house_x=None) + road() + "".join(figure(x + tt() * 15, 520, 0.3, w, "calm", "stand") for x, w in [(560, "pholy"), (620, "chure"), (670, "cogai")]) + long_(630 + tt() * 15, 430)
         + figure(260, 700, 1.0, "conlh", "sad", "stand")),
(48, 49, "Trung", "Trong nhà: người con ngồi lặng thinh, bát cơm nguyên; lão Hạc đứng nhìn xót xa", "dusk",
 lambda: interior("dusk") + den_dau(640, 470, 0.7) + lib.rect(420, 480, 300, 24, "#6A4A2E", 3) + bat(560, 480, 0.8, "com")
         + figure(400, 640, 0.95, "conlh", "sad", "sit", nod=14) + figure(900, 700, 1.0, "lao", "worry", "stand", flip=True)),
(50, 50, "Trung", "Cán cân: trái tim nhẹ bẫng trước chồng bạc; người nghèo, thương ai cũng tính bằng tiền", "day",
 lambda: sky_v("dusk") + ground(560, tod="dusk") + can(640, 600, 10, M.shape([(440, 394), (418, 366), (430, 352), (440, 360), (450, 352), (462, 366)], "#C0392B", 3) + text(440, 320, "tình thương", 18, INK, bold=True), coins(840, 392, 9) + text(840, 300, "tiền", 18, INK, bold=True))
         + label(640, 90, "người nghèo, đến quyền thương ai cũng tính bằng tiền", 24)),
# 6 Tóm tắt 3
(51, 52, "Trung", "Người con đi một mình bên bờ ao lúc tối, xấu hổ; dân làng xì xào", "dusk",
 lambda: bg_lang(None, house_x=None) + ao(640, 600, 700) + figure(500 + tt() * 20, 690, 0.9, "conlh", "angry", "stand")
         + figure(1060, 700, 0.7, "danba", "sly", "stand", flip=True) + figure(1170, 700, 0.7, "danong", "suspect", "stand", flip=True)),
(53, 53, "Trung", "Sở mộ phu ở tỉnh: người con điểm chỉ vào giấy giao kèo đi đồn điền cao su", "day",
 lambda: interior("day") + lib.rect(0, 0, 1280, 60, "#4A3A2A") + label(640, 90, "SỞ MỘ PHU · đồn điền cao su miền Nam", 26) + lib.rect(360, 470, 560, 30, "#5A3E26", 4)
         + figure(780, 600, 0.9, "nhavan", "stern", "sit", flip=True, arms=[(30, 40, 130, 70, "pen")]) + lib.rect(560, 446, 110, 30, "#F4F0E4", 2)
         + figure(420, 700, 0.95, "conlh", "stern", "stand", arms=[(30, 40, 170, 110, "point")])),
(54, 56, "Toàn", "Rừng cao su: hàng phu cạo mủ, cai cầm roi; nhãn 'đi thì dễ, về thì khó'", "day",
 lambda: sky_v("dusk") + ground(520, tod="dusk") + "".join(cay_cao_su(120 + i * 190, 560 - (i % 2) * 20, 0.9) for i in range(7))
         + figure(380, 700, 0.7, "xien", "tired", "stand", arms=[(30, 40, 90, 60, "fist")]) + figure(700, 700, 0.7, "muc", "tired", "stand", arms=[(30, 40, 90, 60, "fist")])
         + figure(1000, 700, 0.75, "pholy", "angry", "stand", flip=True, arms=[(30, 40, 90, 40, "rope")]) + label(640, 70, "đi thì dễ, về thì khó", 30)),
(57, 58, "Trung", "Lão Hạc ngồi hiên khóc hối hận; tờ giao kèo đã ký", "dusk",
 lambda: bg_lang(None, house_x=640, house_s=0.95) + figure(560, 700, 1.0, "lao", "cry", "sit", nod=10) + label(980, 380, "giấy đã ký", 22)),
(59, 59, "Trung", "Người con trước khi đi: đưa bố ba đồng bạc; con chó vàng nhỏ quấn chân", "day",
 lambda: bg_lang(None, house_x=980, house_s=0.8) + figure(460, 700, 0.95, "conlh", "sad", "stand", arms=[(30, 40, 150, 70, "money")])
         + figure(760, 700, 0.95, "lao", "worry", "stand", flip=True, arms=[(30, 40, 130, 80, "open")]) + M.cho(620, 700, 0.45, flip=True, mood="happy") + label(460, 120, "ba đồng bạc", 22)),
(60, 61, "Trung", "Lão Hạc đứng một mình ở cổng, lá rụng; nhãn 'năm sáu năm'", "dusk",
 lambda: bg_lang(None, house_x=980, house_s=0.8) + rao(0, 560, 640) + road() + "".join(lib.ell(200 + (i * 131 + tt() * 40) % 900, (i * 71 + tt() * 60) % 600, 8, 4, "#C89A3A", 2) for i in range(10))
         + figure(640, 700, 0.95, "lao", "sad", "stand") + label(640, 70, "năm sáu năm trôi qua", 26)),
(62, 63, "Trung", "Lão Hạc ngồi hiên cầm lá thư cũ, cậu Vàng nằm bên chân, mảnh vườn phía sau", "day",
 lambda: bg_lang(None, house_x=640, house_s=0.95) + vuon(600) + figure(560, 700, 1.0, "lao", "sad", "sit", arms=[(30, 40, 110, 70, "paper")]) + M.cho(820, 700, 0.6, flip=True, pose="lie", mood="calm")),
# 7 Bình phẩm 1
(64, 64, "Trung", "Người dẫn chuyện; cái nút thắt dây thừng", "day",
 lambda: sky_v() + ground(560) + ST([(460, 360), (700, 360)], 14, "#9A7A44") + ST([(860, 360), (1220, 360)], 14, "#9A7A44") + lib.circ(780, 360, 60, "#9A7A44", 4) + label(800, 200, "cái nút đầu tiên", 30)),
(65, 67, "Trung", "Người dẫn chuyện; một đám cưới qua một ngày, mảnh vườn nuôi cả đời", "day",
 lambda: sky_v() + ground(520) + vuon(560) + long_(580, 500) + label(580, 220, "đám cưới: một ngày", 22) + figure(980, 700, 0.9, "lao", "stern", "stand", flip=True) + label(980, 220, "mảnh vườn: cả đời", 22)),
(68, 68, "Trung", "Người dẫn chuyện; người con đi xa dần trên đường làng", "dusk",
 lambda: sky_v() + ground(470) + road() + figure(780, 560 - tt() * 4, 0.4, "conlh", "sad", "stand", flip=True) + figure(1120, 700, 0.85, "lao", "sad", "stand", flip=True)),
(69, 70, "Trung", "Lão Hạc vịn hàng rào vườn nhìn theo con đường: phải giữ mảnh vườn cho con", "dusk",
 lambda: bg_lang(None, house_x=None) + vuon(560) + rao(460, 1280, 680) + road() + figure(880, 700, 1.0, "lao", "worry", "stand", flip=True, arms=[(30, 40, 110, 110, "fist")]) + label(860, 80, "giữ vườn cho con", 26)),
# 8 Cậu Vàng
(71, 73, "Trung", "Lão Hạc gọi, cậu Vàng chạy tới vẫy đuôi mừng; nhãn 'cậu Vàng'", "day",
 lambda: bg_lang(None, house_x=1000, house_s=0.8) + figure(400, 700, 1.0, "lao", "smile", "stand", arms=[(30, 40, 140, 60, "open")]) + M.cho(820 - min(220, tt() * 70), 700, 0.75, flip=True, mood="happy", pose="walk") + label(700, 80, "cậu Vàng", 30)),
(74, 75, "Trung", "Lão Hạc ngồi ăn, gắp cho cậu Vàng một miếng vào bát riêng như nhà giàu", "day",
 lambda: bg_lang(None, house_x=1000, house_s=0.8) + chong(500, 680, 300) + bat(470, 610, 0.8, "rau")
         + figure(380, 690, 0.95, "lao", "smile", "sit", arms=[(30, 40, 160, 90, "chopsticks"), (40, 40, 110, 90, "bowl")]) + bat(720, 700, 1.0, "com") + M.cho(860, 704, 0.8, flip=True, pose="eat", mood="happy")),
(76, 76, "Trung", "Bên ao: lão Hạc ngồi xổm bắt rận, té nước tắm cho cậu Vàng", "day",
 lambda: bg_lang(None, house_x=None) + ao(700, 640, 760) + figure(450, 690, 0.95, "lao", "smile", "squat", arms=[(30, 40, 170, 150, "open")]) + M.cho(720, 690, 0.8, flip=True, mood="happy")
         + "".join(lib.circ(640 + 30 * math.sin(tt() * 3 + i), 560 - (tt() * 80 + i * 40) % 120, 5, "#CDE6F0", 1.5) for i in range(5))),
(77, 77, "Trung", "Chiều dưới gốc cây: lão ngồi xoa đầu cậu Vàng, nói chuyện như với người", "dusk",
 lambda: bg_lang(None, house_x=1040, house_s=0.7) + chuoi(260, 680, 1.4) + figure(470, 690, 1.0, "lao", "talk", "sit", arms=[(30, 40, 160, 80, "open")]) + M.cho(700, 700, 0.8, flip=True, pose="sit", mood="love")),
(78, 79, "Cận", "Lão Hạc cúi nói với cậu Vàng: bố cậu đi lâu lắm rồi; chó nghiêng đầu tò mò", "dusk",
 lambda: bg_lang(None, house_x=None) + figure(430, 900, 1.25, "lao", "talk", "bust") + M.cho(880, 560, 1.4, flip=True, pose="head", mood="curious")),
(80, 81, "Trung", "Cậu Vàng vẫy đuôi nhìn lão chẳng hiểu gì; lão vẫn cứ nói", "dusk",
 lambda: bg_lang(None, house_x=1040, house_s=0.7) + figure(470, 690, 1.0, "lao", "talk", "sit", arms=[(30, 40, 120, 40, "open")]) + M.cho(740, 700, 0.85, flip=True, mood="happy")),
# 9 Bình phẩm 2
(82, 84, "Trung", "Người dẫn chuyện; lão Hạc và cậu Vàng dưới trăng", "night",
 lambda: sky_v("night") + trang(1080, 140) + ground(560, tod="night") + figure(760, 700, 0.95, "lao", "calm", "sit", arms=[(30, 40, 150, 80, "open")]) + M.cho(980, 700, 0.75, flip=True, pose="sit", mood="love")),
(85, 86, "Trung", "Người dẫn chuyện; sợi dây đỏ nối lão Hạc qua cậu Vàng tới bóng người con ở xa", "night",
 lambda: sky_v("night") + ground(560, tod="night") + figure(560, 700, 0.85, "lao", "sad", "stand") + M.cho(780, 700, 0.6, flip=True, pose="sit", mood="calm")
         + g(figure(1160, 640, 0.6, "conlh", "calm", "stand", flip=True), "", 0.4) + ST([(600, 500), (780, 590), (1150, 470)], 4, "#C0392B")),
(87, 87, "Trung", "Người dẫn chuyện; sợi dây đỏ đứt đôi", "night",
 lambda: sky_v("night") + ground(560, tod="night") + figure(560, 700, 0.85, "lao", "worry", "stand") + ST([(600, 500), (760 - tt() * 10, 560)], 4, "#C0392B") + ST([(820 + tt() * 10, 560), (1150, 470)], 4, "#C0392B")
         + label(800, 140, "một nhát cắt", 28)),
# 10 Bão, ốm
(88, 88, "Trung", "Lão Hạc làm thuê cuốc ruộng nhà người, cậu Vàng nằm chờ", "day",
 lambda: sky_v() + tre(140, 460, 260) + ground(460) + vuon(560) + figure(560, 700, 1.0, "lao", "focus", "stand", arms=[(30, 40, 60, 60, "hoe")]) + M.cho(980, 700, 0.6, flip=True, pose="lie", mood="calm")),
(89, 89, "Toàn", "Bão quật: chuối đổ, khoai dập, cây gãy ngang, mưa xối", "night",
 lambda: sky_v("night") + ground(520, tod="night") + "".join(chuoi(180 + i * 260, 640, 1.2, broken=(i % 2 == 0)) for i in range(5)) + vuon(600, "night", ruined=True)
         + "".join(lib.line((i * 97 + tt() * 900) % 1400 - 100, (i * 61 + tt() * 700) % 720, (i * 97 + tt() * 900) % 1400 - 140, (i * 61 + tt() * 700) % 720 + 60, 3, "#A8C0D8", 0.7) for i in range(60))
         + label(640, 70, "một trận bão phá sạch hoa màu", 26)),
(90, 91, "Trung", "Lão Hạc nằm ốm trên chõng; gói tiền vơi dần", "night",
 lambda: nha_trong(True) + chong(560, 700, 520) + ngoi_lay(800, 580, 0.85, "lao", cover="#6A5A4A") + coins(980, 600, max(1, 8 - int(tt())), 1.2) + label(980, 420, "tiền dành dụm vơi dần", 22) + label(640, 100, "ốm gần ba tháng", 26)),
(92, 93, "Trung", "Mất mùa: lão đi xin việc, chủ nhà lắc đầu; đàn bà con gái tranh việc giã gạo", "day",
 lambda: sky_v("dusk") + ground(500, tod="dusk") + figure(300, 700, 0.9, "lao", "worry", "stand", arms=[(30, 40, 120, 60, "open")]) + figure(560, 700, 0.9, "pholy", "stern", "stand", flip=True, arms=[(30, 40, 110, 60, "open")])
         + figure(880, 700, 0.8, "danba", "focus", "stand", arms=[(30, 40, 80, 20, "fist")]) + figure(1060, 700, 0.8, "cogai", "focus", "stand", flip=True, arms=[(30, 40, 80, 20, "fist")])
         + lib.rect(940, 620, 60, 70, "#6A5A4A", 3) + label(640, 70, "mất mùa, không ai thuê", 26)),
(94, 96, "Trung", "Lão Hạc nhìn cậu Vàng ăn ngon lành, tay nắm gói tiền, mặt rầu rĩ", "dusk",
 lambda: bg_lang(None, house_x=980, house_s=0.8) + figure(420, 700, 1.0, "lao", "worry", "stand", arms=[(30, 40, 110, 110, "bundle")]) + bat(700, 702, 1.0, "com") + M.cho(840, 706, 0.8, flip=True, pose="eat", mood="happy")),
(97, 97, "Trung", "Lão Hạc đứng bên rào bàn chuyện bán người bạn nhỏ với ông giáo", "day",
 lambda: bg_lang(None, house_x=None) + rao(560, 720, 690, 120) + figure(440, 700, 1.0, "lao", "worry", "stand", arms=[(30, 40, 120, 60, "open")]) + figure(840, 700, 1.0, "giao", "calm", "stand", flip=True) + label(640, 80, "bán cậu Vàng?", 26)),
(98, 100, "Trung", "Lão ngồi đếm tiền trên chõng, tính toán từng đồng: tiền của con", "night",
 lambda: nha_trong(True) + chong(640, 700, 520) + coins(560, 620, 6) + coins(620, 620, 4) + coins(680, 620, 2)
         + figure(380, 700, 1.0, "lao", "think", "sit", arms=[(30, 40, 160, 90, "money")]) + label(640, 120, "tiền của con", 28) + M.cho(980, 700, 0.6, flip=True, pose="lie", mood="sleep")),
(101, 102, "Trung", "Chồng tiền vơi dần; lão nhìn cậu Vàng, đành quyết định bán", "night",
 lambda: nha_trong(True) + chong(640, 700, 520) + coins(620, 620, max(1, 7 - int(tt() * 1.2))) + figure(380, 700, 1.0, "lao", "sad", "sit", nod=8) + M.cho(900, 700, 0.75, flip=True, pose="sit", mood="calm")),
# 11 Cậu Vàng đi đời rồi
(103, 104, "Trung", "Lão Hạc sang hiên nhà ông giáo: 'Cậu Vàng đi đời rồi, ông giáo ạ!'", "day",
 lambda: bg_lang(None, house_x=1040, house_s=0.75) + figure(400, 700, 1.0, "lao", "smilecry", "stand", arms=[(30, 40, 110, 60, "open")]) + figure(800, 700, 1.0, "giao", "shock", "stand", flip=True)
         + label(560, 90, "Cậu Vàng đi đời rồi, ông giáo ạ!", 28)),
(105, 105, "Cận", "Cận mặt lão Hạc: cố cười mà như mếu, mắt ầng ậng nước", "day",
 lambda: sky_v() + figure(640, 900, 1.35, "lao", "smilecry", "bust")),
(106, 108, "Cận", "Mặt lão co rúm, nếp nhăn xô lại, nước mắt chảy, đầu ngoẹo một bên, miệng mếu", "day",
 lambda: sky_v() + figure(640, 900, 1.35, "lao", "cry", "bust", nod=16)),
(109, 109, "Trung", "Lão Hạc hu hu khóc, ông giáo ngồi bên lặng người", "day",
 lambda: bg_lang(None, house_x=1040, house_s=0.75) + figure(480, 690, 1.0, "lao", "cry", "sit", nod=14) + figure(800, 690, 1.0, "giao", "sad", "sit", flip=True)),
(110, 111, "Trung", "Hồi tưởng: lão đứng trước nhà gọi cậu Vàng về ăn như mọi bữa", "dusk",
 lambda: bg_lang(None, house_x=520, house_s=0.95) + bat(700, 700, 1.0, "com") + figure(460, 700, 1.0, "lao", "talk", "stand", arms=[(30, 40, 120, 40, "open")]) + M.cho(1150, 700, 0.6, flip=True, mood="curious") + sepia()),
(112, 112, "Trung", "Hồi tưởng: cậu Vàng chạy ngay về, vẫy đuôi mừng, cúi đầu vào bát cơm", "dusk",
 lambda: bg_lang(None, house_x=520, house_s=0.95) + bat(640, 704, 1.0, "com") + (M.cho(1000 - tt() * 90, 700, 0.8, flip=True, mood="happy", pose="walk") if tt() < 3.4 else M.cho(780, 706, 0.8, flip=True, pose="eat", mood="happy")) + sepia()),
(113, 113, "Trung", "Hồi tưởng: thằng Mục nấp sau lưng, tóm hai chân sau dốc ngược cậu Vàng lên", "dusk",
 lambda: bg_lang(None, house_x=520, house_s=0.95) + bat(640, 704, 1.0, "com") + figure(820, 700, 1.0, "muc", "sly", "stand", flip=True, arms=[(30, 40, 120, -10, "fist"), (40, 40, 110, -20, "fist")])
         + held_dog_upside(*hand_of(820, 700, 1.0, "muc", True, 120, -10), 0.7) + sepia()),
(114, 114, "Trung", "Hồi tưởng: thằng Xiên xông vào, hai đứa trói chặt bốn chân cậu Vàng", "dusk",
 lambda: bg_lang(None, house_x=520, house_s=0.95) + figure(560, 700, 0.95, "muc", "focus", "kneel", flip=True, arms=[(30, 40, 160, 160, "fist")])
         + M.cho(700, 700, 0.85, pose="bound", mood="fear") + figure(960, 700, 0.95, "xien", "sly", "stand", flip=True, arms=[(30, 40, 130, 110, "rope")]) + sepia()),
(115, 115, "Cận", "Hồi tưởng: cậu Vàng bị trói nằm ngửa, kêu ư ử, ngoẹo đầu nhìn lão như trách", "dusk",
 lambda: bg_lang(None, house_x=None) + M.cho(620, 650, 1.15, pose="bound", mood="whimper", look=-0.5) + figure(1080, 700, 0.95, "lao", "sad", "stand", flip=True)
         + label(560, 90, "lão già tệ lắm…", 26) + sepia()),
(116, 116, "Cận", "Lão Hạc khóc: già bằng này tuổi đầu còn đánh lừa một con chó", "day",
 lambda: sky_v() + figure(640, 900, 1.35, "lao", "cry", "bust", nod=10) + label(640, 80, "đánh lừa một con chó", 28)),
# 12 Kiếp chó, kiếp người
(117, 118, "Trung", "Ông giáo đặt tay lên vai lão Hạc an ủi", "day",
 lambda: bg_lang(None, house_x=1040, house_s=0.75) + figure(480, 690, 1.0, "lao", "sad", "sit") + figure(760, 690, 1.0, "giao", "talk", "sit", flip=True, arms=[(30, 40, 170, 20, "open")])),
(119, 121, "Trung", "Lão Hạc cười chua chát: kiếp người như kiếp lão thì hơn gì kiếp chó", "day",
 lambda: bg_lang(None, house_x=1040, house_s=0.75) + figure(480, 690, 1.0, "lao", "tired", "sit", arms=[(30, 40, 110, 40, "open")]) + figure(800, 690, 1.0, "giao", "worry", "sit", flip=True)
         + label(480, 90, "kiếp người như kiếp tôi…", 26)),
(122, 124, "Trung", "Ông giáo nhìn lão, lòng nặng trĩu, không biết nói gì; lão cúi đầu", "day",
 lambda: bg_lang(None, house_x=1040, house_s=0.75) + figure(480, 690, 1.0, "lao", "sad", "sit", nod=16) + figure(800, 690, 1.0, "giao", "sad", "sit", flip=True, nod=6)),
(125, 126, "Trung", "Ấm chè tươi, đĩa khoai; lão ngồi một lúc rồi đứng dậy xin về", "day",
 lambda: bg_lang(None, house_x=1040, house_s=0.75) + lib.rect(560, 590, 200, 14, "#B89A5A", 3) + am_che(620, 590, 0.6) + bat(700, 590, 0.6, "chuoi")
         + (figure(440, 690, 1.0, "lao", "calm", "sit") if tt() < 3 else figure(440, 700, 1.0, "lao", "calm", "stand", flip=True)) + figure(860, 690, 1.0, "giao", "calm", "sit", flip=True, arms=[(30, 40, 120, 60, "cup")])),
# 13 Bình phẩm 3
(127, 128, "Trung", "Người dẫn chuyện; chiếc bát trống của cậu Vàng trước hiên", "dusk",
 lambda: bg_lang(None, house_x=1000, house_s=0.85) + bat(760, 680, 1.6) + glow(760, 640, 120, "#FFD9A0", 0.2)),
(129, 131, "Trung", "Người dẫn chuyện; lão Hạc ngồi một mình bên bát trống, khóc", "dusk",
 lambda: bg_lang(None, house_x=1040, house_s=0.75) + figure(780, 690, 1.0, "lao", "cry", "sit", nod=10) + bat(980, 700, 1.0)),
(132, 133, "Trung", "Người dẫn chuyện; gói tiền của con còn nguyên, nhãn: không tiêu vào tiền của con", "dusk",
 lambda: interior("dusk") + goi_vai(780, 540, 1.8) + label(800, 220, "tiền của con: không động đến", 26)),
# 14 Hai lời gửi gắm
(134, 135, "Trung", "Trong nhà ông giáo: lão Hạc ngồi nói 'hai điều', điều thứ nhất là mảnh vườn", "dusk",
 lambda: interior("dusk") + lib.rect(900, 140, 260, 300, "#E8B47A", 4) + glow(1030, 290, 260, "#FFC880", 0.35) + lib.rect(360, 480, 520, 24, "#6A4A2E", 4)
         + figure(420, 640, 0.95, "lao", "talk", "sit", arms=[(30, 40, 120, 20, "point")]) + figure(860, 640, 0.95, "giao", "focus", "sit", flip=True) + label(640, 80, "Điều thứ nhất: mảnh vườn", 26)),
(136, 137, "Trung", "Ông giáo viết văn tự nhượng vườn (tay phải bút, tay trái giữ giấy); lão chỉ ra vườn ngoài cửa sổ", "dusk",
 lambda: interior("dusk") + lib.rect(900, 140, 260, 300, "#C8C49A", 4) + lib.rect(360, 480, 520, 24, "#6A4A2E", 4)
         + "".join(SH([(920 + (i % 5) * 50, 400 - (i // 5) * 40), (945 + (i % 5) * 50, 380 - (i // 5) * 40), (970 + (i % 5) * 50, 400 - (i // 5) * 40)], "#6A8A3A", 2) for i in range(15))
         + figure(480, 640, 0.95, "giao", "focus", "sit", arms=[(30, 40, 150, 90, "pen"), (40, 40, 180, 110, "paper")]) + figure(760, 700, 0.95, "lao", "talk", "stand", arms=[(30, 40, 150, 10, "point")])
         + label(640, 80, "văn tự nhượng vườn · giữ hộ con lão", 24)),
(138, 138, "Trung", "Lão Hạc nói rõ: đất của mẹ nó tậu, không bớt một sào", "dusk",
 lambda: interior("dusk") + lib.rect(900, 140, 260, 300, "#E8B47A", 4) + figure(560, 700, 1.05, "lao", "stern", "stand", arms=[(30, 40, 130, 70, "open")]) + label(640, 80, "đất của mẹ nó tậu", 28)),
(139, 140, "Trung", "Lão trao gói vải ba mươi đồng cho ông giáo: tiền làm ma, khỏi phiền hàng xóm", "dusk",
 lambda: interior("dusk") + lib.rect(900, 140, 260, 300, "#E8B47A", 4) + glow(1030, 290, 260, "#FFC880", 0.35)
         + figure(470, 700, 1.0, "lao", "calm", "stand", arms=[(30, 40, 160, 70, "bundle")]) + figure(800, 700, 1.0, "giao", "worry", "stand", flip=True, arms=[(30, 40, 110, 80, "open")])
         + label(640, 80, "30 đồng · tiền làm ma", 28)),
(141, 143, "Trung", "Ông giáo cười, xua tay bảo lão cứ giữ mà tiêu", "dusk",
 lambda: interior("dusk") + lib.rect(900, 140, 260, 300, "#E8B47A", 4) + figure(470, 700, 1.0, "lao", "stern", "stand", arms=[(30, 40, 150, 70, "bundle")])
         + figure(800, 700, 1.0, "giao", "smile", "stand", flip=True, arms=[(30, 40, 110, 30, "open")])),
(144, 145, "Trung", "Lão khăng khăng ấn gói tiền; ông giáo đành nhận", "dusk",
 lambda: interior("dusk") + lib.rect(900, 140, 260, 300, "#E8B47A", 4) + figure(500, 700, 1.0, "lao", "stern", "stand", nod=-4)
         + figure(780, 700, 1.0, "giao", "calm", "stand", flip=True, arms=[(30, 40, 120, 90, "bundle")])),
# 15 Bình phẩm 4
(146, 146, "Trung", "Người dẫn chuyện; tờ văn tự và gói tiền đặt cạnh nhau trên bàn", "dusk",
 lambda: interior("dusk") + lib.rect(460, 500, 760, 26, "#6A4A2E", 4) + lib.rect(600, 400, 140, 100, "#F4F0E4", 3) + text(670, 440, "văn tự", 18, INK, bold=True) + goi_vai(920, 500, 1.3)),
(147, 150, "Trung", "Người dẫn chuyện; bàn cờ đã xếp xong: vườn cho con, tiền ma chay, không nợ ai", "dusk",
 lambda: interior("dusk") + "".join(lib.rect(520 + (i % 6) * 100, 200 + (i // 6) * 100, 100, 100, "#C8A868" if (i + i // 6) % 2 else "#6A4A2E", 0) for i in range(18))
         + label(670, 250, "vườn cho con", 18) + label(870, 350, "tiền ma chay", 18) + label(970, 450, "không phiền ai", 18) + label(840, 540, "thu dọn cuộc đời cho gọn gàng", 22)),
(151, 152, "Trung", "Người dẫn chuyện; ông giáo cầm gói tiền không nhận ra; sự thật giấu ngay trước mắt", "dusk",
 lambda: interior("dusk") + figure(840, 700, 1.0, "giao", "calm", "stand", flip=True, arms=[(30, 40, 120, 90, "bundle")]) + fog(500, 200, 700, 300, 0.6, tt() * 6) + label(800, 80, "giấu ngay trước mắt", 26)),
# 16 Va li sách
(153, 155, "Trung", "Ông giáo mở va li sách gần trống, tay ôm cuốn sách cuối, đau như cắt", "night",
 lambda: nha_trong(True) + va_li(760, 680, 1.4, True, 1) + figure(460, 690, 1.0, "giao", "sad", "sit", arms=[(30, 40, 120, 70, "book")])),
(156, 157, "Trung", "Hai người đàn ông nghèo ngồi hai đầu chõng, im lặng, không ai giúp được ai", "dusk",
 lambda: bg_lang(None, house_x=640, house_s=0.95) + chong(640, 700, 560) + figure(400, 690, 1.0, "lao", "sad", "sit") + figure(880, 690, 1.0, "giao", "sad", "sit", flip=True)),
# 17 Củ chuối, sung luộc, rau má
(158, 159, "Toàn", "Ông giáo nhìn qua rào sang hiên nhà lão Hạc, lão đang nấu nồi gì ăn nấy", "day",
 lambda: bg_lang(None, house_x=860, house_s=0.85) + bep(820, 700, 0.6) + figure(680, 690, 0.8, "lao", "focus", "squat", flip=True) + rao(0, 420, 680) + figure(230, 700, 0.95, "giao", "worry", "stand")),
(160, 160, "Cận", "Trên chõng: củ chuối luộc, sung luộc, rau má, mấy con ốc; nhãn từng món", "day",
 lambda: sky_v() + chong(640, 720, 900, 1.4) + bat(380, 600, 1.4, "chuoi") + bat(560, 600, 1.4, "rau") + "".join(lib.circ(720 + i * 34, 590, 14, "#6A8A3A", 3) for i in range(3)) + "".join(lib.ell(900 + i * 30, 594, 12, 9, "#8A7A5A", 3) for i in range(3))
         + label(380, 450, "củ chuối", 22) + label(560, 450, "rau má", 22) + label(760, 450, "sung", 22) + label(930, 450, "ốc", 22)),
(161, 162, "Trung", "Nhà ông giáo: gói ba mươi đồng nằm yên trên giá, không động một xu", "night",
 lambda: nha_trong(True) + lib.rect(760, 300, 300, 16, "#6A4A2E", 3) + goi_vai(910, 300, 1.2) + glow(910, 270, 140, "#FFE0A0", 0.3) + label(910, 160, "30 đồng · không động một xu", 24)),
(163, 163, "Trung", "Lão Hạc gầy rộc, ngồi xổm mò ốc bên ao", "day",
 lambda: bg_lang(None, house_x=None) + ao(700, 640, 760) + figure(620, 690, 0.95, "lao", "tired", "squat", arms=[(30, 40, 170, 170, "open")]) + label(640, 80, "gầy rộc, da bọc xương", 26)),
(164, 165, "Trung", "Ông giáo hỏi lão ăn thế sức đâu chịu; lão chỉ cười", "day",
 lambda: bg_lang(None, house_x=None) + rao(560, 720, 690, 120) + figure(440, 700, 1.0, "giao", "worry", "stand", arms=[(30, 40, 120, 60, "open")]) + figure(840, 700, 1.0, "lao", "smile", "stand", flip=True)
         + label(840, 90, "miễn là không phải vay ai", 24)),
(166, 166, "Trung", "Ông giáo bưng bát gạo sang nhà lão Hạc", "day",
 lambda: bg_lang(None, house_x=980, house_s=0.8) + figure(500 + tt() * 15, 700, 1.0, "giao", "smile", "stand", arms=[(30, 40, 130, 80, "bowl")])),
(167, 168, "Trung", "Lão Hạc xua tay từ chối gần như hách dịch, quay đi", "day",
 lambda: bg_lang(None, house_x=980, house_s=0.8) + figure(420, 700, 1.0, "giao", "sad", "stand", arms=[(30, 40, 130, 80, "bowl")]) + figure(740, 700, 1.0, "lao", "stern", "stand", flip=True, arms=[(30, 40, 120, 10, "open")])),
# 18 Bà giáo
(169, 170, "Trung", "Gian bếp: ông giáo kể, bà giáo bên bếp lửa gạt đi, nói gắt", "night",
 lambda: interior("night") + bep(460, 640, 1.0) + glow(460, 560, 420, "#FFA040", 0.25) + figure(640, 660, 0.9, "bagiao", "angry", "squat", flip=True, arms=[(30, 40, 120, 60, "open")])
         + figure(1000, 700, 0.95, "giao", "talk", "stand", flip=True) + label(640, 80, "cho lão chết!", 28)),
(171, 173, "Trung", "Ông giáo đứng lặng buồn, không trách vợ; đàn con nhỏ ngủ trên phản", "night",
 lambda: interior("night") + bep(260, 640, 0.8) + lib.rect(700, 560, 460, 30, "#6A4A2E", 3) + "".join(lib.g(lib.face(0, 0, 0.32, "cobe", "closed"), f"translate({790 + i * 120},536) rotate(-80)") for i in range(3)) + lib.poly([(840, 520), (1160, 520), (1160, 566), (840, 566)], "#7A6A8A")
         + figure(520, 700, 1.0, "giao", "sad", "stand", nod=10)),
(174, 175, "Trung", "Bà giáo cúi thổi lửa, mệt mỏi, chỉ nghĩ đến nỗi khổ của mình", "night",
 lambda: interior("night") + bep(560, 660, 1.2) + glow(560, 560, 420, "#FFA040", 0.25) + figure(780, 680, 1.0, "bagiao", "tired", "squat", flip=True, nod=12)),
# 19 Bình phẩm 5
(176, 176, "Trung", "Người dẫn chuyện; trái tim của truyện: cuốn sách mở toả sáng", "day",
 lambda: sky_v() + ground(560) + book(820, 450, 1.8, True) + glow(820, 400, 260, "#FFE0A0", 0.35)),
(177, 178, "Trung", "Người dẫn chuyện; khuôn mặt lão Hạc bị sương che, những chữ 'gàn dở, bần tiện…' lơ lửng", "day",
 lambda: sky_v() + figure(820, 900, 1.2, "lao", "calm", "bust", flip=True) + fog(540, 180, 620, 420, 0.9 - min(0.6, tt() * 0.08))
         + "".join(label(560 + (i % 3) * 200, 170 + (i // 3) * 360, w, 20) for i, w in enumerate(["gàn dở", "ngu ngốc", "bần tiện", "xấu xa", "bỉ ổi", "ích kỷ"]))),
(179, 181, "Trung", "Người dẫn chuyện; bà giáo thấy 'ông già gàn', ông giáo thấy 'người cha'", "day",
 lambda: bg_lang(None, house_x=None) + figure(560, 700, 0.85, "bagiao", "suspect", "stand") + figure(720, 700, 0.85, "giao", "worry", "stand")
         + figure(1060, 700, 0.85, "lao", "tired", "stand", flip=True) + label(560, 300, "ông già gàn", 20) + label(720, 230, "một người cha", 20)),
# 20 Gói bả chó
(182, 183, "Trung", "Đường làng chiều tối: Binh Tư tựa cổng tre bĩu môi kể; ông giáo nghe", "dusk",
 lambda: bg_lang(None, house_x=1040, house_s=0.7) + rao(0, 520, 650) + lib.rect(520, 520, 14, 150, "#6A5A3A") + lib.rect(660, 520, 14, 150, "#6A5A3A")
         + figure(600, 690, 0.95, "binhtu", "sly", "stand", arms=[(30, 40, 110, 40, "open")]) + figure(900, 690, 0.95, "giao", "focus", "stand", flip=True)),
(184, 186, "Trung", "Hồi tưởng: lão Hạc nhận gói bả, nói chuyện 'có thịt uống rượu'; Binh Tư cười", "dusk",
 lambda: bg_lang(None, house_x=None) + rao(0, 400, 650) + figure(480, 700, 0.95, "lao", "smile", "stand", arms=[(30, 40, 120, 70, "packet")])
         + figure(780, 700, 0.95, "binhtu", "smile", "stand", flip=True) + label(640, 80, "có thịt uống rượu", 26) + sepia()),
(187, 188, "Cận", "Ông giáo nghe mà chết lặng", "dusk",
 lambda: sky_v("dusk") + tre(200, 640, 400, tod="dusk") + figure(640, 900, 1.3, "giao", "shock", "bust")),
(189, 190, "Trung", "Ông giáo lặng lẽ đi về trong chiều tối, buồn bã: cuộc đời mỗi ngày một thêm đáng buồn", "dusk",
 lambda: bg_lang(None, house_x=None) + road() + figure(600 - tt() * 15, 700, 0.95, "giao", "sad", "stand", flip=True, nod=10) + label(640, 80, "cuộc đời mỗi ngày một thêm đáng buồn", 24)),
# 21 Bình phẩm 6
(191, 192, "Trung", "Người dẫn chuyện; ông giáo đứng trước ngã rẽ, một nhánh mờ sương", "dusk",
 lambda: sky_v() + ground(470) + lib.poly([(700, 470), (760, 470), (640, 720), (460, 720)], "#9A7A58") + lib.poly([(800, 470), (860, 470), (1180, 720), (960, 720)], "#9A7A58")
         + fog(820, 380, 400, 200, 0.8) + figure(800, 700, 0.85, "giao", "think", "stand")),
(193, 195, "Trung", "Người dẫn chuyện; ông giáo quay lưng bước đi, thất vọng", "dusk",
 lambda: bg_lang(None, house_x=1060, house_s=0.65) + figure(760 - tt() * 10, 700, 0.95, "giao", "sad", "stand", flip=True)),
(196, 197, "Trung", "Người dẫn chuyện; Binh Tư đêm khuya rình rập bên rào với tay nải", "night",
 lambda: bg_lang(None, house_x=1060, house_s=0.65) + rao(460, 1280, 660) + figure(780, 700, 0.95, "binhtu", "sly", "stand", arms=[(30, 40, 40, 150, "bindle")])),
(198, 199, "Trung", "Người dẫn chuyện; Binh Tư trước tấm gương thấy chính mình", "night",
 lambda: nha_trong(True) + lib.rect(840, 160, 240, 440, "#B8C8D4", 6) + g(figure(960, 600, 0.75, "binhtu", "sly", "stand", flip=True), "", 0.65) + figure(640, 700, 0.95, "binhtu", "suspect", "stand")
         + label(800, 80, "nhìn người qua tấm gương của chính mình", 22)),
# 22 Cái chết
(200, 200, "Trung", "Đêm: tiếng ồn bên nhà lão Hạc, ông giáo vội chạy qua rào", "night",
 lambda: bg_lang(None, house_x=980, house_s=0.85, lit=True) + rao(0, 600, 660) + figure(320 + tt() * 70, 700, 0.95, "giao", "fear", "stand", arms=[(30, 40, 110, 40, "open")])),
(201, 202, "Trung", "Ông giáo đứng sững ở cửa; trong nhà đèn dầu chao, bóng người vật vã in trên vách (không tả thân thể)", "night",
 lambda: nha_trong(True) + lib.rect(0, 0, 1280, 720, "#000000", 0, 0.25) + lib.ell(640 + 30 * math.sin(tt() * 9), 300, 160, 90, "#000000", 0, 0.35)
         + glow(640, 420, 300, "#FFC870", 0.3 + 0.1 * math.sin(tt() * 13)) + figure(1060, 700, 1.0, "giao", "shock", "stand", flip=True)),
(203, 204, "Trung", "Hai người đàn ông lực lưỡng chạy vào giữ; bóng đèn chao; nhãn 'hai giờ đồng hồ'", "night",
 lambda: bg_lang(None, house_x=640, house_s=0.95, lit=True) + figure(400 + tt() * 20, 700, 0.85, "muc", "fear", "stand") + figure(880 - tt() * 20, 700, 0.85, "danong", "fear", "stand", flip=True)
         + label(640, 80, "hai giờ đồng hồ", 26)),
(205, 206, "Trung", "Ngọn đèn dầu tắt; dân làng đứng ngoài, không hiểu lão chết vì bệnh gì", "night",
 lambda: bg_lang(None, house_x=640, house_s=0.95, lit=tt() < 2) + figure(300, 700, 0.8, "danong", "worry", "stand") + figure(420, 700, 0.75, "danba", "think", "stand")
         + figure(900, 700, 0.8, "xien", "suspect", "stand", flip=True) + figure(1020, 700, 0.75, "danba", "worry", "stand", flip=True) + text(640, 140, "?", 90, "#F2E4B0", bold=True)),
(207, 208, "Trung", "Ông giáo và Binh Tư nhìn nhau; gói bả trên đất", "night",
 lambda: bg_lang(None, house_x=640, house_s=0.8) + figure(360, 700, 0.95, "giao", "sad", "stand") + figure(920, 700, 0.95, "binhtu", "shock", "stand", flip=True)
         + SH([(620, 560), (660, 556), (662, 588), (622, 592)], "#E2D6B4", 3) + label(640, 520, "gói bả", 18)),
# 23 Đáng buồn theo một nghĩa khác
(209, 211, "Trung", "Sáng sớm, ông giáo đứng trước nhà lão, nhớ lại: văn tự, gói tiền, bát rau má, những lần lão từ chối", "dawn",
 lambda: bg_lang(None, house_x=980, house_s=0.8) + fog(0, 420, 1280, 200, 0.6, tt() * 4) + figure(380, 700, 1.0, "giao", "sad", "stand", flip=False)
         + bubble(760, 220, 560, 200, goi_vai(560, 260, 0.9) + lib.rect(660, 190, 90, 70, "#F4F0E4", 3) + bat(850, 270, 0.9, "rau") + x_mark(960, 220, 26))),
(212, 213, "Trung", "Binh Tư cúi đầu ở cổng; ông giáo đứng lặng", "dawn",
 lambda: bg_lang(None, house_x=980, house_s=0.8) + fog(0, 440, 1280, 200, 0.5) + figure(380, 700, 1.0, "giao", "sad", "stand") + figure(700, 700, 0.95, "binhtu", "sad", "stand", flip=True, nod=16)),
(214, 215, "Trung", "Ông giáo ngẩng nhìn trời sáng: đáng buồn theo một nghĩa khác", "dawn",
 lambda: sky_v("dawn") + ground(560, tod="dawn") + figure(640, 900, 1.25, "giao", "think", "bust") + label(640, 80, "đáng buồn theo một nghĩa khác", 28)),
(216, 218, "Toàn", "Mảnh vườn còn nguyên, sân quét sạch; ông giáo cầm văn tự đứng giữ vườn cho con lão", "dawn",
 lambda: bg_lang(None, house_x=980, house_s=0.8) + vuon(560, "dawn") + figure(420, 700, 1.0, "giao", "stern", "stand", arms=[(30, 40, 110, 80, "paper")]) + label(640, 80, "giữ mảnh vườn cho đến ngày con lão về", 24)),
# 24 Bình phẩm 7
(219, 222, "Trung", "Người dẫn chuyện; vườn: thêm vài năm, ba mươi đồng: thêm vài tháng", "day",
 lambda: sky_v() + ground(540) + vuon(580) + label(640, 300, "bán vườn → sống thêm vài năm", 22) + goi_vai(1000, 480, 1.3) + label(1000, 360, "tiêu 30 đồng → vài tháng", 22)),
(223, 226, "Trung", "Người dẫn chuyện; mảnh vườn gắn nhãn 'của con', gói tiền gắn nhãn 'khỏi phiền hàng xóm'", "day",
 lambda: sky_v() + ground(540) + vuon(580) + label(640, 300, "của con", 26, "#E8DCC0", "#2E5A3A") + goi_vai(1000, 480, 1.3) + label(1000, 360, "khỏi phiền hàng xóm", 22, "#E8DCC0", "#7A1E1E")),
(227, 228, "Trung", "Người dẫn chuyện; câu hỏi: chết vì nghèo hay vì không muốn phiền ai — cả hai đan vào nhau", "day",
 lambda: sky_v("dusk") + ground(560, tod="dusk") + label(820, 260, "vì nghèo", 30) + label(820, 340, "vì không muốn phiền ai", 30, "#F2D060") + ST([(640, 420), (1000, 420)], 6, "#C0392B") + label(820, 470, "đan vào nhau", 22)),
(229, 231, "Trung", "Người dẫn chuyện; lão Hạc bị cái nghèo dồn vào góc tối, đứng thẳng lưng trước lối ra", "night",
 lambda: lib.rect(0, 0, 1280, 720, "#1A1A1E") + lib.poly([(500, 0), (1280, 0), (1280, 720), (500, 720)], "#24242A") + lib.rect(1040, 200, 120, 400, "#F2E4B0", 4) + glow(1100, 400, 260, "#FFE0A0", 0.4)
         + figure(760, 700, 1.0, "lao", "stern", "stand", nod=-4) + label(760, 80, "lòng tự trọng chọn lối ra", 24)),
# 25 Bình phẩm 8
(232, 232, "Trung", "Người dẫn chuyện; gói bả cạnh chiếc bát của cậu Vàng", "dusk",
 lambda: sky_v("dusk") + ground(560, tod="dusk") + bat(760, 640, 1.5) + SH([(920, 640), (980, 634), (984, 672), (924, 676)], "#E2D6B4", 3) + label(840, 200, "bả chó", 28)),
(233, 235, "Trung", "Người dẫn chuyện; bóng cậu Vàng buồn mờ ảo bên lão Hạc", "dusk",
 lambda: bg_lang(None, house_x=1060, house_s=0.65) + figure(760, 700, 1.0, "lao", "sad", "stand") + g(M.cho(980, 700, 0.8, flip=True, pose="sit", mood="love"), "", 0.45)),
(236, 237, "Trung", "Người dẫn chuyện; lão Hạc và cậu Vàng mờ dần về phía con đường người con đã đi", "dusk",
 lambda: sky_v("dusk") + ground(470, tod="dusk") + road("dusk") + g(figure(760, 640, 0.6, "lao", "calm", "stand", flip=True) + M.cho(860, 640, 0.4, flip=True, mood="calm"), "", max(0.15, 1 - tt() * 0.1))
         + label(820, 80, "lời xin lỗi cuối cùng", 26)),
# 26 Bình phẩm 9
(238, 240, "Trung", "Người dẫn chuyện; người con: nạn nhân của một đám cưới thách quá sức", "day",
 lambda: sky_v() + ground(560) + figure(820, 700, 1.0, "conlh", "sad", "stand") + mam_cau(1050, 560) + label(820, 90, "Thằng con?", 28)),
(241, 244, "Trung", "Người dẫn chuyện; bà giáo khổ quá; Binh Tư chỉ đưa gói bả", "night",
 lambda: interior("night") + figure(640, 700, 0.95, "bagiao", "tired", "stand") + label(640, 250, "Bà giáo?", 22) + figure(980, 700, 0.95, "binhtu", "calm", "stand", flip=True, arms=[(30, 40, 110, 80, "packet")]) + label(980, 250, "Binh Tư?", 22)),
(245, 247, "Trung", "Người dẫn chuyện; cán cân xã hội lệch: người tử tế phải trả giá đắt nhất", "day",
 lambda: sky_v("dusk") + ground(600, tod="dusk") + can(820, 640, 12, figure(620, 440, 0.3, "lao", "sad", "stand") + text(620, 300, "người tử tế", 18, INK, bold=True), coins(1020, 432, 3) + text(1020, 340, "sống còn", 18, INK, bold=True)) + label(820, 80, "sống mà bán nhân cách, hay chết để giữ lấy nó", 22)),
(248, 250, "Toàn", "Người dẫn chuyện; làng quê đói kém, nồi niêu trống; nhãn 1943 → nạn đói Ất Dậu", "dusk",
 lambda: bg_lang(None, house_x=840, house_s=0.75) + "".join(SH([(x - 30, 690), (x + 30, 690), (x + 24, 650), (x - 24, 650)], "#3A3A34", 3) for x in (520, 620)) + figure(1060, 700, 0.8, "danba", "tired", "stand", flip=True) + figure(1170, 700, 0.55, "cobe", "sad", "stand", flip=True)
         + label(840, 80, "1943 · ngay trước nạn đói Ất Dậu", 26)),
# 27 Bình phẩm 10
(251, 253, "Trung", "Người dẫn chuyện; ông giáo ngồi viết bên đèn dầu, trang giấy chép chuyện", "night",
 lambda: nha_trong(False) + lib.rect(500, 480, 600, 26, "#6A4A2E", 4) + den_dau(1000, 480, 0.9) + figure(700, 640, 0.95, "giao", "focus", "sit", arms=[(30, 40, 150, 90, "pen"), (40, 40, 180, 110, "paper")])),
(254, 256, "Trung", "Người dẫn chuyện; ông giáo và người thanh niên trí thức (hình bóng nhà văn) đứng cạnh nhau", "night",
 lambda: nha_trong(True) + figure(700, 700, 0.95, "giao", "sad", "stand") + g(figure(940, 700, 0.95, "namcao", "think", "stand", flip=True), "", 0.6) + label(820, 80, "trí thức nghèo: có lòng, nhưng bất lực", 22)),
# 28 Kết
(257, 258, "Trung", "Người dẫn chuyện; lão Hạc đứng thẳng lưng giữa vườn lúc bình minh", "dawn",
 lambda: bg_lang(None, house_x=1060, house_s=0.65) + vuon(580, "dawn") + figure(760, 700, 1.0, "lao", "calm", "stand", nod=-4) + label(800, 80, "giữ phẩm giá bằng mọi giá", 26)),
(259, 260, "Trung", "Người dẫn chuyện; sương tan dần để lộ lão Hạc — một người cha", "dawn",
 lambda: bg_lang(None, house_x=1060, house_s=0.65) + figure(760, 700, 1.0, "lao", "smile", "stand") + M.cho(940, 700, 0.6, flip=True, pose="sit", mood="love") + fog(450, 300, 800, 380, max(0, 0.9 - tt() * 0.12))),
(261, 263, "Trung", "Người dẫn chuyện chào; mảnh vườn bình minh, nhà tranh; chữ Hẹn gặp lại", "dawn",
 lambda: bg_lang(None, house_x=900, house_s=0.8) + vuon(600, "dawn") + (label(820, 120, "Hẹn gặp lại!", 44) if tt() > 4 else label(820, 120, "Bình phẩm văn học", 32))),
]

SFX = {}
for a, b, sz, desc, tod, f in PLAN:
    TOD_MAP[a] = tod
    S[a] = f

if __name__ == "__main__":
    # kiểm tra liền mạch câu và sinh shots.py
    cur = 1
    for a, b, *_ in PLAN:
        assert a == cur, (a, cur); cur = b + 1
    assert cur == 264, cur
    out = ["# (câu_đầu, câu_cuối, cỡ, hình ảnh, chuyển động, máy quay, âm thanh) — sinh từ scenes_a.PLAN, khớp từng câu lời dẫn",
           "# Không tả trực diện cái chết; chỉ gợi bằng bóng, đèn dầu, hàng xóm.", "SHOTS = ["]
    for a, b, sz, desc, tod, f in PLAN:
        out.append(f"({a},{b},{sz!r},{desc!r},'',{'Cố định'!r},''),")
    out.append("]"); open("shots.py", "w").write("\n".join(out) + "\n"); print(len(PLAN), "cảnh")
