# Tắt đèn — phân cảnh khớp TỪNG CÂU lời dẫn. Mỗi mục: (câu đầu, câu cuối, cỡ, mô tả, thời điểm, hàm vẽ).
# Quy tắc: quỳ = kneel2 (hai gối); nằm = lie; ngồi chõng/sập = sit_bench / sit_cross; ngồi xổm = squat; cảnh trong nhà = nội thất đúng loại nhà.
# Đoạn bình phẩm/lời chào: người dẫn chuyện chiếm bên trái → nội dung đặt x > 450. Không đặt chữ ở y > 560 (vùng phụ đề).
# Chạy `python3 scenes_a.py` để sinh shots.py.
from helpers import *
import lib, math, minhhoa as M
S = {}

# ---------------- đạo cụ riêng ----------------
def road(tod=None):
    tod = tod or TOD(); c = {"night": "#3A3A3E", "dusk": "#9A7A58"}.get(tod, "#C2A87E")
    return lib.poly([(560, 470), (720, 470), (1100, 720), (180, 720)], c)
def bubble(x, y, w, h, body=""):
    return SH([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], "#F4EEDE", 3) + "".join(lib.circ(x - w / 2 + 20 - i * 18, y + h / 2 + 16 + i * 14, 8 - i * 2, "#F4EEDE", 2.5) for i in range(3)) + body
def coins(x, y, n=5, s=1.0):
    return "".join(lib.ell(x, y - i * 9 * s, 24 * s, 8 * s, "#D8C27A", 2.5) for i in range(n))
def noi(x, y, s=1.0, cry=False):
    """Cái nôi tre treo dây, cái Tỉu quấn tã nằm trong; cry=True: miệng mếu, nôi đung đưa."""
    sw = 6 * math.sin(tt() * (5 if cry else 1.5))
    o = ST([(-60, -200), (-40 + sw, -60)], 2.5) + ST([(60, -200), (40 + sw, -60)], 2.5)
    o += SH([(-80 + sw, -60), (80 + sw, -60), (64 + sw, 0), (-64 + sw, 0)], "#B89A5A", 3) + "".join(ST([(-70 + sw + i * 20, -58), (-56 + sw + i * 16, -2)], 1.5, "#8A6A3A", 0.6) for i in range(8))
    o += SH([(-50 + sw, -62), (30 + sw, -70), (40 + sw, -54), (-40 + sw, -50)], "#C8B48A", 2.5) + lib.circ(40 + sw, -70, 16, "#DCB088", 2.5)
    o += (f'<path d="M{32+sw} -62 q8 6 16 0" fill="none" stroke="{INK}" stroke-width="2.5"/>' if cry else ST([(34 + sw, -66), (46 + sw, -66)], 2))
    if cry: o += "".join(ST([(70 + sw + i * 12, -90 - i * 10), (82 + sw + i * 12, -96 - i * 10)], 2.5, None, 0.5 + 0.4 * abs(math.sin(tt() * 6 + i))) for i in range(3))
    return lib.g(o, f"translate({x},{y}) scale({s})")
def ganh_khoai(xf, yf, s, h=0.97, flip=False):
    """Đòn gánh trên vai người đứng (xf,yf,s) với hai thúng khoai lang."""
    sy = yf - s * 340 * h * 0.86; f = -1 if flip else 1; b = 5 * math.sin(tt() * 5)
    o = ST([(xf - 170 * s, sy + b), (xf + 170 * s, sy - b)], 7 * s + 2, "#9A7A44")
    for k, ex in ((-1, xf - 160 * s), (1, xf + 160 * s)):
        by = sy + 150 * s - k * b
        o += ST([(ex, sy - k * b), (ex - 30 * s, by - 50 * s)], 2) + ST([(ex, sy - k * b), (ex + 30 * s, by - 50 * s)], 2)
        o += SH([(ex - 50 * s, by - 50 * s), (ex + 50 * s, by - 50 * s), (ex + 40 * s, by), (ex - 40 * s, by)], "#B89A5A", 3)
        o += "".join(lib.ell(ex - 30 * s + i * 20 * s, by - 56 * s, 14 * s, 9 * s, "#9A4A5A", 2) for i in range(4))
    return o
def so_lon(x, y, s=1.0, strike=None):
    """Cuốn sổ sưu khổng lồ mở trang; strike: tên chưa gạch được khoanh đỏ."""
    o = SH([(-260, -170), (0, -150), (260, -172), (264, 160), (0, 176), (-264, 158)], "#F2ECDC", 4) + ST([(0, -150), (0, 176)], 4, "#8A2A1E")
    for i in range(9):
        o += ST([(-230, -120 + i * 30), (-30, -118 + i * 30)], 2, None, 0.45) + ST([(30, -120 + i * 30), (230, -122 + i * 30)], 2, None, 0.45)
    o += text(-130, -90, "Nguyễn Văn Dậu ..... 1 suất", 15, INK, bold=True) + text(120, -90, "Nguyễn Văn Hợi ..... 1 suất", 15, INK, bold=True)
    if strike: o += lib.ell(120, -95, 130, 24, "none", 4).replace(f'stroke="{INK}"', 'stroke="#C0392B"') + text(120, -50, "(đã chết)", 16, "#C0392B", bold=True)
    return lib.g(o, f"translate({x},{y}) scale({s})")
def thang(x, y, rungs, hi=None):
    """Chiếc thang quyền lực: mỗi bậc một nhân vật; hi = chỉ số bậc đang nhấn mạnh."""
    o = ST([(x - 150, y), (x - 60, y - 520)], 10, "#6A4A2A") + ST([(x + 150, y), (x + 240, y - 520)], 10, "#6A4A2A")
    for i, (who, name) in enumerate(rungs):
        ry = y - 40 - i * 120; rx = x + i * 22
        o += ST([(rx - 150, ry), (rx + 150, ry)], 8, "#8A6A3A")
        o += figure(rx + 10, ry, 0.38, who, "sly" if i else "stern", "stand", op=1 if hi is None or hi == i else 0.45) + (label(rx + 200, ry - 30, name, 18) if name else "")
    return o
def hang_den(x, y, n, off, labels=None):
    """Hàng đèn dầu: off = tập chỉ số đèn đã tắt (khói bốc lên)."""
    o = ""
    for i in range(n):
        cx = x + i * 150; on = i not in off
        o += den_dau(cx, y, 1.0, on)
        if not on: o += ST([(cx, y - 86), (cx + 8 * math.sin(tt() * 2 + i), y - 130), (cx - 4, y - 170)], 2.5, "#B8B4AC", 0.6)
        if labels and labels[i]: o += label(cx, y - 200, labels[i], 18)
    return o
def bep_noi_chao(x, y, s=1.0):
    return lib.g(bep(0, 0, 1.0, True) + SH([(-56, -84), (56, -84), (46, -40), (-46, -40)], "#5A4A3A", 3) + "".join(ST([(-20 + i * 20, -92), (-14 + i * 20 + 6 * math.sin(tt() * 2 + i), -140)], 2.5, "#E8E4DC", 0.6) for i in range(3)), f"translate({x},{y}) scale({s})")
def mat_den(x=0, op=0.85):
    return lib.rect(0, 0, 1280, 720, "#06060A", 0, op)
def sân_đình(tod=None):
    return sky_v(tod) + ground(560, tod=tod) + dinh(640, 560, 1.0, tod)
def lang_bg(tod=None, house=True, lit=False):
    return bg_lang(tod, house_x=980 if house else None, house_s=0.8, lit=lit)
def dau_bi_troi(x, y, s=0.85, expr="tired"):
    """Anh Dậu quỳ hai gối, hai tay bị trói giật cánh khuỷu ra sau lưng, dây quấn ngang người."""
    return (figure(x, y, s, "anhdau", expr, "kneel2", nod=12, arms=[(30, 40, -40, 150, "fist"), (40, 40, -50, 150, "fist")])
            + ST([(x - 50 * s, y - 260 * s), (x + 40 * s, y - 244 * s)], 6, "#9A7A44") + ST([(x - 54 * s, y - 224 * s), (x + 36 * s, y - 210 * s)], 6, "#9A7A44")
            + ST([(x - 44 * s, y - 214 * s), (x - 70 * s, y - 120 * s), (x - 50 * s, y - 20 * s)], 4, "#9A7A44"))
def anh_dau_nam(x, y, s=0.85, expr="closed", flip=False):
    """Anh Dậu nằm ngửa trên chõng (đặt chõng ở y+70), đắp chiếu."""
    return chong(x - 140 * s, y + 70, 560 * s) + figure(x + 60 * s, y, s, "anhdau", expr, "lie", flip=flip) + lib.poly([(x - 180 * s, y - 60 * s), (x + 60 * s, y - 60 * s), (x + 70 * s, y + 4), (x - 180 * s, y + 6)], "#6A5A3A")

# ---------------- kế hoạch cảnh ----------------
PLAN = [
# 1 Mở đầu
(1, 1, "Trung", "Đường làng: chị Dậu dắt cái Tý đi về phía cổng gạch nhà ông Nghị giàu có", "day",
 lambda: lang_bg(None, False) + cong_gach(1060, 600, 0.9) + nha_ngoi(1180, 520, 0.6) + figure(420 + tt() * 18, 700, 0.95, "chidau", "sad", "stand", arms=[(30, 40, 80, 150, "open")])
         + figure(560 + tt() * 18, 700, 0.6, "caity", "sad", "stand", arms=[(30, 40, 20, 40, "open")])),
(2, 2, "Cận", "Rổ tre đựng ổ chó con mới đẻ, mắt còn nhắm", "day",
 lambda: lang_bg(None, False) + ro_cho(640, 620, 2.2) + label(640, 200, "ổ chó con mới đẻ, mắt chưa mở", 24)),
(3, 4, "Trung", "Sân gạch nhà Nghị Quế: bà Nghị chỉ trỏ chê cái Tý gầy, ông Nghị đứng cạnh; chị Dậu cúi đầu", "day",
 lambda: sky_v() + nha_ngoi(640, 520, 1.0) + san_gach(520) + figure(380, 700, 0.95, "chidau", "sad", "stand", nod=12) + figure(600, 700, 0.6, "caity", "fear", "stand")
         + figure(860, 700, 0.95, "banghi", "sly", "stand", flip=True, arms=[(30, 40, 150, 90, "point")]) + figure(1080, 700, 0.95, "nghique", "smile", "stand", flip=True) + ro_cho(500, 700, 0.6)
         + label(860, 150, "gầy quá, ít tuổi quá…", 24)),
(5, 5, "Cận", "Cận mặt chị Dậu: hiền, mắt buồn, không phải kẻ ác", "day",
 lambda: sky_v() + figure(640, 900, 1.3, "chidau", "sad", "bust")),
(6, 6, "Trung", "Ngoài đình: anh Dậu quỳ hai gối bị trói; trống thúc sưu", "dusk",
 lambda: sân_đình("dusk") + trong(1100, 640, 0.9, True) + dau_bi_troi(500, 690) + figure(760, 700, 0.85, "caile", "angry", "stand", flip=True, arms=[(30, 40, 60, 60, "cane")])),
(7, 8, "Trung", "Chị Dậu đứng trước túp lều; tiêu đề: Tắt đèn – Ngọn đèn nào đã tắt?", "dusk",
 lambda: lang_bg("dusk") + den_dau(980, 470, 1.2, tt() < 3) + figure(420, 700, 1.0, "chidau", "worry", "stand", arms=[(30, 40, 110, 70, "baby")])
         + label(640, 80, "TẮT ĐÈN", 40) + label(640, 150, "Ngọn đèn nào đã tắt trong đời chị Dậu?", 24)),
# 2 Giới thiệu
(9, 10, "Trung", "Người dẫn chuyện chào; làng quê Bắc Bộ trước Cách mạng, lũy tre, đình làng", "day",
 lambda: sky_v() + tre(1180, 560, 300) + ground(560) + dinh(860, 560, 0.7) + label(820, 100, "Bình phẩm văn học · Tắt đèn", 26)),
(11, 12, "Trung", "Nhà nho Ngô Tất Tố ngồi bên án thư đọc sách; nhãn làng Lộc Hà, đầu xứ Tố", "day",
 lambda: trong_nha_giau("day", "nghi") + lib.rect(700, 480, 440, 26, "#3A2016", 4) + figure(900, 640, 0.95, "ngotatto", "focus", "sit", flip=True, arms=[(30, 40, 110, 70, "book")])
         + label(420, 300, "Lộc Hà · Từ Sơn · Bắc Ninh · 1894", 22) + label(420, 360, "\"đầu xứ Tố\"", 22)),
(13, 14, "Trung", "Ngô Tất Tố bỏ khoa cử làm báo: ngồi viết bên bàn, bó báo; nhìn ra ruộng có người nông dân", "day",
 lambda: interior("day") + lib.rect(900, 140, 280, 260, "#C8C49A", 4) + "".join(SH([(920 + (i % 6) * 44, 380 - (i // 6) * 36), (940 + (i % 6) * 44, 360 - (i // 6) * 36), (960 + (i % 6) * 44, 380 - (i // 6) * 36)], "#6A8A3A", 2) for i in range(18))
         + lib.rect(300, 480, 520, 26, "#5A3E26", 4) + figure(480, 640, 0.95, "ngotatto", "focus", "sit", arms=[(30, 40, 150, 90, "pen"), (40, 40, 180, 110, "paper")])
         + "".join(lib.rect(650 + i * 6, 440 - i * 10, 120, 10, "#E8E2D2", 2) for i in range(4)) + label(560, 120, "làm báo · viết phóng sự · dịch sách", 22)),
(15, 16, "Trung", "Tờ báo đăng Tắt đèn 1937, cuốn sách 1939; làng quê mùa sưu như có giặc", "day",
 lambda: lang_bg("dusk", False) + lib.rect(480, 140, 320, 240, "#E8E2D2", 4) + text(640, 190, "TẮT ĐÈN", 30, INK, bold=True) + "".join(ST([(500, 220 + i * 22), (780, 220 + i * 22)], 2, None, 0.4) for i in range(6))
         + label(640, 420, "đăng báo 1937 · in sách 1939", 22) + trong(1050, 640, 0.6, True)),
(17, 17, "Trung", "Ngô Tất Tố đi kháng chiến trên đường rừng Việt Bắc; nhãn mất năm 1954", "day",
 lambda: sky_v("dawn") + tre(200, 500, 300, tod="dawn") + tre(1100, 500, 280, tod="dawn") + ground(500, tod="dawn") + road("dawn")
         + figure(600 + tt() * 18, 700, 0.85, "ngotatto", "stern", "stand", arms=[(30, 40, 40, 150, "bindle")]) + label(640, 80, "Kháng chiến · mất năm 1954 ở Việt Bắc", 24)),
# 3 Trước khi bắt đầu
(18, 19, "Trung", "Cuốn Tắt đèn khép lại bên ngọn đèn dầu; nhãn lưu ý", "night",
 lambda: trong_nha_tranh("night", lamp=True, door=False, bep_=False) + label(640, 160, "Kể toàn bộ tiểu thuyết, kể cả đoạn kết", 26) + label(640, 230, "những cảnh nặng nề chỉ kể vừa đủ", 22)),
(20, 21, "Trung", "Ô bình luận trên nền làng quê", "day",
 lambda: lang_bg() + bubble(560, 300, 520, 200, text(560, 290, "Bạn nghĩ sao?", 40, INK, bold=True) + text(560, 345, "Để lại bình luận nhé", 24, "#6A4A2E"))),
# 4 Làng Đông Xá vào mùa sưu
(22, 22, "Toàn", "Làng Đông Xá: lũy tre, mái rạ, đình làng xa; nhãn 'làng Đông Xá · mùa thúc sưu'", "dusk",
 lambda: sky_v("dusk") + tre(160, 480, 300, tod="dusk") + tre(1120, 480, 280, tod="dusk") + ground(480, tod="dusk") + dinh(640, 480, 0.55, "dusk")
         + nha_tranh(300, 560, 0.5, tod="dusk") + nha_tranh(980, 560, 0.5, tod="dusk") + label(640, 80, "Làng Đông Xá · những ngày thúc sưu", 26)),
(23, 23, "Trung", "Thuế thân: người đàn ông nông dân đứng, nhãn 'từ 18 tuổi · nộp hằng năm · vì đang sống'", "day",
 lambda: lang_bg() + figure(640, 700, 1.0, "danong", "worry", "stand") + label(640, 100, "Thuế thân", 32) + label(640, 160, "đàn ông từ 18 tuổi · nộp hằng năm · chỉ vì đang sống", 22)),
(24, 24, "Trung", "Người nông dân đứng trên mảnh đất cằn không ruộng: vẫn phải nộp", "day",
 lambda: sky_v() + ground(520) + figure(640, 700, 1.0, "xien", "sad", "stand", arms=[(30, 40, 110, 80, "open")]) + label(640, 100, "Không có ruộng cũng phải nộp", 28)),
(25, 25, "Trung", "Trong lều tranh, người đàn ông ốm nằm trên chõng: vẫn phải nộp", "day",
 lambda: trong_nha_tranh("day", bep_=False) + anh_dau_nam(640, 620, 0.85, "tired") + label(640, 100, "Ốm đau cũng phải nộp", 28)),
(26, 26, "Trung", "Ngôi mộ mới đắp bên cánh đồng; nhãn 'chết rồi cũng chưa chắc đã thoát'", "dusk",
 lambda: sky_v("dusk") + ground(540, tod="dusk") + SH([(560, 600), (600, 540), (680, 530), (740, 600)], "#7A6A4A", 3) + lib.rect(630, 470, 24, 80, "#8A7A5A", 2)
         + "".join(ST([(640 + i * 6, 470), (636 + i * 8, 430)], 2, "#B83A2A") for i in range(3)) + label(640, 100, "chết rồi cũng chưa chắc đã thoát", 28)),
(27, 27, "Trung", "Ngoài đình, người tuần đinh nện trống cái thúc sưu", "dusk",
 lambda: sân_đình("dusk") + trong(720, 640, 1.3, True) + figure(480, 700, 0.95, "nguoinha", "angry", "stand", arms=[(30, 40, 150, 40, "cane")])),
(28, 28, "Trung", "Trong đình: lý trưởng, chánh tổng ngồi chễm chệ trên sập; sổ sách, roi song, cuộn thừng", "dusk",
 lambda: sân_đình("dusk") + sap_gu(640, 640, 520) + figure(540, 566, 0.85, "lytruong", "stern", "sit_cross", arms=[(30, 40, 120, 70, "ledger")]) + figure(760, 566, 0.85, "pholy", "sly", "sit_cross", flip=True)
         + ST([(420, 600), (480, 560)], 6, "#8A5A2A") + "".join(lib.ell(870, 590 - i * 8, 26, 9, "none", 3) for i in range(3))),
(29, 29, "Trung", "Người đàn ông chưa nộp đủ bị lôi ra đình, bị trói; cai lệ giơ roi", "dusk",
 lambda: sân_đình("dusk") + figure(420, 690, 0.85, "xien", "fear", "kneel2", arms=[(30, 40, -40, 150, "fist")]) + ST([(380, 480), (450, 494)], 6, "#9A7A44")
         + figure(640, 700, 0.9, "caile", "angry", "stand", flip=True, arms=[(30, 40, 60, 40, "cane")]) + figure(1000, 700, 0.85, "danba", "worry", "stand", flip=True, arms=[(30, 40, 120, 80, "money")])),
(30, 31, "Trung", "Bộ máy hương lý: lý trưởng cầm sổ, cai lệ cầm roi, người nhà cầm thừng — dùng với chính dân làng", "dusk",
 lambda: sân_đình("dusk") + figure(380, 700, 0.9, "lytruong", "stern", "stand", arms=[(30, 40, 110, 70, "ledger")]) + figure(620, 700, 0.9, "caile", "stern", "stand", arms=[(30, 40, 60, 60, "cane")])
         + figure(860, 700, 0.9, "nguoinha", "sly", "stand", arms=[(30, 40, 110, 90, "rope")]) + label(640, 80, "thực dân đặt ra · hương lý trong làng thu", 22)),
(32, 32, "Trung", "Trong đình bày cỗ ăn uống; ngoài sân người bị trói ngồi chờ", "night",
 lambda: sân_đình("night") + glow(640, 420, 300, "#FFC870", 0.3) + lib.rect(480, 520, 320, 20, "#5A3A22", 3) + "".join(lib.ell(520 + i * 60, 512, 22, 8, "#E8E2D2", 2) for i in range(5))
         + figure(560, 520, 0.6, "lytruong", "smile", "sit_cross") + figure(720, 520, 0.6, "pholy", "smile", "sit_cross", flip=True)
         + figure(220, 700, 0.8, "xien", "tired", "kneel2", nod=10, arms=[(30, 40, -40, 150, "fist")]) + figure(1060, 700, 0.8, "danong", "tired", "kneel2", flip=True, nod=10, arms=[(30, 40, -40, 150, "fist")])),
(33, 33, "Toàn", "Trống cái thúc sưu rung trong đêm, sóng âm lan ra khắp làng", "night",
 lambda: sky_v("night") + trang(1080, 130) + tre(160, 480, 300, tod="night") + ground(480, tod="night") + trong(640, 640, 1.6, True)),
# 5 Gia đình chị Dậu
(34, 34, "Toàn", "Túp lều tranh xiêu vẹo của nhà chị Dậu cuối xóm; nhãn 'cùng đinh'", "day",
 lambda: lang_bg(None, False) + nha_tranh(640, 560, 1.0) + label(640, 80, "nhà chị Dậu · hạng cùng đinh, nghèo nhất làng", 24)),
(35, 36, "Trung", "Hai ngôi mộ mới bên ruộng: mẹ anh Dậu và chú Hợi; chị Dậu, anh Dậu đứng chịu tang", "dusk",
 lambda: sky_v("dusk") + ground(540, tod="dusk") + "".join(SH([(x - 80, 610), (x - 40, 550), (x + 40, 544), (x + 80, 610)], "#7A6A4A", 3) + lib.rect(x - 10, 480, 20, 80, "#8A7A5A", 2) for x in (760, 1000))
         + label(760, 440, "mẹ", 18) + label(1000, 440, "chú Hợi", 18) + figure(300, 700, 0.9, "anhdau", "sad", "stand", nod=10) + figure(500, 700, 0.9, "chidau", "sad", "stand", nod=10)),
(37, 37, "Trung", "Trong lều: anh Dậu nằm rên trên chõng tre", "day",
 lambda: trong_nha_tranh("day", bep_=False) + anh_dau_nam(640, 620, 0.85, "tired")),
(38, 38, "Trung", "Ba đứa con: cái Tý bế em trông thằng Dần đang kêu đói; cái Tỉu trong nôi", "day",
 lambda: trong_nha_tranh("day") + figure(460, 700, 0.7, "caity", "calm", "stand", arms=[(30, 40, 100, 60, "open")]) + figure(620, 700, 0.6, "thangdan", "cry", "stand")
         + noi(880, 560, 1.0) + label(460, 300, "cái Tý · 7 tuổi", 18) + label(620, 330, "thằng Dần", 18) + label(880, 330, "cái Tỉu", 18)),
(39, 40, "Trung", "Chị Dậu khỏe mạnh, tháo vát: tay bế cái Tỉu, nấu nồi khoai bên bếp", "day",
 lambda: trong_nha_tranh("day", bep_=False) + bep_noi_chao(820, 680, 1.0) + figure(520, 700, 1.0, "chidau", "calm", "stand", arms=[(30, 40, 110, 70, "baby")])),
(41, 41, "Trung", "Gia sản: túp lều, ổ chó mới đẻ, mấy gánh khoai", "day",
 lambda: lang_bg(None, False) + nha_tranh(380, 560, 0.8) + ro_cho(760, 680, 1.0) + "".join(SH([(x - 50, 690), (x + 50, 690), (x + 40, 640), (x - 40, 640)], "#B89A5A", 3) + "".join(lib.ell(x - 30 + i * 20, 634, 14, 9, "#9A4A5A", 2) for i in range(4)) for x in (960, 1100))),
(42, 43, "Trung", "Chị Dậu dốc ngược cái ống tre tiết kiệm: rỗng; nhãn 'không còn một đồng · hai suất sưu'", "day",
 lambda: trong_nha_tranh("day") + figure(560, 700, 1.0, "chidau", "worry", "stand", arms=[(30, 40, 130, 40, "open")]) + label(640, 100, "không còn lấy một đồng", 26) + label(640, 160, "mà phải nộp hai suất sưu", 22)),
# 6 Anh Dậu bị trói ngoài đình
(44, 44, "Trung", "Bọn tay sai lôi anh Dậu đang ốm ra khỏi lều", "day",
 lambda: lang_bg(None, False) + nha_tranh(300, 560, 0.85) + lib.g(figure(0, 0, 0.95, "anhdau", "fear", "stand", nod=8, arms=[(30, 40, 170, 60, "open")]), f"translate({600 + tt() * 14:.0f},700) rotate(-6)")
         + figure(860 + tt() * 14, 700, 0.95, "nguoinha", "angry", "stand", arms=[(30, 40, -60, 60, "fist"), (40, 40, 80, 120, "rope")])),
(45, 45, "Trung", "Ngoài đình: anh Dậu quỳ hai gối, bị trói giật cánh khuỷu, run cầm cập; cai lệ quất roi", "dusk",
 lambda: sân_đình("dusk") + lib.g(dau_bi_troi(500, 690, 0.9, "fear"), f"translate({2*math.sin(tt()*30):.1f},0)") + figure(760, 700, 0.9, "caile", "angry", "stand", flip=True, arms=[(30, 40, 50, 30, "cane")])),
(46, 47, "Trung", "Chị Dậu gánh khoai đi bán trên đường làng", "day",
 lambda: lang_bg(None, False) + road() + figure(560 + tt() * 25, 700, 0.95, "chidau", "worry", "stand", arms=[(30, 40, 60, 40, "fist")]) + ganh_khoai(560 + tt() * 25, 700, 0.95)),
(48, 48, "Trung", "Chị Dậu gõ cổng nhà giàu: cổng đóng; một ông lý giơ ngón tay đòi lãi", "day",
 lambda: lang_bg(None, False) + cong_gach(800, 600, 0.9) + lib.rect(720, 380, 160, 220, "#5A3020", 3) + figure(520, 700, 0.95, "chidau", "worry", "stand", arms=[(30, 40, 140, 60, "fist")])
         + figure(1060, 700, 0.85, "pholy", "sly", "stand", flip=True, arms=[(30, 40, 110, 40, "point")]) + label(1060, 280, "lãi cắt cổ", 20)),
(49, 49, "Trung", "Trong lều: thằng Dần khóc vì đói, cái Tỉu khóc trong nôi", "day",
 lambda: trong_nha_tranh("day") + figure(520, 700, 0.6, "thangdan", "cry", "stand") + noi(820, 560, 1.0, cry=True)),
(50, 50, "Toàn", "Trống đình dội từng hồi, sóng âm lan qua lũy tre", "dusk",
 lambda: sky_v("dusk") + tre(200, 500, 300, tod="dusk") + ground(500, tod="dusk") + dinh(900, 500, 0.6, "dusk") + trong(640, 660, 1.2, True)),
(51, 51, "Trung", "Chị Dậu đứng giữa ngõ hẹp, hai bên tường cao như dồn vào góc", "dusk",
 lambda: sky_v("dusk") + ground(560, tod="dusk") + lib.poly([(0, 0), (420, 160), (420, 720), (0, 720)], "#4A3A2E") + lib.poly([(1280, 0), (860, 160), (860, 720), (1280, 720)], "#4A3A2E")
         + figure(640, 700, 1.0, "chidau", "fear", "stand")),
(52, 54, "Trung", "Trong lều trống trơn: chị Dậu nhìn quanh, ổ chó con trong rổ và những đứa con", "dusk",
 lambda: trong_nha_tranh("dusk") + figure(420, 700, 1.0, "chidau", "worry", "stand") + ro_cho(660, 690, 0.8) + figure(860, 700, 0.65, "caity", "calm", "stand", flip=True) + figure(980, 700, 0.55, "thangdan", "worry", "stand", flip=True)
         + label(640, 100, "không ruộng · không trâu · không đồ đạc", 22)),
(55, 55, "Cận", "Cận mặt chị Dậu nhìn cái Tý, quyết định đau đớn", "dusk",
 lambda: trong_nha_tranh("dusk", bep_=False) + figure(460, 900, 1.2, "chidau", "sad", "bust") + figure(980, 720, 0.85, "caity", "calm", "stand", flip=True)),
# 7 Đêm trước khi bán con
(56, 57, "Trung", "Đêm trong lều, đèn dầu: chị Dậu ngồi xếp bằng bên cái Tý, không nói nên lời; cái Tý hiểu ra", "night",
 lambda: trong_nha_tranh("night", lamp=True, door=False, bep_=False) + figure(560, 690, 0.95, "chidau", "sad", "sit_cross", nod=10) + figure(760, 690, 0.75, "caity", "worry", "sit_cross", flip=True)),
(58, 58, "Trung", "Cái Tý quỳ khóc van u đừng bán con", "night",
 lambda: trong_nha_tranh("night", lamp=True, door=False, bep_=False) + figure(520, 690, 0.95, "chidau", "cry", "sit_cross") + figure(740, 700, 0.75, "caity", "cry", "kneel2", flip=True, arms=[(30, 40, 120, 60, "open"), (40, 40, 110, 70, "open")])
         + label(640, 120, "u đừng bán con…", 26)),
(59, 61, "Trung", "Cái Tý tự nín, lau nước mắt, nhìn về phía đình nơi thầy bị trói", "night",
 lambda: trong_nha_tranh("night", lamp=True, door=False, bep_=False) + figure(520, 690, 0.95, "chidau", "sad", "sit_cross") + figure(760, 690, 0.75, "caity", "calm", "sit_cross", flip=True, arms=[(30, 40, 40, -10, "fist")])
         + bubble(1000, 220, 300, 160, dau_bi_troi(1000, 290, 0.25))),
(62, 63, "Trung", "Chị Dậu ôm chặt cái Tý mà khóc", "night",
 lambda: trong_nha_tranh("night", lamp=True, door=False, bep_=False) + figure(600, 690, 0.95, "chidau", "cry", "sit_cross", arms=[(30, 40, 150, 60, "open"), (40, 40, 140, 80, "open")]) + figure(720, 690, 0.75, "caity", "cry", "sit_cross", flip=True)),
# 8 Nhà Nghị Quế
(64, 64, "Trung", "Sáng: chị Dậu dắt cái Tý, xách rổ chó con, đi qua cổng gạch nhà Nghị Quế", "day",
 lambda: sky_v() + nha_ngoi(900, 520, 0.8) + cong_gach(640, 600, 1.0) + san_gach(600) + figure(500 + tt() * 15, 700, 0.95, "chidau", "sad", "stand", arms=[(30, 40, 90, 140, "fist")]) + ro_cho(560 + tt() * 15, 600, 0.55)
         + figure(640 + tt() * 15, 700, 0.6, "caity", "sad", "stand")),
(65, 66, "Trung", "Gian giữa nhà giàu: vợ chồng Nghị Quế ngồi sập gụ, ông Nghị béo bụng phệ; nhãn 'lý trưởng → nghị viên nhờ biếu quan'", "day",
 lambda: trong_nha_giau("day", "nghi") + sap_gu(640, 640, 460) + figure(560, 566, 0.9, "nghique", "smile", "sit_cross") + figure(740, 566, 0.85, "banghi", "sly", "sit_bench", flip=True)
         + label(640, 250, "lý trưởng → nghị viên · nhờ cơm rượu, bò lợn biếu quan", 20)),
(67, 67, "Trung", "Bà Nghị đứng soi cái Tý từ đầu đến chân, chỉ trỏ chê gầy", "day",
 lambda: trong_nha_giau("day", "nghi") + figure(760, 700, 1.0, "banghi", "sly", "stand", flip=True, arms=[(30, 40, 150, 120, "point")]) + figure(520, 700, 0.65, "caity", "fear", "stand")
         + figure(300, 700, 0.95, "chidau", "sad", "kneel2") + label(760, 230, "gầy, ít tuổi…", 22)),
(68, 69, "Trung", "Ông Nghị ngồi xếp bằng trên sập cầm tờ văn tự, giảng điều kiện: điểm chỉ, chồng ký, lý trưởng nhận thực", "day",
 lambda: trong_nha_giau("day", "nghi") + sap_gu(700, 640, 420) + figure(700, 566, 0.95, "nghique", "talk", "sit_cross", flip=True, arms=[(30, 40, 120, 60, "paper")])
         + figure(340, 700, 0.95, "chidau", "worry", "kneel2") + label(700, 240, "điểm chỉ · chồng ký · lý trưởng nhận thực", 20)),
(70, 70, "Trung", "Ông giáo dạy học trong nhà ngồi bàn viết văn tự (tay phải bút, tay trái giữ giấy)", "day",
 lambda: trong_nha_giau("day", "nghi") + lib.rect(520, 500, 360, 24, "#4A2A1C", 3) + figure(700, 690, 0.95, "giao", "focus", "sit", flip=True, arms=[(30, 40, 150, 90, "pen"), (40, 40, 170, 110, "paper")])),
(71, 71, "Cận", "Bàn tay buộc giẻ của chị Dậu chìa hai ngón bôi mực, in lên tờ văn tự", "day",
 lambda: trong_nha_giau("day", "nghi") + lib.rect(360, 360, 560, 260, "#F2ECDC", 4) + "".join(ST([(400, 400 + i * 26), (880, 400 + i * 26)], 2, None, 0.4) for i in range(7))
         + text(640, 390, "VĂN TỰ", 26, INK, bold=True)
         + SH([(800, 720), (790, 600), (820, 560), (900, 556), (930, 600), (930, 720)], "#D8A67C", 4)            # lòng bàn tay
         + SH([(796, 640), (930, 630), (932, 690), (798, 700)], "#C8BEA8", 3) + ST([(800, 660), (930, 652)], 2, "#9A907A")   # giẻ buộc
         + SH([(820, 566), (812, 480), (838, 474), (848, 562)], "#D8A67C", 3.5) + SH([(852, 560), (852, 470), (878, 470), (880, 560)], "#D8A67C", 3.5)   # hai ngón chìa ra
         + SH([(884, 566), (920, 560), (926, 590), (888, 596)], "#C8966C", 3)                                       # ngón gập
         + lib.ell(825, 476, 11, 8, "#2A2420", 0) + lib.ell(865, 472, 11, 8, "#2A2420", 0)                          # đầu ngón bôi mực
         + (lib.ell(820, 560 - 30, 0, 0, "none", 0) + lib.ell(700, 560, 14, 10, "#2A2420", 0, 0.85) + lib.ell(736, 556, 14, 10, "#2A2420", 0, 0.85) if tt() > 2 else "")),
(72, 72, "Trung", "Ông Nghị khoa tay giảng giải 'nhà tao mua là thương tình'; chị Dậu quỳ cúi đầu", "day",
 lambda: trong_nha_giau("day", "nghi") + sap_gu(700, 640, 420) + figure(700, 566, 0.95, "nghique", "talk", "sit_cross", flip=True, arms=[(30, 40, 130, 20, "open")])
         + figure(340, 700, 0.95, "chidau", "sad", "kneel2", nod=14) + label(700, 230, "nhà tao mua là thương tình, chứ không ép", 22)),
(73, 74, "Trung", "Bà Nghị xách rổ chó con; vài đồng bạc trong tay chị Dậu", "day",
 lambda: trong_nha_giau("day", "nghi") + figure(800, 700, 1.0, "banghi", "smile", "stand", flip=True) + ro_cho(700, 610, 0.7) + figure(400, 700, 0.95, "chidau", "sad", "kneel2", arms=[(30, 40, 140, 100, "money")])
         + label(640, 230, "cả con lẫn chó: vài đồng bạc", 24)),
(75, 75, "Trung", "Sân gạch: chị Dậu nhặt cái nón rách bị chó cắn, cúi chào vợ chồng ông Nghị trên thềm", "day",
 lambda: sky_v() + nha_ngoi(800, 560, 0.9) + san_gach(560) + figure(760, 560, 0.7, "nghique", "smile", "stand", flip=True) + figure(880, 560, 0.7, "banghi", "smile", "stand", flip=True)
         + figure(420, 700, 0.95, "chidau", "sad", "stand", nod=22, arms=[(30, 40, 120, 120, "non_rach")])),
(76, 76, "Trung", "Cái Tý đứng một mình giữa sân gạch nhìn theo mẹ", "day",
 lambda: sky_v() + nha_ngoi(800, 560, 0.9) + san_gach(560) + figure(760, 700, 0.75, "caity", "cry", "stand", flip=True) + g(figure(180 - tt() * 10, 700, 0.8, "chidau", "sad", "stand"), "", 0.7)),
# 9 Bình phẩm 1
(77, 79, "Trung", "Người dẫn chuyện; vợ chồng Nghị Quế ngồi sập mặc cả", "day",
 lambda: trong_nha_giau("day", "nghi") + sap_gu(840, 640, 460) + figure(760, 566, 0.85, "nghique", "talk", "sit_cross") + figure(940, 566, 0.8, "banghi", "sly", "sit_bench", flip=True) + label(840, 230, "chỉ cần để họ mặc cả", 22)),
(80, 80, "Trung", "Người dẫn chuyện; cán cân: cái Tý một bên, ổ chó con một bên, ngang nhau", "day",
 lambda: sky_v() + ground(600) + ST([(840, 600), (840, 380)], 10, "#6A5A3A") + ST([(620, 380), (1060, 380)], 8, "#6A5A3A")
         + figure(640, 380, 0.4, "caity", "sad", "stand") + ro_cho(1040, 380, 0.7) + label(840, 150, "một đứa trẻ = một ổ chó con", 24)),
(81, 82, "Trung", "Người dẫn chuyện; người mẹ cúi đầu dưới bóng một bàn tay khổng lồ của trật tự", "dusk",
 lambda: sky_v("dusk") + ground(600, tod="dusk") + SH([(560, 0), (1280, 0), (1280, 220), (900, 300), (700, 260)], "#1A1410", 0, op=0.75)
         + figure(840, 700, 0.95, "chidau", "sad", "stand", nod=14) + label(840, 360, "kẻ ác là cái trật tự", 24)),
# 10 Thuế của người đã chết
(83, 83, "Trung", "Chị Dậu ôm tiền chạy về phía đình", "dusk",
 lambda: sân_đình("dusk") + figure(240 + tt() * 50, 700, 0.95, "chidau", "worry", "stand", arms=[(30, 40, 100, 80, "money")])),
(84, 85, "Trung", "Lý trưởng ngồi sập lật sổ, ngón tay chỉ: mới đủ suất anh Dậu, còn suất chú Hợi", "dusk",
 lambda: sân_đình("dusk") + sap_gu(700, 640, 420) + figure(700, 566, 0.9, "lytruong", "stern", "sit_cross", flip=True, arms=[(30, 40, 130, 70, "ledger")])
         + figure(340, 700, 0.95, "chidau", "shock", "stand", arms=[(30, 40, 110, 80, "money")]) + label(700, 240, "còn suất sưu của chú Hợi", 24)),
(86, 88, "Cận", "Cuốn sổ sưu mở: tên Hợi chưa gạch, khoanh đỏ '(đã chết)'", "dusk",
 lambda: sân_đình("dusk") + so_lon(640, 330, 1.2, strike=True)),
(89, 89, "Trung", "Đêm khuya: hai người khiêng anh Dậu trên cáng tre về lều như khiêng cái xác", "night",
 lambda: lang_bg("night", True, True) + figure(380 + tt() * 15, 700, 0.85, "danong", "tired", "stand", arms=[(30, 40, 90, 120, "fist")]) + figure(820 + tt() * 15, 700, 0.85, "xien", "tired", "stand", flip=True, arms=[(30, 40, 90, 120, "fist")])
         + cang(600 + tt() * 15, 600, 1.0) + figure(720 + tt() * 15, 592, 0.7, "anhdau", "closed", "lie")),
(90, 91, "Trung", "Trong lều đêm: anh Dậu nằm sóng soài trên chõng; chị Dậu quỳ hai gối bên chõng thức suốt đêm", "night",
 lambda: trong_nha_tranh("night", lamp=True, door=False, bep_=False) + anh_dau_nam(560, 620, 0.85) + figure(900, 700, 0.9, "chidau", "sad", "kneel2", flip=True, arms=[(30, 40, 150, 120, "open")])),
(92, 94, "Cận", "Cận mặt chị Dậu dưới ánh đèn dầu, mắt đỏ; xa xa tiếng trống đình", "night",
 lambda: trong_nha_tranh("night", lamp=True, door=False, bep_=False) + figure(560, 900, 1.2, "chidau", "cry", "bust") + label(1000, 200, "tiền đã nộp · con đã bán · nợ vẫn chưa hết", 18)),
# 11 Bình phẩm 2
(95, 96, "Trung", "Người dẫn chuyện; cuốn sổ sưu khổng lồ, tên người chết chưa gạch", "day",
 lambda: sky_v() + ground(600) + so_lon(840, 330, 1.0, strike=True)),
(97, 98, "Trung", "Người dẫn chuyện; dòng sổ chỉ có tên và tiền: không có ốm, khỏe, sống, chết", "day",
 lambda: sky_v() + ground(600) + so_lon(840, 330, 1.0) + label(840, 560 - 40, "tên → tiền", 24)),
(99, 100, "Trung", "Người dẫn chuyện; lý trưởng cũng bị quan trên đòi: hắn cúi đầu trước chánh tổng", "day",
 lambda: sky_v() + ground(560) + figure(700, 700, 0.9, "lytruong", "fear", "stand", nod=18) + figure(1000, 700, 0.95, "quanphu", "stern", "stand", flip=True, arms=[(30, 40, 130, 40, "point")])),
(101, 101, "Trung", "Người dẫn chuyện; các bánh răng: cai lệ, lý trưởng, quan phủ — cộng lại thành cỗ máy nghiền", "day",
 lambda: sky_v("dusk") + ground(600, tod="dusk") + "".join(lib.g(lib.circ(0, 0, r, "#5A5048", 5) + "".join(ST([(0, 0), (r * math.cos(a + tt() * sp), r * math.sin(a + tt() * sp))], 4) for a in [k * 1.0472 for k in range(6)]), f"translate({x},{y})") for x, y, r, sp in [(640, 300, 100, 0.5), (820, 400, 80, -0.6), (980, 290, 90, 0.55)])
         + label(820, 560 - 40, "một bộ máy nghiền nát con người", 22)),
# 12 Bát cháo hàng xóm
(102, 102, "Trung", "Sáng: bà lão hàng xóm lưng còng bưng bát gạo sang lều chị Dậu", "day",
 lambda: lang_bg(None, False) + nha_tranh(940, 560, 0.85) + figure(500 + tt() * 15, 700, 0.85, "balao", "calm", "stand", arms=[(30, 40, 120, 80, "bowl")]) + figure(780, 700, 0.9, "chidau", "worry", "stand", flip=True)),
(103, 103, "Trung", "Trong lều: chị Dậu nấu nồi cháo loãng bên bếp rơm, múc ra bát, ngồi xổm quạt cho nguội", "day",
 lambda: trong_nha_tranh("day", bep_=False) + bep_noi_chao(420, 690, 1.0) + bat(640, 700, 1.0, "com") + figure(780, 690, 0.95, "chidau", "worry", "squat", flip=True, arms=[(30, 40, 120, 70, "fan")])),
(104, 104, "Trung", "Anh Dậu ngồi mép chõng run rẩy kề bát cháo vào miệng; chị Dậu ngồi xổm đỡ", "day",
 lambda: trong_nha_tranh("day", bep_=False) + chong(470, 690, 420) + lib.g(figure(430, 690, 0.95, "anhdau", "tired", "sit_bench", arms=[(30, 40, 90, 20, "bowl")]), f"translate({1.5*math.sin(tt()*25):.1f},0)")
         + figure(720, 690, 0.95, "chidau", "worry", "squat", flip=True, arms=[(30, 40, 150, 60, "open")])),
(105, 105, "Trung", "Ngoài ngõ: tiếng quát tháo; trong lều hai vợ chồng giật mình quay ra cửa", "day",
 lambda: trong_nha_tranh("day", bep_=False) + chong(470, 690, 420) + figure(430, 690, 0.95, "anhdau", "fear", "sit_bench", arms=[(30, 40, 90, 40, "bowl")])
         + figure(720, 690, 0.95, "chidau", "fear", "squat") + label(1045, 200, "QUÁT!", 30, "#E8DCC0", "#7A1E1E")),
(106, 106, "Trung", "Cai lệ và người nhà lý trưởng sầm sập xông vào ngõ: roi song, tay thước, dây thừng", "day",
 lambda: lang_bg(None, False) + nha_tranh(980, 560, 0.85) + rao(0, 460, 650) + figure(360 + tt() * 40, 700, 0.95, "caile", "angry", "stand", arms=[(30, 40, 60, 40, "cane")])
         + figure(540 + tt() * 40, 700, 0.95, "nguoinha", "angry", "stand", arms=[(30, 40, 110, 90, "rope")])),
(107, 107, "Trung", "Anh Dậu nghe tiếng quát lăn đùng ra chõng, nằm ngất; bát cháo đổ", "day",
 lambda: trong_nha_tranh("day", bep_=False) + anh_dau_nam(520, 620, 0.85) + bat(820, 704, 1.0) + SH([(860, 700), (920, 696), (940, 708), (870, 712)], "#E8E2D2", 2, op=0.8)
         + figure(1000, 690, 0.95, "chidau", "shock", "squat", flip=True)),
# 13 Tức nước vỡ bờ
(108, 109, "Trung", "Trong lều, cửa liếp: chị Dậu run run chắp tay van xin cai lệ, xưng cháu gọi ông", "day",
 lambda: trong_nha_tranh("day", bep_=False) + anh_dau_nam(380, 620, 0.7) + figure(700, 700, 0.95, "chidau", "worry", "stand", nod=10, arms=[(30, 40, 100, 30, "fist"), (40, 40, 96, 34, "fist")])
         + figure(960, 700, 0.95, "caile", "angry", "stand", flip=True, arms=[(30, 40, 60, 40, "cane")]) + label(830, 120, "cháu van ông…", 24)),
(110, 110, "Trung", "Cai lệ bịch vào ngực chị Dậu rồi sấn đến chõng định trói anh Dậu", "day",
 lambda: trong_nha_tranh("day", bep_=False) + anh_dau_nam(380, 620, 0.7) + lib.g(figure(0, 0, 0.95, "chidau", "fear", "stand"), "translate(640,700) rotate(-8)")
         + figure(900, 700, 0.95, "caile", "angry", "stand", flip=True, arms=[(30, 40, 170, 70, "fist")])),
(111, 112, "Trung", "Chị Dậu đứng chắn trước chõng, cự lại: 'Chồng tôi đau ốm, ông không được phép hành hạ!'", "day",
 lambda: trong_nha_tranh("day", bep_=False) + anh_dau_nam(380, 620, 0.7) + figure(680, 700, 1.0, "chidau", "stern", "stand", arms=[(30, 40, 130, 60, "open")])
         + figure(920, 700, 0.95, "caile", "angry", "stand", flip=True, arms=[(30, 40, 60, 40, "cane")]) + label(800, 120, "Chồng tôi đau ốm, ông không được phép hành hạ!", 20)),
(113, 113, "Trung", "Cai lệ tát chị Dậu, nhảy vào cạnh anh Dậu", "day",
 lambda: trong_nha_tranh("day", bep_=False) + anh_dau_nam(380, 620, 0.7) + lib.g(figure(0, 0, 1.0, "chidau", "angry", "stand"), "translate(760,700) rotate(-6)")
         + figure(560, 700, 0.95, "caile", "angry", "stand", arms=[(30, 40, 160, 40, "open")])),
(114, 114, "Cận", "Cận mặt chị Dậu nghiến hai hàm răng: 'Mày trói ngay chồng bà đi, bà cho mày xem!'", "day",
 lambda: trong_nha_tranh("day", bep_=False) + figure(640, 900, 1.3, "chidau", "angry", "bust") + label(640, 80, "gọi mày · xưng bà", 26)),
(115, 115, "Trung", "Ngưỡng cửa lều: chị Dậu túm cổ cai lệ ấn dúi ra cửa; hắn ngã chỏng quèo ngoài sân", "day",
 lambda: lang_bg(None, False) + nha_tranh(480, 560, 1.0) + figure(520, 700, 1.0, "chidau", "angry", "stand", arms=[(30, 40, 170, 50, "fist"), (40, 40, 150, 70, "fist")])
         + lib.g(figure(0, 0, 0.9, "caile", "fear", "stand", flip=True), f"translate({760+tt()*8:.0f},560) rotate({min(70, 15 + tt()*22):.0f})")),
(116, 116, "Trung", "Người nhà lý trưởng xông vào, bị chị Dậu túm tóc lẳng ngã nhào ra thềm", "day",
 lambda: lang_bg(None, False) + nha_tranh(480, 560, 1.0) + figure(560, 700, 1.0, "chidau", "angry", "stand", arms=[(30, 40, 160, 20, "fist")])
         + lib.g(figure(0, 0, 0.85, "nguoinha", "shock", "stand", flip=True), f"translate(820,600) rotate({min(72, 15 + tt()*28):.0f})") + lib.g(figure(0, 0, 0.7, "caile", "fear", "stand", flip=True), "translate(1120,580) rotate(70)")),
(117, 118, "Trung", "Trong lều: anh Dậu gượng ngồi mép chõng can vợ; chị Dậu đứng thẳng: 'thà ngồi tù'", "day",
 lambda: trong_nha_tranh("day", bep_=False) + chong(420, 690, 380) + figure(380, 690, 0.9, "anhdau", "fear", "sit_bench", arms=[(30, 40, 150, 50, "open")])
         + figure(760, 700, 1.0, "chidau", "stern", "stand", flip=True) + label(640, 110, "thà ngồi tù…", 26)),
# 14 Bình phẩm 3
(119, 120, "Trung", "Người dẫn chuyện; ba bậc thang xưng hô: cháu–ông, tôi–ông, bà–mày", "day",
 lambda: sky_v() + ground(600) + "".join(lib.rect(520 + i * 200, 520 - i * 120, 200, 40 + i * 120, "#8A6A3A", 4) + label(620 + i * 200, 490 - i * 120, t, 20) for i, t in enumerate(["cháu – ông", "tôi – ông", "bà – mày"]))),
(121, 121, "Trung", "Người dẫn chuyện; chị Dậu từ cúi đầu đến đứng thẳng (hai dáng cạnh nhau)", "day",
 lambda: sky_v() + ground(600) + figure(700, 700, 0.9, "chidau", "sad", "stand", nod=20, op=0.6) + figure(940, 700, 1.0, "chidau", "stern", "stand")),
(122, 123, "Trung", "Người dẫn chuyện; bát cháo chưa kịp húp và người chồng nằm ngất", "day",
 lambda: trong_nha_tranh("day", bep_=False) + anh_dau_nam(760, 620, 0.7) + bat(1000, 704, 1.4, "com")),
(124, 125, "Trung", "Người dẫn chuyện; con nước dâng tràn qua bờ đất: tức nước vỡ bờ", "dusk",
 lambda: sky_v("dusk") + ground(520, tod="dusk") + lib.poly([(460, 420 - tt() * 8), (1280, 420 - tt() * 8), (1280, 720), (460, 720)], "#5A7A8A") + lib.poly([(700, 380), (860, 380), (900, 720), (660, 720)], "#7A5A3A")
         + lib.poly([(760, 380), (800, 380), (840, 720), (720, 720)], "#5A7A8A", ) + label(860, 120, "tức nước vỡ bờ", 30)),
# 15 Lên huyện
(126, 127, "Trung", "Đường lên huyện: chị Dậu bị trói hai tay đi giữa hai lính lệ, nhịn đói; bóng chồng con trong ý nghĩ", "day",
 lambda: sky_v("dusk") + ground(520, tod="dusk") + road("dusk") + figure(380 + tt() * 20, 700, 0.85, "caile", "stern", "stand", arms=[(30, 40, 60, 60, "cane")])
         + figure(560 + tt() * 20, 700, 0.95, "chidau", "tired", "stand", arms=[(30, 40, 50, 150, "fist"), (40, 40, 40, 150, "fist")]) + figure(740 + tt() * 20, 700, 0.85, "caile", "stern", "stand")
         + bubble(1020, 200, 380, 180, figure(920, 270, 0.22, "anhdau", "tired", "stand") + figure(990, 270, 0.15, "caity", "sad", "stand") + figure(1050, 270, 0.14, "thangdan", "sad", "stand") + noi(1130, 270, 0.4))),
(128, 128, "Trung", "Công đường huyện: quan tri phủ Tư Ân ngồi xếp bằng trên sập sau án thư, mắt ti hí", "day",
 lambda: cong_duong() + sap_gu(640, 520, 360) + figure(640, 446, 0.85, "quanphu", "sly", "sit_cross") + lib.rect(440, 420, 400, 110, "#8A1E1A", 4) + lib.rect(440, 420, 400, 16, "#C8A040", 0)
         + figure(220, 700, 0.85, "caile", "stern", "stand", arms=[(30, 40, 60, 60, "cane")]) + figure(1060, 700, 0.85, "caile", "stern", "stand", flip=True, arms=[(30, 40, 60, 60, "cane")])),
(129, 129, "Trung", "Quan phủ đứng dậy rời án thư, bước lại gần chị Dậu đang bị trói, cười đểu (không tả gì thêm)", "day",
 lambda: cong_duong() + lib.rect(600, 420, 400, 110, "#8A1E1A", 4) + figure(420, 710, 0.95, "chidau", "fear", "stand", arms=[(30, 40, 40, 150, "fist"), (40, 40, 30, 150, "fist")])
         + figure(720 - tt() * 12, 700, 0.95, "quanphu", "sly", "stand", flip=True, arms=[(30, 40, 120, 60, "open")])),
(130, 130, "Trung", "Chị Dậu vùng ra, lùi lại, mắt rực lửa; quan phủ chới với", "day",
 lambda: cong_duong() + lib.rect(600, 420, 400, 110, "#8A1E1A", 4) + figure(300 - tt() * 10, 710, 0.95, "chidau", "angry", "stand", arms=[(30, 40, 120, 40, "fist")])
         + lib.g(figure(0, 0, 0.95, "quanphu", "shock", "stand", flip=True), "translate(700,700) rotate(8)")),
(131, 132, "Trung", "Chị Dậu đứng thẳng giữa huyện đường, tay vừa bị trói; cai lệ đứng góc liếc nhìn", "day",
 lambda: cong_duong() + lib.rect(600, 420, 400, 110, "#8A1E1A", 4) + figure(560, 710, 1.0, "chidau", "stern", "stand") + figure(1080, 700, 0.8, "caile", "fear", "stand", flip=True)),
(133, 133, "Cận", "Cận mặt chị Dậu kiên quyết: không bán mình", "day",
 lambda: cong_duong() + figure(560, 900, 1.3, "chidau", "stern", "bust") + label(1000, 300, "không bán mình", 28)),
(134, 135, "Trung", "Chị Dậu đi về lều; trong lều nồi niêu trống rỗng, chum gạo cạn", "dusk",
 lambda: trong_nha_tranh("dusk", bep_=False) + SH([(600, 700), (590, 650), (650, 640), (660, 700)], "#5A4A3A", 3) + lib.ell(625, 646, 30, 8, "#1A1410", 2)
         + figure(840, 700, 1.0, "chidau", "tired", "stand", flip=True) + label(640, 100, "không có lấy một hạt gạo", 24)),
# 16 Bình phẩm 4
(136, 137, "Trung", "Người dẫn chuyện; chiếc thang quyền lực: cai lệ, lý trưởng, chánh tổng, quan phủ", "day",
 lambda: sky_v("dusk") + ground(640, tod="dusk") + thang(780, 620, [("caile", "cai lệ"), ("lytruong", "lý trưởng"), ("pholy", "chánh tổng"), ("quanphu", "quan phủ")])),
(138, 139, "Trung", "Người dẫn chuyện; bậc dưới ăn tiền, ăn gạo: cai lệ, lý trưởng ôm tiền gạo", "day",
 lambda: sky_v("dusk") + ground(640, tod="dusk") + thang(780, 620, [("caile", "ăn tiền"), ("lytruong", "ăn gạo"), ("pholy", ""), ("quanphu", "")], hi=None) + coins(560, 600, 6)),
(140, 140, "Trung", "Người dẫn chuyện; bậc trên cùng: quan phủ — ăn cả nhân phẩm", "day",
 lambda: sky_v("dusk") + ground(640, tod="dusk") + thang(780, 620, [("caile", ""), ("lytruong", ""), ("pholy", ""), ("quanphu", "ăn cả nhân phẩm")], hi=3)),
(141, 141, "Trung", "Người dẫn chuyện; chị Dậu đứng dưới chân thang, vai đỡ cả chiếc thang", "dusk",
 lambda: sky_v("dusk") + ground(700, tod="dusk") + thang(800, 520, [("caile", ""), ("lytruong", ""), ("pholy", ""), ("quanphu", "")]) + figure(860, 700, 0.6, "chidau", "tired", "stand", arms=[(30, 40, 60, -10, "fist"), (40, 40, 50, -10, "fist")])),
# 17 Đi ở vú
(142, 142, "Trung", "Chị Dậu nhận lời đi ở vú: bà mối dẫn, cổng dinh thự quan cụ trên tỉnh", "day",
 lambda: sky_v() + nha_ngoi(900, 560, 1.0) + cong_gach(560, 620, 1.0) + san_gach(620) + figure(380, 700, 0.95, "chidau", "worry", "stand") + figure(560, 700, 0.85, "balao", "calm", "stand", flip=True, arms=[(30, 40, 120, 40, "point")])
         + label(900, 140, "dinh quan cụ trên tỉnh", 22)),
(143, 143, "Trung", "Trong lều: chị Dậu trao cái Tỉu cho anh Dậu ngồi mép chõng", "day",
 lambda: trong_nha_tranh("day", bep_=False) + chong(440, 690, 380) + figure(420, 690, 0.9, "anhdau", "sad", "sit_bench", arms=[(30, 40, 130, 60, "baby")])
         + figure(720, 700, 1.0, "chidau", "cry", "stand", flip=True, arms=[(30, 40, 130, 60, "open")])),
(144, 145, "Trung", "Ẩn dụ: bầu sữa của người mẹ đặt trên đĩa cân bên cạnh cái Tý và ổ chó con, đối trọng là đồng bạc", "day",
 lambda: sky_v() + ground(600) + ST([(640, 600), (640, 360)], 10, "#6A5A3A") + ST([(380, 360), (900, 360)], 8, "#6A5A3A") + figure(380, 360, 0.35, "caity", "sad", "stand")
         + ro_cho(470, 360, 0.5) + bat(560, 360, 0.7, "com") + coins(860, 352, 8) + label(640, 150, "sữa mẹ · con · ổ chó · đều thành hàng", 22)),
(146, 146, "Trung", "Chị Dậu bước đi trên đường làng, ngoảnh lại túp lều: anh Dậu ngồi cửa bế cái Tỉu, thằng Dần đứng", "dusk",
 lambda: lang_bg("dusk", False) + nha_tranh(320, 560, 0.85, tod="dusk") + figure(260, 700, 0.6, "anhdau", "sad", "sit_cross", arms=[(30, 40, 110, 60, "baby")]) + figure(380, 700, 0.5, "thangdan", "cry", "stand")
         + road("dusk") + figure(880 + tt() * 10, 700, 0.95, "chidau", "cry", "stand", flip=True)),
(147, 147, "Trung", "Gian trong dinh quan cụ: chị Dậu ngồi mép giường bế đứa bé nhà giàu cho bú; mâm cơm no đủ bên cạnh", "day",
 lambda: trong_nha_giau("day", "cuco") + sap_gu(600, 640, 400) + figure(580, 640, 0.95, "chidau", "sad", "sit_bench", arms=[(30, 40, 110, 70, "baby")]) + bat(820, 560, 0.8, "com")),
(148, 148, "Trung", "Đêm trong buồng nhà quan: chị Dậu nằm trằn trọc; bong bóng ý nghĩ: cái Tỉu khóc, anh Dậu ốm, thằng Dần, cái Tý", "night",
 lambda: buong_ngu("night", True) + figure(520, 450, 0.8, "chidau", "worry", "lie") + bubble(960, 200, 420, 200, noi(820, 270, 0.5, True) + figure(900, 280, 0.18, "anhdau", "tired", "stand") + figure(980, 280, 0.14, "thangdan", "sad", "stand") + figure(1060, 280, 0.16, "caity", "sad", "stand"))),
(149, 150, "Trung", "Ngọn đèn trong buồng còn sáng; một bóng đen thấp thoáng sau rèm cửa", "night",
 lambda: buong_ngu("night", True) + figure(520, 450, 0.8, "chidau", "calm", "lie") + g(figure(1110, 700, 0.95, "cuco", "sly", "stand", flip=True), "", 0.35)),
# 18 Đêm tắt đèn
(151, 151, "Trung", "Gian giữa dinh: cụ cố ngoài tám mươi, râu tóc bạc phơ, ngồi sập đạo mạo; người nhà khúm núm", "day",
 lambda: trong_nha_giau("day", "cuco") + sap_gu(640, 640, 440) + figure(640, 566, 0.95, "cuco", "calm", "sit_cross") + figure(300, 700, 0.85, "danba", "fear", "kneel2", flip=False, nod=16)
         + figure(980, 700, 0.85, "danong", "fear", "stand", flip=True, nod=16) + label(640, 250, "cụ cố · ngoài tám mươi tuổi", 22)),
(152, 152, "Trung", "Đêm, dinh thự tắt đèn từng ngọn; cửa buồng chị Dậu hé, bóng ông lão mò vào (không tả gì thêm)", "night",
 lambda: buong_ngu("night", False) + figure(520, 450, 0.8, "chidau", "closed", "lie") + lib.rect(1060, 160, 100, 400, "#0E0A08", 0) + figure(1100 - tt() * 10, 700, 0.95, "cuco", "sly", "stand", flip=True, op=0.75)),
(153, 153, "Trung", "Chị Dậu vùng dậy, giằng ra, xô cửa chạy thẳng ra ngoài", "night",
 lambda: buong_ngu("night", False) + lib.g(figure(0, 0, 0.9, "cuco", "shock", "stand"), "translate(420,700) rotate(-10)") + figure(820 + tt() * 60, 700, 0.95, "chidau", "fear", "stand", arms=[(30, 40, 140, 40, "open")])
         + lib.poly([(1060, 160), (1160, 160), (1220, 140), (1220, 580), (1160, 560)], "#5A3A24")),
(154, 154, "Toàn", "Ngoài cổng dinh: trời tối đen như mực; chị Dậu chạy vào màn đêm", "night",
 lambda: sky_v("night") + ground(560, tod="night") + nha_ngoi(320, 560, 0.8, "night") + cong_gach(700, 600, 0.9) + figure(900 + tt() * 40, 700, 0.95, "chidau", "fear", "stand", arms=[(30, 40, 100, 60, "open")])
         + mat_den(op=min(0.7, 0.2 + tt() * 0.08)) + label(640, 80, "trời tối đen như mực, như cái tiền đồ của chị", 22)),
(155, 156, "Trung", "Ngọn đèn dầu trong dinh tắt phụt, khói bay; nhãn 'Tắt đèn'", "night",
 lambda: buong_ngu("night", False) + den_dau(640, 520, 2.2, tt() < 2.5) + ST([(640, 330), (650 + 10 * math.sin(tt() * 2), 260), (630, 200)], 3, "#B8B4AC", 0.6 if tt() >= 2.5 else 0) + label(640, 100, "TẮT ĐÈN", 40)),
(157, 158, "Toàn", "Màn đêm đen đặc; bóng người đàn bà nhỏ dần trên con đường tối", "night",
 lambda: sky_v("night") + ground(520, tod="night") + road("night") + mat_den(op=0.4) + g(figure(640, 600 - tt() * 6, 0.6 - tt() * 0.03, "chidau", "fear", "stand"), "", max(0.35, 1 - tt() * 0.08)) + glow(640, 480, 160, "#6A7A9A", 0.15)),
# 19 Bình phẩm 5
(159, 161, "Trung", "Người dẫn chuyện; hàng đèn dầu, từng ngọn tắt dần", "night",
 lambda: lib.rect(0, 0, 1280, 720, "#1A1612") + hang_den(560, 520, 5, set(range(min(4, int(tt() * 0.8)))))),
(162, 162, "Trung", "Người dẫn chuyện; ngọn đèn 'gia đình' tắt; cái Tý mờ đi trong sân gạch", "night",
 lambda: lib.rect(0, 0, 1280, 720, "#1A1612") + hang_den(560, 520, 5, {0}, ["gia đình", "công lý", "bình yên", "", ""]) + g(figure(560, 700, 0.45, "caity", "sad", "stand"), "", 0.5)),
(163, 163, "Trung", "Người dẫn chuyện; ngọn đèn 'công lý' tắt; cuốn sổ sưu", "night",
 lambda: lib.rect(0, 0, 1280, 720, "#1A1612") + hang_den(560, 520, 5, {0, 1}, ["gia đình", "công lý", "bình yên", "", ""]) + so_lon(710, 660, 0.3, True)),
(164, 164, "Trung", "Người dẫn chuyện; ngọn đèn 'bình yên' tắt; cánh cửa buồng nhà cụ cố", "night",
 lambda: lib.rect(0, 0, 1280, 720, "#1A1612") + hang_den(560, 520, 5, {0, 1, 2}, ["gia đình", "công lý", "bình yên", "", ""]) + lib.rect(830, 560, 60, 110, "#5A3A24", 2)),
(165, 167, "Trung", "Người dẫn chuyện; một đốm lửa nhỏ vẫn cháy trong tay chị Dậu: phẩm giá", "night",
 lambda: lib.rect(0, 0, 1280, 720, "#141210") + figure(860, 700, 1.0, "chidau", "stern", "stand", arms=[(30, 40, 120, 60, "open")]) + den_dau(1000, 470, 0.9, True) + glow(1000, 420, 300, "#FFC870", 0.35)
         + label(860, 120, "phẩm giá · ngọn đèn chưa bao giờ tắt", 22)),
# 20 Bình phẩm 6
(168, 168, "Trung", "Người dẫn chuyện; ba đứa trẻ: cái Tý, thằng Dần, cái Tỉu trong nôi", "day",
 lambda: trong_nha_tranh("day", bep_=False) + figure(620, 700, 0.7, "caity", "sad", "stand") + figure(780, 700, 0.6, "thangdan", "worry", "stand") + noi(980, 560, 1.0)),
(169, 169, "Trung", "Người dẫn chuyện; cái Tý cầm chổi quét sân gạch nhà Nghị Quế, làm con ở", "day",
 lambda: sky_v() + nha_ngoi(900, 560, 0.9) + san_gach(560) + figure(760, 700, 0.75, "caity", "tired", "stand", arms=[(30, 40, 60, 60, "broom")])),
(170, 170, "Trung", "Người dẫn chuyện; thằng Dần ngồi xổm gặm củ khoai, mắt nhìn nồi trống", "day",
 lambda: trong_nha_tranh("day", bep_=False) + figure(800, 700, 0.7, "thangdan", "worry", "squat", arms=[(30, 40, 100, 50, "fist")]) + SH([(980, 700), (970, 650), (1030, 640), (1040, 700)], "#5A4A3A", 3)),
(171, 171, "Trung", "Người dẫn chuyện; cái Tỉu khóc trong nôi, không có mẹ", "day",
 lambda: trong_nha_tranh("day", bep_=False) + noi(860, 560, 1.4, cry=True)),
(172, 173, "Trung", "Người dẫn chuyện; ba đứa trẻ đứng trước cuốn sổ sưu khổng lồ", "dusk",
 lambda: sky_v("dusk") + ground(600, tod="dusk") + so_lon(880, 330, 0.8) + figure(640, 700, 0.6, "caity", "sad", "stand") + figure(740, 700, 0.5, "thangdan", "sad", "stand")),
(174, 175, "Trung", "Người dẫn chuyện; cái Tý tự lau nước mắt; nôi trống đung đưa", "day",
 lambda: trong_nha_tranh("day", bep_=False) + figure(720, 700, 0.75, "caity", "sad", "stand", arms=[(30, 40, 40, -10, "fist")]) + noi(980, 560, 1.0)),
# 21 Bình phẩm 7
(176, 177, "Trung", "Người dẫn chuyện; một ngọn đèn giữa nhiều bóng người", "night",
 lambda: lib.rect(0, 0, 1280, 720, "#1A1612") + den_dau(860, 520, 1.6, True) + glow(860, 440, 300, "#FFC870", 0.35)),
(178, 179, "Trung", "Người dẫn chuyện; năm nhân vật quanh ngọn đèn: cai lệ, lý trưởng, ông bà Nghị, quan phủ, cụ cố — mỗi người thổi một hơi", "night",
 lambda: lib.rect(0, 0, 1280, 720, "#1A1612") + den_dau(860, 520, 1.2, tt() < 4) + "".join(figure(x, 700, 0.55, w, "sly", "stand", flip=x > 860) for x, w in [(520, "caile"), (630, "lytruong"), (740, "nghique"), (980, "banghi"), (1090, "quanphu"), (1200, "cuco")])),
(180, 181, "Trung", "Người dẫn chuyện; trang sách cuối khép lại trong bóng tối", "night",
 lambda: lib.rect(0, 0, 1280, 720, "#0E0C0A") + book(860, 440, 1.8, tt() < 3) + label(860, 160, "chừng nào trật tự ấy còn, đêm ấy vẫn còn", 22)),
# 22 Bình phẩm 8
(182, 183, "Trung", "Người dẫn chuyện; chị Dậu đứng giữa sân lưng thẳng, tay bế con", "day",
 lambda: lang_bg() + figure(820, 700, 1.0, "chidau", "calm", "stand", arms=[(30, 40, 110, 70, "baby")])),
(184, 185, "Trung", "Người dẫn chuyện; chị Dậu quỳ van xin rồi đứng lên: giới hạn là thân thể và phẩm giá", "day",
 lambda: lang_bg() + figure(680, 700, 0.9, "chidau", "sad", "kneel2", op=0.6) + figure(940, 700, 1.0, "chidau", "stern", "stand")),
(186, 187, "Trung", "Người dẫn chuyện; chị Dậu đứng thẳng, ba bóng kẻ quyền thế lùi lại", "dusk",
 lambda: sky_v("dusk") + ground(600, tod="dusk") + figure(760, 700, 1.0, "chidau", "angry", "stand") + "".join(g(figure(x, 700, 0.7, w, "fear", "stand", flip=True), "", 0.55) for x, w in [(980, "caile"), (1090, "quanphu"), (1200, "cuco")])),
# 23 Bình phẩm 9
(188, 189, "Trung", "Người dẫn chuyện; vợ chồng Nghị Quế béo tốt ngồi sập, ông Nghị khoa tay giảng đạo lý", "day",
 lambda: trong_nha_giau("day", "nghi") + sap_gu(840, 640, 460) + figure(760, 566, 0.85, "nghique", "talk", "sit_cross", arms=[(30, 40, 120, 20, "open")]) + figure(940, 566, 0.8, "banghi", "smile", "sit_bench", flip=True)),
(190, 191, "Trung", "Người dẫn chuyện; ông bà Nghị ngồi chiếu trên; chị Dậu cúi chào dưới thềm", "day",
 lambda: sky_v() + nha_ngoi(860, 560, 0.9) + san_gach(560) + figure(800, 560, 0.7, "nghique", "smile", "stand", flip=True) + figure(920, 560, 0.7, "banghi", "smile", "stand", flip=True)
         + figure(560, 700, 0.95, "chidau", "sad", "stand", nod=22)),
(192, 193, "Trung", "Người dẫn chuyện; tờ báo cuối thập niên ba mươi với dòng tít về sưu thuế", "day",
 lambda: sky_v() + ground(600) + lib.rect(600, 150, 440, 360, "#E8E2D2", 4) + text(820, 210, "SƯU THUẾ · CƯỜNG HÀO", 24, INK, bold=True) + "".join(ST([(630, 250 + i * 24), (1010, 250 + i * 24)], 2, None, 0.4) for i in range(10))),
# 24 Bình phẩm 10
(194, 196, "Trung", "Người dẫn chuyện; sổ tay ghi chép như phóng viên: giá suất sưu, văn tự, phiên thúc sưu", "day",
 lambda: interior("day") + lib.rect(560, 480, 520, 26, "#5A3E26", 4) + lib.rect(640, 330, 300, 150, "#F2ECDC", 3) + text(790, 370, "suất sưu · văn tự · thúc sưu", 16, INK, bold=True)
         + "".join(ST([(660, 400 + i * 20), (920, 400 + i * 20)], 2, None, 0.4) for i in range(4))),
(197, 198, "Trung", "Người dẫn chuyện; ba hình ảnh: bát cháo, cái nón rách, ngọn đèn tắt", "night",
 lambda: lib.rect(0, 0, 1280, 720, "#2A2018") + bat(620, 470, 1.6, "com") + M._prop("non_rach", 820, 440, 0, 0)[0] + den_dau(1020, 480, 1.4, tt() < 3)),
# 25 Kết
(199, 199, "Trung", "Người dẫn chuyện; chị Dậu gánh gia đình: đòn gánh trên vai, hai đầu là chồng con", "day",
 lambda: lang_bg() + figure(820, 700, 1.0, "chidau", "stern", "stand") + ganh_khoai(820, 700, 1.0)),
(200, 201, "Trung", "Người dẫn chuyện; đình làng im tiếng trống, cái trống phủ bụi; nhãn câu hỏi", "dawn",
 lambda: sky_v("dawn") + ground(560, tod="dawn") + dinh(860, 560, 0.7, "dawn") + trong(1100, 640, 0.7, False) + label(860, 100, "một con người đáng giá bao nhiêu?", 24)),
(202, 202, "Trung", "Người dẫn chuyện; chị Dậu đứng thẳng ở bờ ruộng lúc bình minh", "dawn",
 lambda: sky_v("dawn") + ground(560, tod="dawn") + tre(1150, 560, 300, tod="dawn") + figure(820, 700, 1.0, "chidau", "calm", "stand", nod=-4)),
(203, 205, "Trung", "Người dẫn chuyện chào; làng quê bình minh; chữ Hẹn gặp lại", "dawn",
 lambda: sky_v("dawn") + ground(560, tod="dawn") + tre(1150, 560, 300, tod="dawn") + nha_tranh(900, 560, 0.7, tod="dawn") + (label(840, 120, "Hẹn gặp lại!", 44) if tt() > 4 else label(840, 120, "Bình phẩm văn học", 32))),
]

for a, b, sz, desc, tod, f in PLAN:
    TOD_MAP[a] = tod
    S[a] = f

if __name__ == "__main__":
    cur = 1
    for a, b, *_ in PLAN:
        assert a == cur, (a, cur); cur = b + 1
    assert cur == 206, cur
    out = ["# (câu_đầu, câu_cuối, cỡ, hình ảnh, chuyển động, máy quay, âm thanh) — sinh từ scenes_a.PLAN, khớp từng câu lời dẫn",
           "# Không tả trực diện bạo lực hay việc kẻ quyền thế giở trò; chỉ gợi bằng bóng, cửa, đèn.", "SHOTS = ["]
    for a, b, sz, desc, tod, f in PLAN:
        out.append(f"({a},{b},{sz!r},{desc!r},'',{'Cố định'!r},''),")
    out.append("]"); open("shots.py", "w").write("\n".join(out) + "\n"); print(len(PLAN), "cảnh")
