"""Nhân vật kiểu tranh minh họa cổ điển giữa thế kỷ 20 (FIG=minhhoa).
Dáng thon dài, mặt nghiêng, viền mực bút lông, màu phẳng in lệch khỏi nét viền, má hồng.
Giữ nguyên chữ ký hàm của lib.face / lib.figure / lib.arm để mọi cảnh cũ dùng được ngay."""
import math
import lib

OFF = (6, 4)          # độ lệch màu so với nét viền (in lệch)
CHEEK = "#E27A66"
CUFF = "#F2ECDD"

def smooth(pts, closed=True, k=0.5):
    """Đường cong Catmull-Rom qua các điểm → path SVG cubic."""
    n = len(pts)
    if n < 3: return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    P = (lambda i: pts[i % n]) if closed else (lambda i: pts[max(0, min(n - 1, i))])
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for i in range(n if closed else n - 1):
        p0, p1, p2, p3 = P(i - 1), P(i), P(i + 1), P(i + 2)
        c1 = (p1[0] + (p2[0] - p0[0]) * k / 3, p1[1] + (p2[1] - p0[1]) * k / 3)
        c2 = (p2[0] - (p3[0] - p1[0]) * k / 3, p2[1] - (p3[1] - p1[1]) * k / 3)
        d += f" C{c1[0]:.1f} {c1[1]:.1f},{c2[0]:.1f} {c2[1]:.1f},{p2[0]:.1f} {p2[1]:.1f}"
    return d + (" Z" if closed else "")

def ink(d, w=6, op=1):
    """Nét bút lông: một nét chính + một nét mảnh lệch nhẹ cho cảm giác đậm nhạt."""
    return (f'<path d="{d}" fill="none" stroke="{lib.INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" opacity="{op}"/>'
            f'<path d="{d}" fill="none" stroke="{lib.INK}" stroke-width="{w*0.45:.1f}" transform="translate(1.6,1.2)" stroke-linecap="round" opacity="{0.55*op}"/>')

def shape(pts, fill, w=6, closed=True, off=True, op=1):
    d = smooth(pts, closed)
    ox, oy = OFF if off else (0, 0)
    f = f'<path d="{d}" fill="{fill}" transform="translate({ox},{oy})" opacity="{op}"/>' if fill != "none" else ""
    return f + (ink(d, w, op) if w else "")

def blob(pts, fill, op=1):
    return f'<path d="{smooth(pts)}" fill="{fill}" opacity="{op}"/>'

def stroke(pts, w=5, col=None, op=1):
    col = col or lib.INK
    return f'<path d="{smooth(pts, False)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>'

def _var(who):
    return sum(map(ord, who)) % 4

# ---------------------------------------------------------------- MẶT (nhìn sang trái)
HEAD = [(104, -70), (100, 30), (66, 104), (16, 150), (-30, 150), (-52, 130), (-58, 108), (-66, 92), (-70, 70),
        (-78, 40), (-80, 0), (-78, -34), (-70, -100), (-30, -142), (40, -148), (90, -118)]

# Hình tượng từng nhân vật theo mô tả trong tác phẩm: kiểu mũi, khuôn mặt, vóc người (độ rộng thân)
MH = {
    # Dâu Đêm Đoạt Mệnh — hình tượng theo tiểu thuyết
    "reiko":    dict(nose="nho", shape="oval", build="slender", h=1.06, outfit="pantsuit", coat="#2A2E3C", inner="#ECE6DA", pants="#20222C", hair="long_straight"),
    "reiko17":  dict(nose="nho", shape="tron", build="slender", h=0.93, outfit="sailor", coat="#F2EEE6", skirt="#1E2A4A", hair="ponytail"),
    "kikuta":   dict(tiec="#2E4A7A", nose="thang", shape="vuong", build="broad", h=1.1, outfit="suit", coat="#4A5262", pants="#2E3440", hair="crew"),
    "ishikura": dict(tiec="#4A5A3A", nose="tron", shape="tron", build="stocky", h=0.93, outfit="cardigan", coat="#7A6448", inner="#DCD6C8", pants="#4A4038", hair="thinning", stoop=4),
    "yuda":     dict(tiec="#B8642A", nose="hech", shape="tron", build="average", h=0.98, outfit="blouson", coat="#3A5C7E", inner="#E8E6E0", pants="#2A2C34", hair="spiky", loose_tie=True),
    "otsuka":   dict(tiec="#2A6A6A", nose="nho", shape="oval", build="slim", h=1.0, outfit="suit", coat="#2E3C5A", pants="#232A3C", hair="sidepart"),
    "ioka":     dict(nose="tron", shape="dai", build="thin", h=0.9, outfit="suit", coat="#8A7440", pants="#3A3226", checked="#4A3A1E", tiec="#D8B030", hair="slick"),
    "gantetsu": dict(nose="to", shape="vuong", build="fat", h=0.97, outfit="trench", coat="#6E5E44", inner="#9A8A6E", pants="#3A3428", hair="receding"),
    "kitami":   dict(tiec="#6A7080", nose="thang", shape="dai", build="slender", h=1.08, outfit="suit", coat="#1A1E2A", pants="#14161E", hair="slick"),
    "kokuoku":  dict(nose="tron", shape="tron", build="thin", h=0.92, outfit="labcoat", coat="#EEEAE0", pants="#4A4A50", hair="bald_side", stoop=8),
    # Invisible Rain — hình tượng theo tiểu thuyết
    "makita":   dict(nose="thang", shape="oval", build="slim", h=1.08, outfit="suit", coat="#1C1C24", pants="#14141A", tiec="#6A1E2A", hair="slick"),        # thủ lĩnh Ishido: cao, điềm tĩnh, lịch lãm
    "kawakami": dict(nose="to", shape="vuong", build="broad", h=1.02, outfit="blouson", coat="#2A2420", inner="#3A3A40", pants="#1E1C1A", hair="crew"),     # thuộc hạ tham vọng: vạm vỡ, áo da
    "kento":    dict(nose="nho", shape="dai", build="thin", h=0.98, outfit="blouson", coat="#5A606A", inner="#D8D4CC", pants="#2E3038", hair="sidepart"),   # thanh niên gầy, mệt mỏi, ôm hận
    "ito":      dict(nose="nho", shape="dai", build="thin", h=1.0, outfit="shirt", coat="#1A1A20", pants="#141418", hair="slick"),                     # sát thủ: gầy, mắt sắc, áo đen
    "kobayashi":dict(nose="hech", shape="tron", build="average", h=0.96, outfit="shirt", coat="#B8862A", pants="#2A2622", hair="slick"),                 # đàn em Lục Long, áo hoa sặc sỡ
    "fujimoto": dict(nose="tron", shape="vuong", build="stocky", h=0.95, outfit="suit", coat="#4A4A54", pants="#2E2E36", tiec="#C8A040", hair="bald_side"), # thủ lĩnh lớn tuổi
    "chie":     dict(nose="nho", shape="oval", build="slender", h=0.95, outfit="blouse", coat="#C8D0DC", skirt="#4A5266", hair="long_straight"),         # em gái Kento (hồi tưởng)
    "atsushi":  dict(nose="tron", shape="dai", build="slim", h=0.97, outfit="cardigan", coat="#6A5E50", inner="#D8D2C4", pants="#3A342E", hair="thinning", stoop=5, notie=True),
    "imaizumi": dict(tiec="#5A3A5A", nose="thang", shape="oval", build="average", h=1.0, outfit="suit", coat="#3A4050", pants="#262A34", hair="sidepart"),                # cấp trên trực tiếp của Reiko
    "sata":     dict(build="average", h=0.96, outfit="uniform", coat="#2A3A5E", skirt="#1E2A4A"),
    "yukari":   dict(nose="nho", build="slender", h=0.97, outfit="blouse", coat="#6A6A72", skirt="#3A3A40", hair="bob"),
    "bannu":    dict(nose="hech", build="average", h=0.95, outfit="blouse", coat="#E08AA0", skirt="#4A3A5A", hair="short_fem"),
    # Lão Hạc (Nam Cao, 1943) — làng Vũ Đại, nông thôn Bắc Bộ trước Cách mạng
    "lao":      dict(cheek="gaunt", nose="to", shape="dai", build="thin", h=0.9, outfit="aocanh", coat="#7A5A3E", pants="#5E4A38", hair="khan_brown", stoop=12, barefoot=True, skin_leg="#C99868", patch="#8E7050"),
    "giao":     dict(nose="thang", shape="dai", build="slim", h=1.0, outfit="shirt", coat="#E2DCCC", pants="#3A3A44", hair="receding", stoop=4),   # trí thức nghèo trung niên: trán hói, tóc điểm bạc, ria, nếp nhăn
    "bagiao":   dict(nose="nho", shape="tron", build="slender", h=0.93, outfit="aocanh", coat="#6E5640", skirt="#22201E", hair="moqua", longskirt=True, barefoot=True, skin_leg="#D8AA7E"),
    "binhtu":   dict(nose="hech", shape="vuong", build="stocky", h=0.96, outfit="aocanh", coat="#2A2622", pants="#26221E", hair="khanxep", barefoot=True, skin_leg="#B8865A"),
    "conlh":    dict(nose="thang", shape="oval", build="slim", h=1.03, outfit="aocanh", coat="#8A6A48", pants="#4E4034", hair="crew", barefoot=True, skin_leg="#C99868"),
    "cogai":    dict(cheek="hong", nose="nho", shape="oval", build="slender", h=0.95, outfit="aocanh", coat="#B06A4A", skirt="#1E1C1A", hair="long_low", longskirt=True, barefoot=True, skin_leg="#E2B48A"),
    "muc":      dict(nose="to", shape="vuong", build="broad", h=1.0, outfit="aocanh", coat="#4E5A4A", pants="#3A3A34", hair="khan_brown", barefoot=True, skin_leg="#B8865A"),
    "xien":     dict(nose="hech", shape="dai", build="thin", h=1.04, outfit="aocanh", coat="#5A4A5A", pants="#34303A", hair="spiky", barefoot=True, skin_leg="#C49264"),
    # Tắt đèn (Ngô Tất Tố) — làng Đông Xá mùa sưu
    "chidau":   dict(nose="nho", shape="oval", build="slender", h=0.97, outfit="aocanh", coat="#6E4A34", skirt="#1E1C1A", hair="moqua", longskirt=True, barefoot=True, skin_leg="#D8A878", patch="#86604A"),
    "anhdau":   dict(cheek="gaunt", nose="thang", shape="dai", build="thin", h=1.0, outfit="aocanh", coat="#5E5244", pants="#4A4034", hair="crew", stoop=10, barefoot=True, skin_leg="#C49266", patch="#7A6A56"),
    "caity":    dict(cheek="gaunt", nose="nho", shape="tron", build="thin", h=0.6, outfit="aocanh", coat="#8A6A50", skirt="#2A2622", hair="bob", barefoot=True, skin_leg="#DCAC80"),
    "thangdan": dict(cheek="gaunt", nose="nho", shape="tron", build="thin", h=0.5, outfit="aocanh", coat="#7A6A54", pants="#5A4A3A", hair="chom", barefoot=True, skin_leg="#D8A87C"),
    "nghique":  dict(cheek="ruddy", nose="to", shape="tron", build="fat", h=0.98, outfit="aodai", coat="#1E1C22", pants="#E8E2D2", hair="khanxep"),
    "banghi":   dict(cheek="ruddy", nose="tron", shape="tron", build="fat", h=0.92, outfit="aodai", coat="#7A3A4A", skirt="#1A1618", hair="khan_brown", longskirt=True),
    "lytruong": dict(cheek="ruddy", nose="hech", shape="vuong", build="average", h=0.98, outfit="aodai", coat="#4A3A26", pants="#E8E2D2", hair="khanxep"),
    "caile":    dict(nose="hech", shape="dai", build="thin", h=0.94, outfit="uniform", coat="#2A3448", pants="#2A3448", hair="nondau"),
    "nguoinha": dict(nose="to", shape="vuong", build="broad", h=1.02, outfit="aocanh", coat="#5A3A2A", pants="#2E2A24", hair="khan_brown", barefoot=True, skin_leg="#B8865A"),
    "quanphu":  dict(cheek="ruddy", nose="to", shape="tron", build="fat", h=1.0, outfit="aodai", coat="#3A2448", pants="#E8E2D2", hair="khanxep"),
    "cuco":     dict(nose="to", shape="dai", build="thin", h=0.92, outfit="aodai", coat="#5A4A3A", pants="#E8E2D2", hair="khanxep", stoop=14),
    "balao":    dict(cheek="gaunt", nose="tron", shape="tron", build="thin", h=0.84, outfit="aocanh", coat="#6A5A4A", skirt="#22201E", hair="moqua", longskirt=True, barefoot=True, skin_leg="#C8A07A", stoop=14),
    "ngotatto": dict(nose="thang", shape="dai", build="slim", h=1.0, outfit="aodai", coat="#2A2626", pants="#E8E2D2", hair="khanxep"),
    # ---- Chiếc lược ngà (Nam Bộ, kháng chiến) ----
    "ongsau":   dict(nose="thang", shape="vuong", build="slim", h=1.03, outfit="aocanh", coat="#26241F", pants="#26241F", hair="crew", barefoot=True, skin_leg="#B8865A", khanran=True),   # áo bà ba đen, khăn rằn, vết thẹo dài má phải
    "ongsau2":  dict(nose="thang", shape="vuong", build="thin", h=1.03, outfit="aocanh", coat="#3E4A34", pants="#26241F", hair="taibeo", barefoot=True, skin_leg="#B8865A", khanran=True),   # ở căn cứ: gầy hơn, mũ tai bèo
    "ongsau_cu": dict(nose="thang", shape="vuong", build="slim", h=1.03, outfit="aocanh", coat="#26241F", pants="#26241F", hair="crew", barefoot=True, skin_leg="#B8865A", khanran=True),   # ông Sáu thời trẻ / trong ảnh: CHƯA có thẹo
    "bacba_tre": dict(nose="to", shape="tron", build="stocky", h=0.97, outfit="aocanh", coat="#5A4A38", pants="#26241F", hair="crew", barefoot=True, skin_leg="#B8865A", khanran=True),
    "bethu":    dict(cheek="hong", nose="nho", shape="tron", build="thin", h=0.6, outfit="aocanh", coat="#D88A5A", pants="#22201E", hair="bob", fempants=True, barefoot=True, skin_leg="#DCA878"),   # 8 tuổi, tóc ngang vai, mắt to, bướng
    "mathu":    dict(nose="nho", shape="oval", build="slender", h=0.96, outfit="aocanh", coat="#4A5A6E", pants="#1E1C1A", hair="long_low", fempants=True, barefoot=True, skin_leg="#D6A47A"),
    "bacba":    dict(nose="to", shape="tron", build="stocky", h=0.97, outfit="aocanh", coat="#5A4A38", pants="#26241F", hair="receding", barefoot=True, skin_leg="#B8865A", khanran=True),   # người kể chuyện: đồng đội lớn tuổi, ria mép
    "bangoai":  dict(cheek="gaunt", nose="tron", shape="tron", build="thin", h=0.84, outfit="aocanh", coat="#2E2A26", pants="#1E1C1A", hair="bun", fempants=True, barefoot=True, skin_leg="#C8A07A", stoop=12),
    "thulon":   dict(cheek="hong", nose="nho", shape="oval", build="slender", h=0.97, outfit="aocanh", coat="#26241F", pants="#1E1C1A", hair="long_straight", fempants=True, barefoot=True, skin_leg="#D2A070", khanran=True),   # cô giao liên: áo bà ba đen, khăn rằn, tóc dài
    # ---- Mắt biếc (làng Đo Đo, Quảng Nam & thành phố, thập niên 60–70) ----
    "ngan_nho":  dict(nose="nho", shape="tron", build="thin", h=0.6, outfit="aocanh", coat="#E8E4D8", pants="#3A4A6A", hair="crew", barefoot=True, skin_leg="#C89A6A"),
    "halan_nho": dict(cheek="hong", nose="nho", shape="oval", build="thin", h=0.58, outfit="aocanh", coat="#E8A8B0", pants="#2A2826", hair="ponytail", fempants=True, barefoot=True, skin_leg="#E0B490"),
    "ngan":      dict(nose="thang", shape="dai", build="slim", h=1.0, coat="#EEEAE0", pants="#3A4A6A", hair="crew"),     # học trò rồi sinh viên: sơ mi trắng, quần xanh
    "ngan_lon":  dict(nose="thang", shape="dai", build="thin", h=1.0, coat="#8A8A80", pants="#3A3A40", hair="crew"),        # thầy giáo làng, gầy, trầm
    "halan":     dict(cheek="hong", nose="nho", shape="oval", build="slender", h=0.95, outfit="aodai", coat="#F6F4EE", pants="#F6F4EE", hair="long_straight", fempants=True),   # nữ sinh áo dài trắng
    "halan_lon": dict(cheek="hong", nose="nho", shape="oval", build="slender", h=0.96, outfit="blouse", coat="#B8404E", skirt="#2A2A36", hair="long_low"),   # Hà Lan ở thành phố
    "dung":      dict(nose="thang", shape="vuong", build="average", h=1.04, coat="#C8743A", pants="#26262E", hair="bob"),    # công tử thành phố, áo sơ mi màu, tóc dài kiểu thập niên 70
    "tralong_nho": dict(cheek="hong", nose="nho", shape="tron", build="thin", h=0.55, outfit="aocanh", coat="#9AB8D8", pants="#2A2826", hair="bob", fempants=True, barefoot=True, skin_leg="#E0B490"),
    "tralong":   dict(cheek="hong", nose="nho", shape="oval", build="slender", h=0.94, outfit="aocanh", coat="#A8C4E0", pants="#2A2826", hair="long_straight", fempants=True, barefoot=True, skin_leg="#DEB28C"),   # giống mẹ, mộc mạc hơn
    "banoi":     dict(cheek="gaunt", nose="tron", shape="tron", build="thin", h=0.84, outfit="aocanh", coat="#6A5444", pants="#1E1C1A", hair="bun", fempants=True, barefoot=True, skin_leg="#C8A07A", stoop=12),   # bà nội Ngạn, nhai trầu
    "cothung":   dict(nose="nho", shape="oval", build="slender", h=0.94, outfit="aodai", coat="#7A5A8A", pants="#F2EEE6", hair="bun", fempants=True),
    "baco":      dict(cheek="ruddy", nose="tron", shape="tron", build="fat", h=0.92, outfit="aodai", coat="#A83A3A", pants="#1A1A1E", hair="bun", fempants=True),   # bà cô giàu có của Hà Lan
    "halan_bau": dict(cheek="hong", nose="nho", shape="oval", build="average", h=0.95, outfit="blouse", coat="#E8D8C0", skirt="#5A5A6A", hair="long_low"),   # Hà Lan mặc áo bầu rộng
    "dung_vo":   dict(nose="thang", shape="vuong", build="average", h=1.04, coat="#F2F0EA", pants="#F2F0EA", hair="bob"),   # Dũng tập võ
    "bichhoang": dict(cheek="hong", nose="nho", shape="oval", build="slender", h=0.95, outfit="blouse", coat="#E8C040", skirt="#3A3A4A", hair="bob"),
    "thayphu":   dict(nose="to", shape="dai", build="thin", h=0.92, coat="#D8D2C0", pants="#3A3A40", hair="receding", stoop=10),
    "onghn":     dict(nose="tron", shape="vuong", build="thin", h=0.94, outfit="aocanh", coat="#8A7A5A", pants="#2A2826", hair="receding", barefoot=True, skin_leg="#C49A70"),   # ông ngoại Trà Long (ba Hà Lan)
    "bahn":      dict(cheek="gaunt", nose="nho", shape="oval", build="thin", h=0.88, outfit="aocanh", coat="#5A6A7A", pants="#1E1C1A", hair="bun", fempants=True, barefoot=True, skin_leg="#D2A87E"),   # mẹ Hà Lan
    "banamtu":   dict(cheek="gaunt", nose="tron", shape="tron", build="thin", h=0.84, outfit="aocanh", coat="#4A4A42", pants="#1E1C1A", hair="bun", fempants=True, stoop=14),   # bà cụ chủ nhà trọ
    "langnu":   dict(nose="tron", shape="tron", build="average", h=0.9, outfit="aocanh", coat="#7A5A44", pants="#1E1C1A", hair="bun", fempants=True, barefoot=True, skin_leg="#D2A27A"),   # bà con lối xóm Nam Bộ
    "langnam":  dict(nose="tron", shape="vuong", build="average", h=0.98, outfit="aocanh", coat="#6A6A5E", pants="#2A2824", hair="crew", barefoot=True, skin_leg="#C08C5E"),
    "danong":   dict(nose="tron", shape="vuong", build="average", h=0.98, outfit="aocanh", coat="#6A5E4A", pants="#4A4034", hair="khan_brown", barefoot=True, skin_leg="#C08C5E"),
    "danba":    dict(nose="nho", shape="tron", build="average", h=0.9, outfit="aocanh", coat="#7A5A44", skirt="#22201E", hair="moqua", longskirt=True, barefoot=True, skin_leg="#D2A27A"),
    "pholy":    dict(cheek="ruddy", nose="to", shape="tron", build="fat", h=0.98, outfit="aocanh", coat="#1E1C22", pants="#E8E2D2", hair="khanxep", stoop=0),
    "chure":    dict(cheek="hong", nose="thang", shape="oval", build="slim", h=1.02, outfit="aocanh", coat="#2A2A3A", pants="#E8E2D2", hair="khanxep"),
    "namcao":   dict(nose="thang", shape="dai", build="thin", h=1.02, outfit="shirt", coat="#E8E2D2", pants="#4A4A52", hair="sidepart"),
    "cobe":     dict(nose="nho", shape="tron", build="thin", h=0.62, outfit="aocanh", coat="#8A7A5A", pants="#5A4A3A", hair="crew", barefoot=True, skin_leg="#D8AA7E"),
    "nhavan":   dict(nose="thang", shape="oval", build="average", outfit="suit", coat="#5A4636", hair="sidepart"),
}

# vóc người: vai, eo, hông (nửa bề rộng), bụng nhô, độ dày chân, độ dày tay
BUILD = {
    "thin":    (48, 36, 38, 0, 14, 0.7),
    "slender": (54, 38, 42, 0, 16, 0.76),
    "slim":    (56, 42, 42, 0, 17, 0.8),
    "average": (62, 50, 48, 0, 19, 0.88),
    "broad":   (78, 58, 52, 0, 23, 1.02),
    "stocky":  (68, 62, 58, 12, 22, 0.96),
    "fat":     (76, 82, 74, 40, 25, 1.08),
}

def _head(shape):
    P = list(HEAD)
    if shape == "tron":  P = [(x * 1.06, y * 0.93) for x, y in P]
    elif shape == "dai": P = [(x * 0.93, y * 1.1) for x, y in P]
    elif shape == "vuong":
        P = [(x * 1.06, y) for x, y in P]
        P[2] = (88, 118); P[3] = (36, 160); P[4] = (-34, 160); P[5] = (-58, 138)
    return P

NOSE = {
    "nho":   [(-78, 22), (-90, 44), (-86, 56), (-70, 58)],
    "thang": [(-80, 0), (-98, 44), (-92, 56), (-72, 58)],
    "tron":  [(-80, 24), (-94, 28), (-104, 46), (-94, 62), (-72, 60)],
    "to":    [(-80, 8), (-104, 26), (-118, 52), (-102, 74), (-72, 68)],
    "hech":  [(-78, 26), (-90, 46), (-98, 44), (-92, 58), (-72, 58)],
}

def _nose(kind, sk):
    P = NOSE[kind]
    return (f'<path d="{smooth(P + [(-60, 40)])}" fill="{sk}"/>' + stroke(P, 5)
            + stroke([(P[-2][0] + 6, P[-2][1] - 2), (P[-1][0] - 2, P[-1][1] - 4)], 2.5, None, 0.6))

def _hair(c, who, hair):
    hc = c.get("hc", "#1E1A16"); out = []; lt = _mix(hc, "#FFFFFF", 0.28)
    extra = _hair2(c, who, hair, hc, lt)
    if extra is not None: return extra
    if hair in ("short", "bun", "bob", "long"):
        v = _var(who)
        if v == 0:   # chải ngược gọn
            P = [(-74, -92), (-40, -146), (40, -156), (100, -122), (118, -60), (112, 0), (88, 10), (80, -50), (30, -92), (-30, -98)]
        elif v == 1:  # rẽ ngôi, mái hất
            P = [(-80, -70), (-66, -128), (-10, -160), (70, -150), (114, -96), (116, -10), (90, 4), (74, -60), (10, -100), (-50, -82)]
        elif v == 2:  # tóc cắt ngắn sát
            P = [(-70, -100), (-20, -148), (60, -146), (108, -106), (112, -30), (92, -24), (70, -90), (0, -112)]
        else:         # tóc bồng xoăn nhẹ
            P = [(-82, -86), (-60, -150), (0, -172), (70, -166), (120, -116), (126, -20), (96, 6), (84, -62), (24, -102), (-44, -96)]
        if hair == "long":
            out.append(shape([(-40, -130), (60, -158), (128, -100), (142, 20), (150, 170), (130, 260), (74, 250), (60, 120), (64, 0)], hc))
        if hair == "bob":
            out.append(shape([(-60, -120), (60, -160), (130, -90), (140, 60), (112, 120), (64, 110), (70, 10)], hc))
        out.append(shape(P, hc))
        for i in range(3):   # nét chải
            out.append(stroke([(-30 + i * 34, -120 + i * 6), (20 + i * 30, -136 + i * 10), (70 + i * 14, -110 + i * 22)], 3, lt, 0.8))
        if hair == "bun":
            out.append(shape([(84, -150), (130, -170), (156, -130), (120, -104)], hc))
    elif hair == "bald":
        out.append(shape([(70, -60), (104, -70), (112, 0), (92, 6), (84, -40)], c.get("hc", "#8A8A84")))
    elif hair == "kepi":
        out.append(shape([(-66, -110), (-56, -176), (80, -184), (104, -110)], "#2A3756"))
        out.append(shape([(-118, -106), (100, -114), (96, -94), (-104, -86)], "#16141A"))
        out.append(lib.circ(10, -150, 9, "#D8B44A", 3))
    elif hair == "bowler":
        out.append(shape([(-72, -104), (-58, -170), (0, -200), (70, -190), (104, -120)], "#1E1E26"))
        out.append(shape([(-110, -102), (126, -112), (118, -88), (-100, -86)], "#14141C"))
    elif hair == "cap":
        out.append(shape([(-74, -100), (-50, -170), (60, -180), (110, -110)], "#5A5A3A"))
        out.append(shape([(-150, -98), (-60, -112), (-60, -92), (-140, -86)], "#2A2A1E"))
    elif hair == "beret":
        out.append(shape([(-92, -96), (-40, -170), (80, -176), (148, -110), (100, -90)], "#1E1A16"))
    elif hair == "strawhat":
        out.append(shape([(-170, -100), (0, -128), (200, -104), (0, -76)], "#E4C05A"))
        out.append(shape([(-60, -110), (-40, -196), (90, -200), (112, -110)], "#E4C05A"))
        out.append(lib.rect(-60, -130, 172, 16, "#3C5AA8"))
    elif hair == "nondau":   # nón dấu của lính lệ: nón chóp nhọn sơn đen, chóp đồng, quai cằm
        out.append(shape([(-140, -88), (10, -214), (160, -92), (10, -74)], "#1E1C1A"))
        out.append(stroke([(-110, -92), (10, -196), (130, -96)], 3, "#5A5048", 0.8))
        out.append(shape([(0, -214), (10, -250), (20, -214)], "#C8A040", 3))
        out.append(stroke([(-40, -84), (-60, 40), (-40, 120)], 2.5, "#3A2A1E", 0.9))
    elif hair == "chom":     # đầu cạo trọc để chỏm (trẻ con)
        out.append(shape([(-40, -128), (-10, -150), (24, -140), (20, -116), (-20, -114)], c.get("hc", "#1A1614")))
        out.append(stroke([(-60, -120), (20, -160), (100, -110)], 2, "#8A6A50", 0.25))
    elif hair == "taibeo":   # mũ tai bèo vải xanh lá (bộ đội giải phóng)
        out.append(shape([(-150, -84), (-70, -100), (-60, -170), (20, -196), (100, -176), (114, -104), (180, -84), (110, -70), (10, -80), (-90, -70)], "#5E6A3E"))
        out.append(stroke([(-62, -108), (110, -110)], 3, "#3E4628", 0.8) + stroke([(-30, -150), (60, -170)], 2, "#8A9460", 0.6))
    elif hair == "non":
        out.append(shape([(-150, -92), (20, -250), (180, -92), (20, -78)], "#D2AA52"))
    elif hair == "crown":
        out.append(shape([(-60, -110), (-50, -200), (-14, -150), (20, -220), (56, -150), (90, -200), (100, -110)], "#E8C24E"))
    elif hair in ("khan", "khan_brown", "red_khan", "khanxep", "moqua", "scarf"):
        col = {"khan": "#EDE3CF", "khan_brown": "#7A5A3A", "red_khan": "#A33A2A", "khanxep": "#16120E", "moqua": "#16120E",
               "scarf": c.get("hc", "#A33A2A")}[hair]
        if hair == "scarf":
            out.append(shape([(-96, 30), (-84, -110), (-10, -174), (90, -160), (132, -70), (118, 20), (84, -40), (40, -104), (-30, -112), (-64, -60)], col))
        else:
            out.append(shape([(-80, -80), (-50, -150), (40, -170), (112, -130), (124, -60), (96, -76), (20, -104), (-40, -100)], col))
            out.append(stroke([(-60, -120), (20, -150), (110, -100)], 3, _mix(col, "#FFFFFF", 0.3)))
        if hair == "moqua":
            out.append(shape([(10, -160), (34, -206), (58, -160)], col))
    return "".join(out)

def _hair2(c, who, hair, hc, lt):
    S = lambda P, col=hc: shape(P, col)
    if hair == "crew":
        o = S([(-72, -96), (-30, -152), (50, -156), (104, -114), (110, -50), (96, -40), (80, -96), (0, -122), (-50, -106)])
        return o + "".join(lib.circ(-40 + i * 22, -128 + (i % 3) * 8, 2.5, lt, 0, 0.7) for i in range(7))
    if hair == "sidepart":
        return S([(-80, -70), (-66, -128), (-10, -160), (70, -150), (114, -96), (116, -10), (90, 4), (74, -60), (10, -100), (-50, -82)]) + stroke([(-10, -158), (30, -110)], 3, lt)
    if hair == "slick":
        return (S([(-76, -92), (-50, -142), (30, -162), (100, -132), (122, -60), (112, 10), (92, 12), (86, -60), (30, -106), (-40, -102)])
                + stroke([(-50, -128), (30, -150), (96, -118)], 5, "#FFFFFF", 0.35) + stroke([(-40, -112), (40, -132), (106, -90)], 2.5, lt, 0.8))
    if hair == "spiky":
        return S([(-76, -92), (-74, -150), (-40, -142), (-22, -186), (8, -150), (40, -190), (60, -150), (98, -172), (100, -120), (122, -100), (112, -30), (92, -20), (80, -90), (0, -114), (-50, -100)])
    if hair == "thinning":
        return S([(40, -124), (100, -112), (116, -30), (96, 10), (80, -40), (64, -92)], c.get("hc", "#9A9690")) + "".join(stroke([(-30 + i * 22, -146 + i * 2), (10 + i * 22, -152), (50 + i * 16, -136)], 2.5, c.get("hc", "#9A9690")) for i in range(3))
    if hair == "receding":
        return S([(-6, -150), (60, -158), (112, -122), (120, -30), (96, 4), (80, -60), (40, -112), (4, -132)]) + stroke([(10, -146), (70, -150), (110, -110)], 4, "#FFFFFF", 0.3)
    if hair == "bald_side":
        g = c.get("hc", "#C8C4BC")
        return S([(70, -70), (106, -80), (114, 0), (92, 10), (84, -40)], g) + stroke([(-20, -134), (40, -146)], 4, "#FFFFFF", 0.35)
    if hair == "long_straight":
        return (S([(-50, -128), (60, -160), (132, -100), (146, 40), (152, 220), (128, 290), (70, 280), (62, 120), (66, 0)])
                + S([(-82, -60), (-70, -132), (-10, -164), (70, -156), (118, -100), (104, -40), (60, -96), (0, -112), (-56, -60)]))
    if hair == "ponytail":
        return (S([(96, -120), (150, -110), (186, -40), (176, 60), (150, 120), (150, 20), (130, -70)])
                + S([(-74, -90), (-40, -152), (50, -162), (112, -122), (114, -40), (90, -30), (70, -100), (0, -122), (-50, -98)])
                + lib.circ(118, -112, 10, "#B83A2E", 3))
    if hair == "long_low":   # tóc dài buộc thấp sau gáy
        return (S([(80, -60), (130, -20), (150, 80), (140, 200), (110, 240), (96, 120), (90, 20)])
                + S([(-78, -76), (-56, -142), (10, -168), (90, -150), (124, -90), (120, -20), (96, -10), (80, -80), (10, -110), (-50, -80)])
                + lib.circ(112, -6, 10, "#8A4A3A", 3))
    if hair == "short_fem":
        return S([(-82, -70), (-66, -134), (0, -166), (80, -152), (122, -90), (116, 20), (84, 30), (78, -60), (10, -104), (-50, -78)])
    return None

def _mix(a, b, t):
    a = a.lstrip("#"); b = b.lstrip("#")
    ca = [int(a[i:i + 2], 16) for i in (0, 2, 4)]; cb = [int(b[i:i + 2], 16) for i in (0, 2, 4)]
    return "#" + "".join(f"{int(ca[i] + (cb[i] - ca[i]) * t):02X}" for i in range(3))

_SK = ["#E0B890"]
_IRIS = ["#2A2018"]
_EYEK = [1.0]   # cỡ mắt riêng (đôi mắt biếc to hơn một chút)   # màu tròng mắt (mặc định nâu đen; "mắt biếc" = xanh biếc)
_GL = [0.0, 0.0]
# biểu cảm: (lông mày [trong→ngoài, phía trong là phía mũi], mí phủ, hệ số mí trong, hệ số mí ngoài, nhìn x, nhìn y, cỡ con ngươi, cỡ mắt, miệng)
def _b(i, m, o): return [(-20, i), (0, m), (18, o)]
EXP = {
    "neutral": (_b(-28, -34, -30), 0, 1, 1, -3, 0, 1.0, 1.0, [(-66, 94), (-52, 96), (-40, 92)]),
    "calm":    (_b(-30, -36, -32), 0.28, 1, 1, -3, 1, 1.0, 1.0, [(-66, 92), (-52, 97), (-40, 91)]),
    "focus":   (_b(-24, -32, -30), 0.22, 1.2, 0.9, -5, 1, 0.95, 1.0, [(-66, 95), (-40, 94)]),
    "stern":   (_b(-24, -26, -28), 0.36, 1, 1, -5, 0, 0.9, 0.95, [(-66, 95), (-38, 95)]),
    "think":   (_b(-30, -40, -46), 0.12, 1, 1, -3, -6, 1.0, 1.0, [(-60, 95), (-50, 93), (-44, 96)]),
    "suspect": (_b(-22, -28, -36), 0.5, 1.1, 0.9, 5, 1, 0.9, 0.95, [(-66, 97), (-52, 95), (-38, 90)]),
    "tired":   (_b(-34, -32, -26), 0.5, 0.9, 1.15, -2, 4, 0.95, 1.0, [(-66, 96), (-52, 97), (-40, 97)]),
    "fear":    (_b(-40, -44, -36), 0, 1, 1, 5, -1, 0.6, 1.2, [(-64, 92), (-58, 98), (-50, 94), (-42, 99)]),
    "sad":     (_b(-38, -30, -24), 0.3, 0.8, 1.3, -2, 5, 1.0, 1.0, [(-66, 98), (-52, 92), (-38, 98)]),
    "worry":   (_b(-40, -32, -30), 0.18, 0.8, 1.2, -4, 2, 0.95, 1.05, [(-66, 96), (-56, 92), (-46, 96), (-38, 92)]),
    "angry":   (_b(-22, -28, -40), 0.42, 1.35, 0.6, -6, 0, 0.85, 0.95, [(-68, 98), (-52, 92), (-38, 98)]),
    "sly":     (_b(-24, -28, -36), 0.55, 1, 1, 5, 2, 0.9, 0.95, [(-68, 96), (-52, 96), (-36, 86)]),
    "shock":   (_b(-40, -50, -44), 0, 1, 1, -2, 0, 1.0, 1.3, None),
    "talk":    (_b(-30, -37, -33), 0.2, 1, 1, -3, 0, 1.0, 1.0, None),
    "smile":   (_b(-30, -38, -34), 0, 1, 1, 0, 0, 1, 1, [(-68, 88), (-54, 100), (-38, 92)]),
    "closed":  (_b(-28, -34, -30), 0, 1, 1, 0, 0, 1, 1, [(-66, 94), (-52, 96), (-40, 94)]),
}

def _glance(ph, expr):
    """Liếc mắt: mỗi ~4,5 giây con ngươi đảo sang một hướng rồi trở lại (chỉ ở các biểu cảm tĩnh)."""
    if expr not in ("neutral", "calm", "focus", "stern", "think", "worry", "suspect", "tired", "talk"): return (0.0, 0.0)
    u = (lib.T * 0.22 + ph * 0.37) % 1.0
    if 0.5 < u < 0.78:
        k = math.sin((u - 0.5) / 0.28 * math.pi)
        n = int(lib.T * 0.22 + ph * 0.37) % 3
        d = [(6, -1), (-2, 4), (4, -4)][n]
        return (d[0] * k, d[1] * k)
    return (0.0, 0.0)
EYE = __import__("os").environ.get("EYE", "B")

def _eye(ex, ey, expr, fem, style=None):
    st = style or EYE; I = lib.INK; o = []
    if expr == "closed":
        return stroke([(ex - 14, ey), (ex, ey + 6), (ex + 14, ey)], 4.5) + (stroke([(ex - 14, ey), (ex - 20, ey + 4)], 3) if fem else "")
    if expr == "smile":
        return stroke([(ex - 14, ey + 3), (ex, ey - 7), (ex + 14, ey + 3)], 4.5)
    big = 1.35 if expr == "shock" else 1.0
    if st == "B":   # tròn to, có chấm sáng, ánh mắt theo biểu cảm + liếc nhìn theo thời gian
        lid, li, lo, gx, gy, ps, big2 = EXP.get(expr, EXP["neutral"])[1:8]
        r = 12 * big * big2 * _EYEK[0]
        gx2, gy2 = gx + _GL[0], gy + _GL[1]
        o.append(f'<circle cx="{ex}" cy="{ey}" r="{r:.1f}" fill="#F6F0E2"/>')
        pr = 7.5 * ps * (0.65 if expr == "shock" else 1)
        px, py = ex + gx2 * r / 12, ey + gy2 * r / 12
        if _IRIS[0] != "#2A2018":   # mắt biếc: tròng xanh biếc quanh con ngươi đen
            o.append(lib.circ(px, py, pr * 1.45, _IRIS[0], 0) + lib.circ(px, py, pr * 0.62, "#1A1A22", 0) + lib.circ(px - pr * 0.4, py - pr * 0.45, max(1.6, pr * 0.32), "#FFFFFF", 0))
        else:
            o.append(lib.circ(px, py, pr, "#2A2018", 0) + lib.circ(px - pr * 0.4, py - pr * 0.45, max(1.6, pr * 0.32), "#FFFFFF", 0))
        if lid:   # mí trên phủ màu da, đường mí có thể xếch (giận) hoặc cụp (buồn)
            yi = ey - r + 2 * r * lid * li; yo = ey - r + 2 * r * lid * lo
            o.append(f'<path d="M{ex-r-3} {ey-r-3} L{ex+r+3} {ey-r-3} L{ex+r+3} {yo} L{ex-r-3} {yi}Z" fill="{_SK[0]}"/>')
            o.append(f'<circle cx="{ex}" cy="{ey}" r="{r:.1f}" fill="none" stroke="{I}" stroke-width="3"/>')
            o.append(stroke([(ex - r, yi), (ex + r, yo)], 4.5 if fem else 3.8))
            lx, ly = ex + r * 0.85, yo
        else:
            o.append(f'<circle cx="{ex}" cy="{ey}" r="{r:.1f}" fill="none" stroke="{I}" stroke-width="3"/>')
            o.append(f'<path d="M{ex-r} {ey-1} A{r:.1f} {r:.1f} 0 0 1 {ex+r} {ey-1}" fill="none" stroke="{I}" stroke-width="{5 if fem else 4}" stroke-linecap="round"/>')
            lx, ly = ex + r * 0.92, ey - r * 0.38
        if fem:   # lông mi cong ở đuôi mắt
            for i, (dx, dy) in enumerate([(9, -8), (11, -3), (10, 2)]):
                bx, by = lx - i * 4, ly - (4 - i * 3 if not lid else 0) - (0 if lid else i * 3)
                o.append(f'<path d="M{bx:.1f} {by:.1f} q{dx*0.6:.1f} {dy-2:.1f} {dx:.1f} {dy:.1f}" fill="none" stroke="{I}" stroke-width="2.6" stroke-linecap="round"/>')
            o.append(f'<path d="M{ex-r*0.2:.1f} {ey+r+1:.1f} q4 3 8 1" fill="none" stroke="{I}" stroke-width="1.6" opacity="0.6"/>')
        return "".join(o)
    # A: hạnh nhân (mặc định) / C: mắt dài mí nặng
    w, hgt = (15, 8) if st == "A" else (17, 5.5)
    w *= big; hgt *= big * (1.6 if expr == "shock" else 1)
    tilt = {"sad": 4, "worry": 4, "angry": -4}.get(expr, 0)   # đuôi mắt (phía sau, +x) cụp / xếch
    top = [(ex - w, ey + 1), (ex - w * 0.3, ey - hgt), (ex + w * 0.5, ey - hgt * 0.9), (ex + w, ey + tilt)]
    bot = [(ex + w, ey + tilt), (ex + w * 0.2, ey + hgt * 0.9), (ex - w * 0.6, ey + hgt * 0.6)]
    o.append(f'<path d="{smooth(top + bot[1:])}" fill="#F6F0E2"/>')
    iy = ey + (2 if expr == "sly" else 0)
    o.append(lib.circ(ex - w * 0.22, iy, (hgt + 1.5) if st == "A" else hgt + 0.5, "#2A2018", 0))
    o.append(lib.circ(ex - w * 0.32, iy - 2.5, 1.8, "#FFFFFF", 0))
    if expr == "sly":
        top = [(ex - w, ey + 1), (ex, ey - 1), (ex + w, ey + tilt)]
    o.append(stroke(top, 4.5 if st == "A" else 6))
    o.append(stroke(bot, 2.2, None, 0.7))
    if fem:
        o.append(stroke([(ex + w * 0.9, ey + tilt - 1), (ex + w + 7, ey + tilt - 7)], 3))
        o.append(stroke([(ex + w * 0.6, ey - hgt * 0.7), (ex + w * 0.7 + 5, ey - hgt - 6)], 2.5))
    return "".join(o)

def face(x, y, s=1, who="lao", expr="neutral", flip=False, nod=0, op=1):
    c = lib.WHO[who]; sk = c["skin"]; dk = c["dark"]
    sx = -s if flip else s
    ph = lib._ph(x, y); nod = nod + 2.5 * math.sin(lib.T * 1.4 + ph)
    if expr not in ("closed", "cry") and not getattr(lib, "STILL", False) and lib._blink(ph) > 0.5: expr = "closed"
    hair = c.get("hair"); out = []
    if hair in ("long", "bob", "scarf"):   # tóc dài phía sau đầu vẽ trước
        pass
    m = MH.get(who, {}); fem = c.get("female") or who in FEMALE; _SK[0] = sk; _IRIS[0] = c.get("iris", "#2A2018"); _EYEK[0] = c.get("eyek", 1.0)
    nose = m.get("nose", "nho" if fem else "thang")
    out.append(shape(_head(m.get("shape", "oval")), sk))
    out.append(_nose(nose, sk))
    out.append(blob([(70, -90), (104, -60), (100, 30), (66, 100), (40, 60), (60, -20)], dk, 0.45))   # mảng tối phía sau
    ck = m.get("cheek")   # má theo nguyên tác: None = da thường (mặc định), "hong" = má hồng (người trẻ khỏe/giàu sang), "ruddy" = mặt đỏ bóng nhẫy (béo tốt, rượu chè), "gaunt" = má hóp, quầng mắt (đói, ốm)
    if ck == "hong":
        out.append(blob([(-30, 22), (6, 20), (12, 56), (-24, 64)], CHEEK, 0.45))
    elif ck == "ruddy":
        out.append(blob([(-40, 14), (14, 10), (20, 64), (-34, 72)], "#D8705A", 0.55) + blob([(-70, 40), (-50, 36), (-48, 60), (-68, 64)], "#D8705A", 0.4))
        out.append(lib.ell(-20, -60, 22, 8, "#FFFFFF", 0, 0.28))                                          # trán bóng
    elif ck == "gaunt":
        out.append(stroke([(-6, 30), (2, 50), (16, 68)], 7, _mix(sk, "#3A2A1E", 0.3), 0.35))                 # má hóp: một vệt tối mảnh dưới gò má
        out.append(stroke([(-58, 0), (-46, 10), (-30, 8)], 2.6, _mix(sk, "#2A1A12", 0.5), 0.6))              # quầng mắt
        out.append(stroke([(-4, 36), (14, 66)], 2.2, _mix(sk, "#2A1A12", 0.45), 0.5))
    # tai: dáng chữ C mềm, nét mảnh, một nét cong bên trong
    out.append(f'<path d="M50 -6 C66 -18,84 -8,80 12 C78 30,66 40,52 34" fill="{sk}" stroke="{lib.INK}" stroke-width="3.5" stroke-linecap="round"/>')
    out.append(f'<path d="M60 2 C70 0,72 14,64 22" fill="none" stroke="{lib.INK}" stroke-width="2.2" stroke-linecap="round" opacity="0.6"/>')
    if c.get("ugly"):
        out.append(lib.circ(-104, 40, 12, dk, 4))
    # râu
    if c.get("beard"):
        bc = c.get("bc", "#EFE8DA")
        out.append(shape([(-56, 116), (-30, 150), (20, 220), (50, 180), (60, 110), (20, 140)], bc))
    if c.get("goatee"):   # chòm râu dê mảnh dưới cằm (ông lão nông thôn)
        bc = c.get("bc", "#EFE8DA")
        out.append(shape([(-74, 114), (-38, 110), (-40, 140), (-50, 178), (-58, 186), (-64, 150)], bc, 3.5))
        out.append(stroke([(-56, 124), (-54, 168)], 2, _mix(bc, "#000000", 0.25), 0.7))
    if c.get("stubble"):
        for i in range(7):
            out.append(lib.circ(-40 + i * 13, 120 + (i % 2) * 8, 2.2, lib.INK, 0, 0.55))
    out.append(_hair(c, who, m.get("hair", hair)))
    # mắt + mày
    ex, ey = -44, -12
    if expr == "cry":   # khóc hu hu: mắt nhắm nghiền hình >, mày xô lên, nếp nhăn dồn, nước mắt chảy thành dòng
        out.append(stroke([(ex - 20, ey - 26), (ex - 2, ey - 36), (ex + 16, ey - 30)], 5))
        out.append(stroke([(ex - 16, ey - 6), (ex + 4, ey + 2), (ex - 14, ey + 8)], 5))
        for i in range(3): out.append(stroke([(ex + 14 + i * 2, ey - 12 + i * 9), (ex + 24 + i * 3, ey - 14 + i * 10)], 2.4, None, 0.75))   # vết chân chim
        out.append(stroke([(ex - 30, ey + 26), (ex - 18, ey + 34)], 2.4, None, 0.7))
        for k in range(2):
            ty = ((lib.T * 0.9 + ph + k * 0.5) % 1.0) * 100
            out.append(f'<path d="M{ex-2} {ey+12+ty} c-7 11,-7 18,0 20 c7 -2,7 -9,0 -20z" fill="#8FC0E0" stroke="{lib.INK}" stroke-width="2" opacity="{1-ty/130:.2f}"/>')
        out.append(stroke([(ex - 4, ey + 10), (ex - 6, ey + 60)], 4, "#9AC8E6", 0.7))
        mouth = None
        w = 2 * math.sin(lib.T * 9)
        out.append(f'<path d="M-70 {96+w:.1f} Q-60 {84-w:.1f} -52 {90:.1f} Q-44 {84+w:.1f} -36 {96-w:.1f} Q-52 {112+w:.1f} -70 {96+w:.1f}Z" fill="#5E2A22" stroke="{lib.INK}" stroke-width="3.5"/>')
    elif expr == "smilecry":   # cười như mếu: miệng cố nhếch cười nhưng run, mày chau, mắt ầng ậng nước
        _GL[0], _GL[1] = 0, 1
        out.append(stroke([(ex - 20, ey - 24), (ex - 2, ey - 34), (ex + 16, ey - 38)], 4.5))
        out.append(_eye(ex, ey, "sad", fem))
        out.append(f'<path d="M{ex-11} {ey+9} q11 6 22 0" fill="none" stroke="#7AB4DA" stroke-width="4" opacity="0.95"/>')
        out.append(lib.circ(ex + 3, ey - 3, 2.2, "#FFFFFF", 0))
        w = 3 * math.sin(lib.T * 11)
        mouth = [(-70, 90 + w), (-62, 98), (-54, 93 - w), (-46, 99), (-36, 89 + w)]
    else:
        _GL[0], _GL[1] = _glance(ph, expr)
        brow = {"neutral": [(ex - 20, ey - 28), (ex, ey - 34), (ex + 18, ey - 30)],
                "smile": [(ex - 20, ey - 30), (ex, ey - 38), (ex + 18, ey - 34)],
                "angry": [(ex - 22, ey - 22), (ex, ey - 28), (ex + 20, ey - 40)],
                "shock": [(ex - 20, ey - 40), (ex, ey - 50), (ex + 18, ey - 44)],
                "sly": [(ex - 20, ey - 24), (ex, ey - 28), (ex + 18, ey - 36)],
                "sad": [(ex - 20, ey - 38), (ex, ey - 30), (ex + 18, ey - 24)],
                "worry": [(ex - 20, ey - 40), (ex, ey - 32), (ex + 18, ey - 30)],
                "closed": [(ex - 20, ey - 28), (ex, ey - 34), (ex + 18, ey - 30)]}.get(expr, [])
        if expr in EXP: brow = [(ex + a, ey + b) for a, b in EXP[expr][0]]
        out.append(stroke(brow, 5))
        out.append(_eye(ex, ey, expr, fem))
        mouth = {"neutral": [(-66, 94), (-52, 96), (-40, 92)], "smile": [(-68, 88), (-54, 100), (-38, 92)],
                 "angry": [(-68, 98), (-52, 92), (-38, 98)], "shock": [(-64, 90), (-52, 104), (-42, 90)],
                 "sly": [(-68, 96), (-52, 96), (-36, 86)], "sad": [(-66, 98), (-52, 92), (-38, 98)],
                 "closed": [(-66, 94), (-52, 96), (-40, 94)], "worry": [(-66, 96), (-56, 92), (-46, 96), (-38, 92)]}.get(expr)
        if expr in EXP and EXP[expr][8]: mouth = EXP[expr][8]
    if c.get("mustache"):
        mc = c.get("mc", c.get("hc", "#2A2420"))
        if c.get("thin_mustache"):
            out.append(shape([(-80, 82), (-66, 74), (-52, 78), (-38, 74), (-26, 82), (-40, 84), (-52, 82), (-66, 86)], mc, 2.5, off=False))
        else:
            out.append(shape([(-84, 72), (-62, 66), (-40, 74), (-58, 82)], mc, 3, off=False))
    if expr not in ("closed", "cry", "shock", "smile", "smilecry") and _TALK[0] and math.sin(lib.T * 14) > -0.2:
        out.append(f'<ellipse cx="-52" cy="96" rx="9" ry="{5 + 3 * abs(math.sin(lib.T * 9)):.1f}" fill="#5E2A22" stroke="{lib.INK}" stroke-width="3.5"/>')
        if c.get("lipstick"): out.append(f'<ellipse cx="-52" cy="96" rx="10" ry="7" fill="none" stroke="#C0392B" stroke-width="3"/>')
    elif expr == "talk":
        out.append(f'<ellipse cx="-52" cy="96" rx="9" ry="7" fill="#5E2A22" stroke="{lib.INK}" stroke-width="3.5"/>')
    elif expr == "shock":
        out.append(f'<ellipse cx="-52" cy="98" rx="8" ry="11" fill="#5E2A22" stroke="{lib.INK}" stroke-width="4"/>')
    elif mouth:
        out.append(stroke(mouth, 4.5))
        if c.get("lipstick"):
            out.append(stroke(mouth, 8, "#C0392B", 0.9))
    if c.get("glasses"):
        out.append(f'<circle cx="{ex}" cy="{ey}" r="24" fill="#FFFFFF" fill-opacity="0.12" stroke="{lib.INK}" stroke-width="4"/>')
        out.append(stroke([(ex + 24, ey - 4), (50, -6)], 4))
        out.append(stroke([(ex - 24, ey - 2), (-80, -8)], 4))
    if c.get("darkglasses"):
        out.append(f'<circle cx="{ex}" cy="{ey}" r="24" fill="#14141C" stroke="{lib.INK}" stroke-width="4"/>')
        out.append(stroke([(ex + 24, ey - 4), (50, -6)], 4))
    if c.get("scar"):   # vết thẹo cũ dài trên má phải (ông Sáu): da co rúm màu nâu sẫm, không đỏ tươi; giần giật khi xúc động
        jt = 1.2 * math.sin(lib.T * 9 + ph) if expr in ("angry", "sad", "worry", "cry", "smilecry", "shock") else 0
        sc = [(-24, -4), (-10, 30 + jt), (6, 64), (24, 104 + jt)]
        out.append(stroke(sc, 18, _mix(sk, "#5A3424", 0.35), 0.55)); out.append(stroke(sc, 8, _mix(sk, "#4A2A20", 0.55), 0.9))
        out.append(stroke([(q[0] + 3, q[1] - 2) for q in sc], 2.2, _mix(sk, "#FFFFFF", 0.35), 0.6))
        out.append("".join(stroke([(sc[i][0] - 9, sc[i][1] + 6), (sc[i][0] + 9, sc[i][1] - 6)], 2.2, _mix(sk, "#2A1810", 0.6), 0.7) for i in range(4)))
    if c.get("wrinkle"):
        out.append(stroke([(-60, -70), (-30, -76), (0, -72)], 2.5, None, 0.7))
        out.append(stroke([(-14, 60), (-4, 82)], 2.5, None, 0.7))
    return lib.g("".join(out), f"translate({x},{y}) scale({sx},{s}) rotate({nod} 0 140)", op)

# ---------------------------------------------------------------- TAY
PROPS = ("pen", "notebook", "folder", "flashlight", "phone", "money", "envelope", "badge", "paper", "cup",
         "hoe", "broom", "incense", "bundle", "packet", "bowl", "chopsticks", "bindle", "rope", "book", "pipe",
         "cane", "baby", "fan", "ledger", "non_rach", "comb", "ivory", "saw", "oar", "photo", "chopegg", "ladle", "towel", "guitar", "valise", "rod", "simflower", "letter", "cup", "notebook")

def _prop(kind, x, y, a, P):
    """Đồ vật cầm trên tay. Trả về (phần nằm sau ngón tay, phần nằm trước)."""
    I = lib.INK
    if kind == "notebook":   # sổ tay gáy lò xo, cầm ở mép dưới
        b = shape([(x - 22, y - 78), (x + 38, y - 82), (x + 42, y + 4), (x - 18, y + 8)], "#ECE4D0", 4, off=False)
        b += "".join(stroke([(x - 12, y - 60 + i * 14), (x + 30, y - 62 + i * 14)], 2, "#8A98B0") for i in range(5))
        b += "".join(lib.circ(x - 18 + i * 10, y - 80, 3.2, "none", 2) for i in range(6))
        return b, ""
    if kind == "pen":        # bút bi: thân dài, ngòi chĩa xuống phía trước
        d = stroke([P(-26, -26), P(14, 18)], 7, "#2A3A6A") + stroke([P(14, 18), P(22, 26)], 3.5, I)
        return "", d
    if kind == "folder":
        b = shape([(x - 10, y - 96), (x + 62, y - 96), (x + 66, y + 10), (x - 6, y + 14)], "#C8A868", 4, off=False)
        b += shape([(x + 4, y - 104), (x + 30, y - 104), (x + 34, y - 94), (x + 2, y - 94)], "#C8A868", 3, off=False)
        b += "".join(stroke([(x + 4, y - 74 + i * 16), (x + 50, y - 74 + i * 16)], 2, "#8A7040") for i in range(3))
        return b, ""
    if kind == "flashlight":
        b = stroke([P(-6, 0), P(70, 0)], 20, I) + stroke([P(-4, 0), P(68, 0)], 13, "#3A3E4A") + stroke([P(70, 0), P(80, 0)], 26, I) + stroke([P(70, 0), P(78, 0)], 19, "#FFF2C0")
        return b, ""
    if kind == "phone":      # điện thoại dựng đứng, màn hình sáng
        b = shape([(x - 4, y - 64), (x + 26, y - 64), (x + 28, y + 2), (x - 2, y + 2)], "#1E2028", 4, off=False)
        b += lib.rect(x + 1, y - 58, 22, 48, "#8EC8F0", 0) + lib.circ(x + 12, y - 4, 2.5, "#5A5E6A", 0)
        return b, ""
    if kind == "money":      # xấp tiền có đai
        b = "".join(shape([(x - 18, y - 30 + i * 6), (x + 58, y - 34 + i * 6), (x + 60, y + 2 + i * 6), (x - 16, y + 6 + i * 6)], "#D8DCC0", 3, off=False) for i in range(3))
        b += lib.rect(x + 14, y - 26, 14, 44, "#B84A3A", 0) + lib.circ(x + 44, y - 10, 8, "none", 2)
        return b, ""
    if kind == "envelope":
        b = shape([(x - 14, y - 46), (x + 60, y - 50), (x + 62, y + 4), (x - 12, y + 8)], "#C9A06A", 4, off=False)
        b += stroke([(x - 14, y - 46), (x + 24, y - 18), (x + 60, y - 50)], 2.5)
        return b, ""
    if kind == "badge":      # thẻ ngành cảnh sát Nhật: bìa da đen mở, huy hiệu vàng, ảnh thẻ
        b = shape([(x - 6, y - 74), (x + 46, y - 76), (x + 48, y + 2), (x - 4, y + 4)], "#16141A", 4, off=False)
        b += lib.rect(x + 2, y - 68, 36, 26, "#E8E2D4", 2) + lib.circ(x + 21, y - 22, 13, "#D8B44A", 3) + lib.circ(x + 21, y - 22, 5, "#8A6A20", 0)
        return b, ""
    if kind == "paper":
        b = shape([(x - 14, y - 84), (x + 46, y - 86), (x + 50, y + 6), (x - 10, y + 8)], "#F4F0E4", 4, off=False)
        b += "".join(stroke([(x - 4, y - 70 + i * 12), (x + 38, y - 72 + i * 12)], 2, "#9A9A9A") for i in range(6))
        return b, ""
    if kind == "cup":
        b = shape([(x - 6, y - 36), (x + 34, y - 36), (x + 30, y + 6), (x - 2, y + 6)], "#ECE6DA", 4, off=False)
        b += stroke([(x + 4, y - 50), (x + 8, y - 60), (x + 4, y - 70)], 2.5, "#C8C8C8", 0.7)
        return b, ""
    # ---- đồ vật làng quê Bắc Bộ (Lão Hạc) ----
    if kind == "hoe":        # cuốc: cán tre chéo, lưỡi sắt cắm xuống đất phía trước
        T_ = 6 * math.sin(lib.T * 3)
        b = stroke([(x - 80, y - 70 + T_), (x + 70, y + 90 - T_)], 9, "#8A6A3A") + stroke([(x - 80, y - 70 + T_), (x + 70, y + 90 - T_)], 2, I, 0.5)
        b += shape([(x + 58, y + 80 - T_), (x + 96, y + 66 - T_), (x + 110, y + 118 - T_), (x + 76, y + 124 - T_)], "#5A5E66", 3.5, off=False)
        return "", b
    if kind == "broom":      # chổi rơm cán dài
        sw = 18 * math.sin(lib.T * 4)
        b = stroke([(x - 30, y - 110), (x + 30 + sw * 0.3, y + 100)], 7, "#9A7A44")
        b += shape([(x + 10 + sw * 0.3, y + 90), (x + 56 + sw, y + 170), (x - 10 + sw, y + 176), (x + 20 + sw * 0.3, y + 96)], "#C8A860", 3, off=False)
        b += "".join(stroke([(x + 22 + sw * 0.3, y + 100), (x + i * 14 - 4 + sw, y + 172)], 1.6, "#8A6A30") for i in range(5))
        return "", b
    if kind == "incense":    # ba nén hương, đầu đỏ, khói vấn vít
        b = "".join(stroke([(x + 8 + i * 6, y + 6), (x + 2 + i * 10, y - 96)], 3, "#B83A2A") + lib.circ(x + 2 + i * 10, y - 98, 3.5, "#FF7A30", 0) for i in range(3))
        for i in range(3):
            ph = lib.T * 1.2 + i
            b += stroke([(x + 12, y - 104), (x + 12 + 10 * math.sin(ph), y - 140), (x + 4 + 14 * math.sin(ph + 1), y - 180)], 2, "#D8D4CC", 0.55)
        return "", b
    if kind == "bundle":     # gói vải đỏ thắt nút đựng tiền
        b = shape([(x - 12, y - 4), (x + 50, y - 8), (x + 58, y + 40), (x + 22, y + 56), (x - 16, y + 40)], "#8E3A2A", 3.5, off=False)
        b += shape([(x + 10, y - 6), (x + 20, y - 26), (x + 32, y - 6)], "#8E3A2A", 3, off=False) + stroke([(x - 6, y + 20), (x + 48, y + 18)], 2, None, 0.5)
        return b, ""
    if kind == "packet":     # gói giấy nhỏ gấp vuông (gói bả)
        b = shape([(x - 4, y - 24), (x + 30, y - 28), (x + 32, y + 4), (x - 2, y + 6)], "#E2D6B4", 3, off=False) + stroke([(x - 4, y - 24), (x + 14, y - 10), (x + 30, y - 28)], 2)
        return b, ""
    if kind == "bowl":       # bát sành cầm ngửa trên tay
        b = shape([(x - 18, y - 30), (x + 52, y - 30), (x + 40, y - 2), (x - 6, y - 2)], "#E8E2D2", 3.5, off=False) + stroke([(x - 14, y - 18), (x + 48, y - 18)], 2.5, "#4A6A9A", 0.8)
        return b, ""
    if kind == "chopsticks":  # đôi đũa gắp miếng ăn
        b = stroke([P(0, -4), P(80, 6)], 3.5, "#8A6A3A") + stroke([P(0, 4), P(80, 12)], 3.5, "#8A6A3A") + lib.circ(*P(82, 9), 6, "#E8DCC0", 2)
        return "", b
    if kind == "bindle":     # tay nải vải nâu xách bên người
        b = stroke([(x + 10, y), (x + 14, y + 30)], 3) + shape([(x - 20, y + 30), (x + 46, y + 26), (x + 54, y + 84), (x + 16, y + 98), (x - 24, y + 82)], "#7A5A3A", 3.5, off=False)
        return b, ""
    if kind == "rope":       # cuộn dây thừng
        b = "".join(lib.ell(x + 18, y + 10 + i * 4, 26 - i * 3, 12, "none", 3) for i in range(3)) + stroke([(x + 40, y + 14), (x + 70, y + 60)], 4, "#9A7A44")
        return b, ""
    if kind == "book":       # quyển sách đóng gáy
        b = shape([(x - 10, y - 70), (x + 44, y - 72), (x + 46, y + 4), (x - 8, y + 6)], "#6A3A2A", 3.5, off=False) + stroke([(x - 2, y - 70), (x - 2, y + 4)], 3, "#E8DCC0")
        return b, ""
    if kind == "cane":       # roi song: que mây dài, đầu hơi cong
        sw = 6 * math.sin(lib.T * 2.4)
        return "", stroke([(x - 20, y + 30), (x + 60 + sw, y - 120), (x + 76 + sw, y - 150)], 6, "#8A5A2A") + stroke([(x - 20, y + 30), (x + 76 + sw, y - 150)], 1.5, I, 0.4)
    if kind == "baby":       # bế con: đứa bé quấn tã nằm trong khuỷu tay
        b = shape([(x - 70, y - 30), (x - 20, y - 52), (x + 40, y - 40), (x + 52, y - 6), (x + 10, y + 14), (x - 60, y + 6)], "#C8B48A", 3.5, off=False)
        b += lib.circ(x + 30, y - 34, 20, "#EAC09A", 3) + stroke([(x + 22, y - 36), (x + 28, y - 34)], 2) + stroke([(x + 34, y - 36), (x + 40, y - 34)], 2)
        b += stroke([(x - 50, y - 20), (x + 6, y - 30)], 2, _mix("#C8B48A", "#000000", 0.3), 0.6)
        return b, ""
    if kind == "fan":        # quạt nan phe phẩy
        a_ = 18 * math.sin(lib.T * 6)
        b = f'<g transform="rotate({a_:.1f} {x} {y})">' + shape([(x, y), (x + 40, y - 70), (x + 70, y - 56), (x + 84, y - 24)], "#D8C08A", 3, off=False) + "".join(stroke([(x, y), (x + 40 + i * 12, y - 68 + i * 14)], 1.6, "#9A7A44") for i in range(4)) + '</g>'
        return "", b
    if kind == "ledger":     # sổ sưu bìa đỏ mở
        b = shape([(x - 60, y - 50), (x + 60, y - 56), (x + 64, y + 10), (x - 56, y + 14)], "#F2ECDC", 3.5, off=False) + stroke([(x + 2, y - 54), (x + 4, y + 12)], 2.5, "#8A2A1E")
        b += "".join(stroke([(x - 48, y - 36 + i * 12), (x - 8, y - 38 + i * 12)], 1.5, None, 0.5) + stroke([(x + 12, y - 38 + i * 12), (x + 52, y - 40 + i * 12)], 1.5, None, 0.5) for i in range(4))
        return b, ""
    if kind == "non_rach":   # cái nón mê rách
        b = shape([(x - 60, y), (x, y - 50), (x + 60, y), (x + 20, y + 8), (x + 8, y - 6), (x - 6, y + 8)], "#C8A860", 3, off=False) + stroke([(x - 30, y - 20), (x + 20, y - 30)], 1.5, None, 0.5)
        return b, ""
    # ---- Chiếc lược ngà ----
    if kind == "comb":       # chiếc lược ngà: sống lược cong, răng thưa, màu ngà
        b = shape([(x - 6, y - 40), (x + 70, y - 46), (x + 72, y - 30), (x - 4, y - 24)], "#EEE4C8", 3.5, off=False)
        b += "".join(stroke([(x + 2 + i * 7, y - 26), (x + 2 + i * 7, y + 6)], 3.2, "#EEE4C8") + stroke([(x + 2 + i * 7, y - 26), (x + 2 + i * 7, y + 6)], 1.2, I, 0.6) for i in range(10))
        b += stroke([(x + 6, y - 36), (x + 64, y - 40)], 1.4, "#9A8A60", 0.8) + lib.circ(x + 34, y - 36, 14, "#FFF8D8", 0, 0.25)
        return b, ""
    if kind == "ivory":      # khúc ngà voi thô, cong
        b = shape([(x - 10, y - 10), (x + 40, y - 30), (x + 90, y - 34), (x + 96, y - 20), (x + 44, y - 6), (x - 6, y + 12)], "#EADFBE", 3.5, off=False)
        b += stroke([(x + 4, y - 4), (x + 80, y - 26)], 1.6, "#B8A878", 0.7)
        return b, ""
    if kind == "saw":        # cây cưa nhỏ làm từ vỏ đạn đập dẹp, cưa qua lại
        sw = 0
        b = stroke([P(sw, 0), P(60 + sw, 0)], 8, "#B8902A") + "".join(stroke([P(6 + i * 7 + sw, 4), P(9 + i * 7 + sw, 9)], 1.6, I) for i in range(7))
        return "", b
    if kind == "oar":        # mái chèo / sào bơi xuồng
        sw = 12 * math.sin(lib.T * 2.2)
        b = stroke([(x - 40, y - 140 + sw), (x + 60, y + 170 - sw)], 8, "#8A6A3A") + shape([(x + 50, y + 150 - sw), (x + 76, y + 146 - sw), (x + 84, y + 230 - sw), (x + 62, y + 234 - sw)], "#8A6A3A", 3, off=False)
        return "", b
    if kind == "photo":      # tấm ảnh cũ chụp chung hai vợ chồng
        b = shape([(x - 10, y - 66), (x + 46, y - 68), (x + 48, y + 2), (x - 8, y + 4)], "#E8DCC0", 3.5, off=False) + lib.rect(x - 2, y - 60, 42, 52, "#8A7A62", 0)
        b += lib.circ(x + 10, y - 42, 7, "#D8C8A8", 0) + lib.circ(x + 28, y - 44, 7, "#D8C8A8", 0) + lib.rect(x + 2, y - 34, 16, 24, "#5A4A3A", 0) + lib.rect(x + 20, y - 36, 16, 26, "#3A3A3A", 0)
        return b, ""
    if kind == "chopegg":    # đôi đũa gắp cái trứng cá vàng to
        b = stroke([P(0, -4), P(80, 6)], 3.5, "#8A6A3A") + stroke([P(0, 4), P(80, 12)], 3.5, "#8A6A3A") + lib.ell(*P(86, 9), 13, 9, "#E8B040", 2.5)
        return "", b
    # ---- Mắt biếc ----
    if kind == "guitar":     # cây đàn ghi-ta ôm ngang bụng: tay này bấm phím trên cần đàn
        b = shape([(x - 230, y + 60), (x - 170, y + 20), (x - 120, y + 44), (x - 80, y + 30), (x - 30, y + 60), (x - 40, y + 130), (x - 110, y + 120), (x - 170, y + 150), (x - 240, y + 120)], "#B87A3A", 4, off=False)
        b += lib.circ(x - 120, y + 84, 18, "#3A2414", 2.5) + stroke([(x - 120, y + 84), (x + 40, y - 10)], 14, "#5A3A1E") + stroke([(x - 200, y + 100), (x + 44, y - 12)], 1.2, "#E8E2D2", 0.8)
        b += shape([(x + 30, y - 14), (x + 70, y - 34), (x + 76, y - 20), (x + 40, y)], "#3A2414", 3, off=False)
        return b, ""
    if kind == "cup":        # ly nước sóng sánh
        sl = 3 * math.sin(lib.T * 5)
        b = shape([(x - 4, y - 46), (x + 34, y - 46), (x + 30, y + 4), (x, y + 4)], "#E8F0F4", 3, off=False) + lib.ell(x + 15, y - 30 + sl, 15, 4, "#8AB8D0", 0)
        return b, ""
    if kind == "notebook":   # cuốn sổ tay chép thơ, mở
        b = shape([(x - 30, y - 40), (x + 40, y - 46), (x + 44, y + 6), (x - 26, y + 10)], "#F2ECDC", 3, off=False) + "".join(stroke([(x - 20, y - 30 + k * 8), (x + 34, y - 34 + k * 8)], 1.4, I, 0.5) for k in range(5))
        return b, ""
    if kind == "valise":     # va li da xách tay
        b = stroke([P(10, 0), P(10, 26)], 6, "#4A3420") + shape([(x - 60, y + 20), (x + 60, y + 20), (x + 64, y + 110), (x - 64, y + 110)], "#7A5A3A", 4, off=False)
        b += stroke([(x - 60, y + 50), (x + 62, y + 50)], 2.5, "#4A3420") + lib.rect(x - 8, y + 44, 16, 12, "#C8A84A", 2)
        return b, ""
    if kind == "rod":        # cần câu tre, dây câu thả xuống suối
        b = stroke([P(-20, 0), P(260, -40)], 5, "#9A7A44") + stroke([P(260, -40), P(300, 160)], 1.4, I, 0.7)
        return b, ""
    if kind == "simflower":  # cành hoa sim tím
        b = stroke([P(0, 0), P(70, -30)], 3, "#5A6A3A") + "".join(lib.circ(*P(40 + k * 12, -18 - k * 6 + (k % 2) * 10), 8, "#9A5AA8", 2) for k in range(4)) + "".join(lib.ell(*P(30 + k * 16, -6 - k * 8), 9, 4, "#6A8A4A", 1.5) for k in range(3))
        return b, ""
    if kind == "letter":     # lá thư
        b = shape([(x - 4, y - 50), (x + 60, y - 54), (x + 62, y - 6), (x - 2, y - 2)], "#F2ECDC", 3, off=False) + stroke([(x - 2, y - 50), (x + 30, y - 26), (x + 60, y - 54)], 2, I, 0.6)
        return b, ""
    if kind == "ladle":      # cái vá dừa múc nước cơm
        b = stroke([P(-10, -50), P(10, 40)], 6, "#8A6A3A") + shape([P(2, 36), P(30, 40), P(28, 64), P(0, 62)], "#6A4A2A", 3, off=False)
        return "", b
    if kind == "towel":      # chiếc khăn lau nước mắt
        b = shape([(x - 10, y - 30), (x + 30, y - 34), (x + 34, y + 10), (x - 6, y + 14)], "#E8E2D2", 3, off=False)
        return b, ""
    if kind == "pipe":       # điếu cày (tẩu tre)
        b = stroke([P(-10, -60), P(10, 80)], 10, "#A88A50") + shape([P(-6, 30), P(30, 26), P(30, 40), P(-6, 44)], "#6A5A3A", 2.5, off=False)
        return b, ""
    return "", ""

def _elbow(x1, y1, x2, y2, L, back=-1):
    d = math.hypot(x2 - x1, y2 - y1)
    L = max(L, d / 2 / 0.93)   # luôn gập khuỷu tối thiểu (~136°), kể cả khi chỉ tay thẳng
    a = math.atan2(y2 - y1, x2 - x1); th = math.acos(min(1.0, d / (2 * L)))
    c1 = (x1 + L * math.cos(a + th), y1 + L * math.sin(a + th))
    c2 = (x1 + L * math.cos(a - th), y1 + L * math.sin(a - th))
    if (y2 - y1) > 0.6 * d:    # tay buông xuống: khuỷu luôn hơi ra SAU, cẳng tay đưa về trước (không bẻ ngược ra sau)
        return (c1 if c1[0] < c2[0] else c2) if back < 0 else (c1 if c1[0] > c2[0] else c2)
    if abs(c1[1] - c2[1]) > 6: return c1 if c1[1] > c2[1] else c2     # tay đưa ra/giơ lên: khuỷu chĩa xuống
    return c1 if c1[0] < c2[0] else c2

def arm(x1, y1, x2, y2, col, w=34, hand=True, skin="#D9A877", kind="open", L=None, back=-1):
    """Tay hai đốt: vai → khuỷu → cổ tay (L = độ dài mỗi đốt; khoảng cách ngắn thì khuỷu gập)."""
    w = w * 0.78
    if kind == "glove": skin, kind = "#7AA8D8", "open"     # găng tay cao su xanh (pháp y)
    if L is None: L = math.hypot(x2 - x1, y2 - y1) / 2 * 1.04
    ex, ey = _elbow(x1, y1, x2, y2, L, back)
    d1 = f"M{x1:.1f} {y1:.1f} L{ex:.1f} {ey:.1f}"; d2 = f"M{ex:.1f} {ey:.1f} L{x2:.1f} {y2:.1f}"
    out = (f'<path d="{d1}" stroke="{lib.INK}" stroke-width="{w+11:.1f}" stroke-linecap="round" fill="none"/>'
           f'<path d="{d2}" stroke="{lib.INK}" stroke-width="{w+9:.1f}" stroke-linecap="round" fill="none"/>'
           f'<path d="{d1}" stroke="{col}" stroke-width="{w:.1f}" stroke-linecap="round" fill="none" transform="translate(2,1.5)"/>'
           f'<path d="{d2}" stroke="{col}" stroke-width="{w*0.9:.1f}" stroke-linecap="round" fill="none" transform="translate(2,1.5)"/>')
    # nếp nhăn ở khuỷu
    bx, by = (x1 + x2) / 2, (y1 + y2) / 2
    if math.hypot(ex - bx, ey - by) > 8:
        out += stroke([(ex + (bx - ex) * 0.25 - 4, ey + (by - ey) * 0.25 - 2), (ex + (bx - ex) * 0.12, ey + (by - ey) * 0.12 + 4)], 2.2, None, 0.6)
    a = math.atan2(y2 - ey, x2 - ex)
    cx1, cy1 = x2 - math.cos(a) * 10, y2 - math.sin(a) * 10
    out += (f'<line x1="{cx1:.1f}" y1="{cy1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{lib.INK}" stroke-width="{w*0.9+9:.1f}" stroke-linecap="round"/>'
            f'<line x1="{cx1:.1f}" y1="{cy1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{CUFF}" stroke-width="{w*0.9-1:.1f}" stroke-linecap="round"/>')
    if hand:
        if kind == "flashlight": a = math.atan2(y2 - y1, x2 - x1)   # đèn pin chĩa theo cả cánh tay (rọi xuống)
        ca, sa = math.cos(a), math.sin(a)
        def P(u, v): return (x2 + ca * u - sa * v, y2 + sa * u + ca * v)
        if kind in PROPS:      # cầm đồ vật: đồ vật + nắm tay ôm lấy nó
            back, front = _prop(kind, x2, y2, a, P)
            fist = shape([P(4, -12), P(24, -13), P(32, -2), P(26, 12), P(8, 12)], skin, 4, off=False) + stroke([P(18, -8), P(20, 8)], 2.2)
            beam = ""
            if kind == "flashlight":
                ex, ey = P(78, 0); bx, by = P(720, 0); px, py = -sa * 150, ca * 150
                beam = f'<path d="M{ex:.1f} {ey:.1f} L{bx+px:.1f} {by+py:.1f} L{bx-px:.1f} {by-py:.1f}Z" fill="#F8EEB0" opacity="0.3"/>'
            # bàn tay luôn nằm TRÊN đồ vật đang cầm: ngón tay quấn che lấp phần cán/thân đồ vật trong lòng bàn tay
            return beam + out + back + front + fist
        if kind == "point":    # nắm tay, ngón trỏ chỉ
            out += shape([P(4, -11), P(22, -12), P(30, -4), P(28, 10), P(10, 12)], skin, 4, off=False)
            out += shape([P(24, -10), P(52, -9), P(54, -3), P(26, -2)], skin, 3.5, off=False)
            out += stroke([P(14, 0), P(26, 2)], 2.2) + stroke([P(12, 6), P(24, 8)], 2.2)
        elif kind == "fist":
            out += shape([P(4, -12), P(24, -13), P(32, -2), P(26, 12), P(8, 12)], skin, 4, off=False)
            out += stroke([P(18, -8), P(20, 8)], 2.2) + stroke([P(26, -6), P(27, 6)], 2.2)
        else:                  # bàn tay thả lỏng, ngón khép, cong nhẹ (không duỗi thẳng)
            pts = [P(6, -11), P(24, -12), P(36, -6), P(40, 4), P(32, 11), P(16, 13), P(6, 11)]
            out += shape(pts, skin, 4, off=False)
            out += stroke([P(22, -2), P(34, 2)], 2.3) + stroke([P(18, 5), P(30, 8)], 2.3)
            out += stroke([P(16, -12), P(24, -20), P(30, -17)], 3.8)
    return out

# ---------------------------------------------------------------- THÂN
FEMALE = ("bagiao", "cogai", "bahac", "dan2", "thino", "baco", "baba", "phodoan", "bavanminh", "tuyet", "dam", "chidau", "caity", "banghi", "balao", "bethu", "mathu", "bangoai", "thulon", "langnu", "halan_nho", "halan", "halan_lon", "tralong_nho", "tralong", "banoi", "cothung", "baco", "halan_bau", "bichhoang", "bahn", "banamtu")
_CLIP = [0]
# màu cà vạt đa dạng: nhân vật không khai báo "tiec" sẽ lấy theo tên từ bảng này
TIE_PAL = ["#2E4A7A", "#3A6A4A", "#7A5A2A", "#5A3A6A", "#2A6A6A", "#8A3A5A", "#4A4A6A", "#9A6A2A", "#6A2A3A", "#3A5A7A"]

def _torso(top, waist_y, hem, sh, wa, hip, belly, flare=1.0):
    ysh = top + 24; ych = top + 0.35 * (waist_y - top)
    hb = hip * flare
    return [(-sh * 0.4, top), (sh * 0.4, top - 2), (sh, ysh), (sh * 0.98, ych), (wa, waist_y), (hb, hem),
            (-hb - belly * 0.3, hem), (-wa - belly, waist_y - 6), (-sh - belly * 0.4, ych), (-sh, ysh)]

def _checked(pts, col, who):
    _CLIP[0] += 1; cid = f"ck{who}{_CLIP[0]}"
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    ln = "".join(f'<line x1="{x}" y1="{min(ys)}" x2="{x}" y2="{max(ys)}" stroke="{col}" stroke-width="4" opacity="0.6"/>' for x in range(int(min(xs)), int(max(xs)), 22))
    ln += "".join(f'<line x1="{min(xs)}" y1="{y}" x2="{max(xs)}" y2="{y}" stroke="{col}" stroke-width="4" opacity="0.6"/>' for y in range(int(min(ys)), int(max(ys)), 22))
    return f'<clipPath id="{cid}"><path d="{smooth(pts)}" transform="translate({OFF[0]},{OFF[1]})"/></clipPath><g clip-path="url(#{cid})">{ln}</g>'

def _upper(c, m, who, fem, top, waist_y, B, k=1.0, pose="stand"):
    """Thân trên + trang phục. top = y cổ; waist_y = y eo; k = hệ số phóng (bust)."""
    sh, wa, hip, belly = B[0] * k, B[1] * k, B[2] * k, B[3] * k
    if fem: wa -= 6 * k; hip += 6 * k
    of = m.get("outfit", "suit" if c.get("tie") else "shirt")
    coat = m.get("coat", c["shirt"]); dk = _mix(coat, "#000000", 0.22); inner = m.get("inner", CUFF)
    H = waist_y - top
    long_ = of in ("trench", "labcoat")
    if pose == "bust": hem = 10
    elif long_: hem = waist_y + H * 1.0
    elif of in ("blouson", "sailor", "blouse", "cardigan"): hem = waist_y + H * 0.14
    elif of == "aocanh": hem = waist_y + H * 0.24
    elif of == "aodai": hem = waist_y + (H * 0.66 if pose in ("stand", "bust") else 40)   # khi ngồi: tà áo xếp trên mặt ghế/sập, không trùm xuống
    else: hem = waist_y + H * 0.3
    if pose == "sit" and long_: hem = waist_y + H * 0.35
    P = _torso(top, waist_y, hem, sh, wa, hip, belly, 1.08 if long_ else 1.0)
    out = [shape(P, coat)]
    if m.get("checked"): out.append(_checked(P, m["checked"], who))
    out.append(blob([(sh * 0.3, top + 4), (sh * 0.95, top + 26), (sh * 0.9, waist_y), (hip * 0.8, hem - 6), (sh * 0.35, hem - 6), (sh * 0.5, top + H * 0.5)], dk, 0.45))
    vy = top + H * (0.62 if of in ("suit", "trench", "labcoat", "pantsuit") else 0.3)
    tie = (c.get("tie") or of in ("suit", "cardigan") and not fem) and of not in ("labcoat",) and not m.get("notie")
    if of == "sailor":
        out.append(shape([(-sh * 0.7, top + 4), (sh * 0.9, top - 2), (sh * 1.0, top + H * 0.35), (sh * 0.2, top + H * 0.4)], m.get("skirt", "#1E2A4A"), 4))
        out.append(stroke([(-sh * 0.6, top + 14), (sh * 0.15, top + H * 0.3)], 3, "#F2EEE6"))
        out.append(shape([(-sh * 0.6, top + 6), (-sh * 0.05, top + 6), (-sh * 0.3, top + H * 0.38)], "#F2EEE6", 4, off=False))
        out.append(shape([(-sh * 0.42, top + H * 0.28), (-sh * 0.12, top + H * 0.3), (-sh * 0.32, top + H * 0.6)], "#B83A2E", 3))
    elif of in ("suit", "trench", "labcoat", "pantsuit", "cardigan"):
        out.append(shape([(-sh * 0.36, top + 2), (sh * 0.3, top), (-sh * 0.05, vy)], inner, 4, off=False))
        if tie:
            tc = m.get("tiec") or TIE_PAL[sum(map(ord, who)) % len(TIE_PAL)]
            if m.get("loose_tie"):
                out.append(shape([(-sh * 0.12, top + 18), (sh * 0.02, top + 18), (sh * 0.06, vy + 30), (-sh * 0.06, vy + 40), (-sh * 0.16, vy + 26)], tc, 3))
            else:
                out.append(shape([(-7 * k, top + 6), (7 * k, top + 6), (10 * k, vy - 6), (0, vy + 8 * k), (-10 * k, vy - 6)], tc, 3))
        lap = 1.5 if of == "trench" else 1.0
        out.append(stroke([(-sh * 0.4, top + 2), (-sh * 0.4 - 14 * lap * k, top + H * 0.3), (-sh * 0.05, vy)], 4))
        out.append(stroke([(sh * 0.34, top), (sh * 0.34 + 10 * lap * k, top + H * 0.3), (-sh * 0.05, vy)], 4))
        if of == "cardigan":
            for i in range(4): out.append(lib.circ(-sh * 0.05 - 2 * i, vy + 16 + i * (hem - vy - 20) / 4, 4 * k, "#3A2E22", 0))
            out.append(stroke([(-hip, hem - 10), (hip, hem - 10)], 3, None, 0.6))
        elif pose != "bust":
            out.append(stroke([(-sh * 0.05, vy), (-sh * 0.08 - belly * 0.6, waist_y), (-hip * 0.2 - belly * 0.3, hem)], 3, None, 0.75))
            for i in range(2 if of != "trench" else 3):
                out.append(lib.circ(-sh * 0.12 - belly * 0.6, vy + 20 + i * 26 * k, 4 * k, "#1E1A16", 0))
        if of == "trench" and pose != "bust":
            out.append(shape([(-wa - belly, waist_y - 10), (wa, waist_y - 10), (wa, waist_y + 6), (-wa - belly, waist_y + 4)], dk, 3, off=False))
            out.append(lib.rect(-12, waist_y - 12, 22, 18, "#C8A050", 3))
        if of == "labcoat" and pose != "bust":
            out.append(stroke([(sh * 0.1, waist_y + 20), (sh * 0.6, waist_y + 20)], 3))
            out.append(lib.rect(-sh * 0.62, top + H * 0.45, 18, 30, "#2A4A8A", 2))
    elif of == "blouson":
        out.append(shape([(-sh * 0.34, top + 2), (sh * 0.3, top), (-sh * 0.02, top + H * 0.32)], inner, 4, off=False))
        if c.get("tie") or m.get("loose_tie"):
            out.append(shape([(-sh * 0.14, top + 16), (sh * 0.02, top + 16), (sh * 0.04, top + H * 0.5), (-sh * 0.08, top + H * 0.56), (-sh * 0.18, top + H * 0.44)], m.get("tiec") or TIE_PAL[sum(map(ord, who)) % len(TIE_PAL)], 3))
        out.append(stroke([(-sh * 0.4, top + 4), (-sh * 0.52, top + 30), (-sh * 0.1, top + 40)], 4))
        out.append(stroke([(-sh * 0.1, top + H * 0.3), (-sh * 0.12 - belly * 0.5, hem)], 3, "#C8C8C0"))
        out.append(shape([(-hip - 4, hem - 16), (hip + 4, hem - 16), (hip + 2, hem), (-hip - 2, hem)], dk, 3, off=False))
    elif of == "uniform":
        out.append(shape([(-sh * 0.3, top + 2), (sh * 0.3, top), (0, top + 26)], inner, 4, off=False))
        for i in range(4): out.append(lib.circ(-sh * 0.1, top + 40 + i * (H - 40) / 4, 5 * k, "#D8B44A", 2))
        out.append(lib.rect(sh * 0.5, top + 14, sh * 0.5, 10, "#D8B44A", 2))
        if pose != "bust": out.append(shape([(-wa, waist_y - 8), (wa, waist_y - 8), (wa, waist_y + 6), (-wa, waist_y + 6)], "#16141A", 3, off=False))
    elif of == "blouse":
        out.append(shape([(-sh * 0.4, top + 2), (sh * 0.34, top), (sh * 0.1, top + 30), (-sh * 0.2, top + 28)], _mix(coat, "#FFFFFF", 0.35), 4, off=False))
        out.append(stroke([(-sh * 0.1, top + 30), (-sh * 0.12, hem)], 2.5, None, 0.6))
    elif of == "turtleneck":
        out.append(shape([(-sh * 0.42, top + 6), (sh * 0.4, top + 4), (sh * 0.36, top - 26 * k), (-sh * 0.4, top - 24 * k)], _mix(coat, "#FFFFFF", 0.1), 4))
        for i in range(3): out.append(stroke([(-sh * 0.36, top - 18 * k + i * 9 * k), (sh * 0.32, top - 18 * k + i * 9 * k)], 2, None, 0.5))
    elif of == "aodai":   # áo dài the: vạt cài chéo sang nách phải, khuy dọc vạt, tà dài quá gối
        nk = _mix(coat, "#000000", 0.35)
        out.append(stroke([(-sh * 0.3, top + 4), (-sh * 0.1, top + 24 * k), (sh * 0.16, top + 20 * k), (sh * 0.32, top + 2)], 3.5, nk))
        out.append(stroke([(-sh * 0.04, top + 22 * k), (-sh * 0.42, top + 48 * k), (-sh * 0.6, top + 96 * k)], 3, nk))
        for i in range(4): out.append(lib.circ(-sh * 0.04 - i * sh * 0.13, top + 26 * k + i * 18 * k, 3.4 * k, _mix(coat, "#FFFFFF", 0.4), 1.5))
        out.append(stroke([(-hip * 0.1, waist_y + 20), (-hip * 0.14, hem - 6)], 2.5, nk, 0.6))
    elif of == "aocanh":
        nk = _mix(coat, "#000000", 0.3)
        out.append(stroke([(-sh * 0.34, top + 2), (-sh * 0.12, top + 22 * k), (sh * 0.12, top + 18 * k), (sh * 0.3, top)], 3.5, nk))
        out.append(stroke([(-sh * 0.04, top + 20 * k), (-sh * 0.06 - belly * 0.5, hem - 4)], 2.5, nk, 0.8))
        if pose != "bust":
            for i in range(4): out.append(lib.circ(-sh * 0.05 - belly * 0.12 * i, top + 34 * k + i * (hem - top - 50) / 4, 3.2 * k, _mix(coat, "#FFFFFF", 0.35), 1.5))
            for px in (-hip * 0.5, hip * 0.3):
                out.append(stroke([(px - 13, hem - 40), (px + 13, hem - 40), (px + 12, hem - 18), (px - 12, hem - 18), (px - 13, hem - 40)], 2.2, _mix(coat, "#000000", 0.35), 0.8))
        if m.get("patch"):   # miếng vá
            out.append(shape([(sh * 0.2, top + H * 0.45), (sh * 0.55, top + H * 0.42), (sh * 0.58, top + H * 0.68), (sh * 0.22, top + H * 0.7)], m["patch"], 2.5, off=False))
    else:  # sơ mi
        out.append(shape([(-sh * 0.36, top + 2), (sh * 0.3, top), (sh * 0.1, top + 26), (-sh * 0.2, top + 24)], _mix(coat, "#FFFFFF", 0.3), 4, off=False))
    return out, hem

def _legs(m, fem, of, hip_y, B, pants, shoe, skirt):
    lt = B[4]; hip = B[2]
    out = []
    if fem and of not in ("pantsuit",) and not m.get("fempants"):
        sk = m.get("skin_leg")
        return out, True
    # quần
    x1, x2 = -hip * 0.62, hip * 0.38
    if m.get("barefoot"):   # quần ống rộng xắn gấu, cẳng chân trần
        sl = m.get("skin_leg", "#C9966A"); cuff_y = -58
        for xx, col in ((x1, pants), (x2, _mix(pants, "#000000", 0.18))):
            out.append(shape([(xx - lt * 0.55, cuff_y + 4), (xx + lt * 0.5, cuff_y + 4), (xx + lt * 0.45, -14), (xx - lt * 0.5, -14)], _mix(sl, "#000000", 0.08 if col == pants else 0.2), 3.5))
            out.append(shape([(xx - lt * 1.1, hip_y), (xx + lt * 1.1, hip_y), (xx + lt * 1.05, cuff_y), (xx - lt * 1.15, cuff_y)], col))
            out.append(shape([(xx - lt * 1.2, cuff_y - 14), (xx + lt * 1.1, cuff_y - 14), (xx + lt * 1.1, cuff_y + 2), (xx - lt * 1.2, cuff_y + 2)], _mix(col, "#FFFFFF", 0.12), 3, off=False))
        for xx in (x1, x2):
            out.append(shape([(xx - lt - 24, -10), (xx - lt * 0.2, -18), (xx + lt * 0.6, -14), (xx + lt * 0.7, 2), (xx - lt - 26, 3)], _mix(sl, "#000000", 0.05), 3.5))
        return out, False
    out.append(shape([(x1 - lt, hip_y), (x1 + lt, hip_y), (x1 + lt * 0.7, -14), (x1 - lt * 0.8, -14)], pants))
    out.append(shape([(x2 - lt, hip_y), (x2 + lt, hip_y), (x2 + lt * 0.7, -14), (x2 - lt * 0.8, -14)], _mix(pants, "#000000", 0.18)))
    heel = fem
    for xx in (x1, x2):
        if heel:
            out.append(shape([(xx - lt - 16, -12), (xx + lt * 0.6, -16), (xx + lt * 0.7, 2), (xx - lt - 10, 2)], shoe, 4))
        else:
            out.append(shape([(xx - lt - 30, -14), (xx + lt * 0.8, -20), (xx + lt, 2), (xx - lt - 28, 4)], shoe, 4))
    return out, False

LAST = {}   # thông tin hình vừa vẽ: vai, màu áo, da (dùng khi vẽ tay đè lên đồ vật/người khác)
def near_arm(hx, hy, kind="open"):
    """Vẽ tay GẦN của hình vừa vẽ (đã khai báo kind 'none') tới điểm màn hình (hx, hy), ở lớp trên cùng."""
    d = LAST; return arm(d['N'][0], d['N'][1], hx, hy, d['coat'], w=d['cw'], skin=d['skin'], kind=kind)
def figure(x, y, s=1, who="lao", expr="neutral", pose="stand", flip=False, arms=None, op=1, nod=0):
    if pose == "lie":   # NẰM NGỬA THẬT: đầu về trái (flip → đầu về phải), mặt nhìn lên, lưng sát mặt nằm tại y
        mm = MH.get(who, {}); B_ = BUILD[mm.get("build", "average")]; back = B_[0] * 0.62 + 8
        inner = figure(0, 0, 1.0, who, expr, "stand", False, arms or [(30, 40, 40, 150, "open"), (40, 40, 30, 150, "open")], 1, nod)
        body = lib.g(lib.g(inner, "rotate(-90)"), f"translate(0,{-back:.1f})")
        return lib.g(body, f"translate({x},{y}) scale({-s if flip else s},{s})", op)
    c = lib.WHO[who]; m = MH.get(who, {}); sk = c["skin"]
    f = -1 if flip else 1
    fem = bool(who in FEMALE or c.get("female"))
    B = BUILD[m.get("build", "average" if not fem else "slender")]
    h = m.get("h", 1.0)
    of = m.get("outfit", "suit" if c.get("tie") else ("blouse" if fem else "shirt"))
    coat = m.get("coat", c["shirt"])
    pants = m.get("pants", "#2A2624"); shoe = _mix(m.get("skin_leg", c["skin"]), "#000000", 0.06) if m.get("barefoot") else "#16120E"; skirt = m.get("skirt", c.get("skirt", "#2E2722"))
    lower = []; upper = []; REST = None
    if pose == "stand":
        top = -340 * h; waist_y = -0.6 * 340 * h; hip_y = -0.5 * 340 * h
        legs, bare = _legs(m, fem, of, hip_y, B, pants, shoe, skirt)
        if bare:  # váy + chân trần
            hl = -0.2 * 340 * h if of != "sailor" else -0.26 * 340 * h
            if m.get("longskirt"): hl = -44
            for xx in (-12, 14):
                lower.append(shape([(xx - 9, hl - 10), (xx + 9, hl - 10), (xx + 7, -10), (xx - 6, -10)], sk, 4))
                lower.append(shape([(xx - 26, -12), (xx + 6, -16), (xx + 7, 2), (xx - 20, 2)], shoe, 4))
            hipw = B[2] + 6
            if of == "sailor":
                sp = [(-hipw, waist_y), (hipw, waist_y), (hipw + 22, hl), (-hipw - 22, hl)]
                lower.append(shape(sp, skirt))
                for i in range(1, 6): lower.append(stroke([(-hipw + i * hipw / 3, waist_y + 4), (-hipw - 22 + i * (hipw + 22) / 3, hl)], 2.5, None, 0.7))
            else:
                lower.append(shape([(-hipw + 4, waist_y), (hipw - 4, waist_y), (hipw + 12, hl), (-hipw - 12, hl)], skirt))
        lower += legs
        upper, hem = _upper(c, m, who, fem, top, waist_y, B, 1.0, pose)
        neck = (0, top)
    elif pose in ("sit", "sit_high", "sit_bench", "squat", "kneel", "kneel2", "sit_cross"):
        # Hệ toạ độ cuối (mặt nhìn +x), KHÔNG lật: chân, ghế vẽ thẳng ở đây.
        lt = B[4]; skirtish = fem and of not in ("pantsuit",) and not m.get("fempants")
        dk_p = _mix(pants, "#000000", 0.22); skin_d = _mix(sk, "#000000", 0.12)
        def tube(P, col, w):
            d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in P)
            return (f'<path d="{d}" fill="none" stroke="{lib.INK}" stroke-width="{w+9:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
                    f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w:.1f}" stroke-linecap="round" stroke-linejoin="round" transform="translate(2,1.5)"/>')
        def foot(x, y, col, heel=False, ang=0):
            P = [(x - 10, y - 12), (x + 26, y - 14), (x + 34, y - 2), (x + 30, y + 4), (x - 12, y + 4)] if not heel else [(x - 6, y - 12), (x + 24, y - 10), (x + 26, y + 3), (x - 4, y + 3)]
            return lib.g(shape(P, col, 4), f"rotate({ang} {x} {y})")
        if pose in ("sit", "sit_high", "sit_bench"):
            high = pose == "sit_high"
            seat = -178 if high else (-84 if pose == "sit_bench" else -112)
            hip_y = seat - 10; top = hip_y - 176 * h; waist_y = hip_y - 34 * h
            hip = (-10, hip_y); knee = (hip[0] + 82 * h, hip_y + 4); fy = -76 if high else 0
            ft = (knee[0] + 8, fy)
            wood, wd = "#5A4434", "#3E2E22"
            if high:   # ghế quầy bar: mặt tròn, trụ, vòng gác chân
                lower.append(lib.rect(-8, seat, 16, -seat, "#2A2A30", 3) + f'<ellipse cx="0" cy="{-60}" rx="44" ry="9" fill="none" stroke="{lib.INK}" stroke-width="5"/>'
                             + lib.rect(-40, -10, 80, 12, "#2A2A30", 3) + f'<ellipse cx="0" cy="{seat+4}" rx="52" ry="13" fill="#7A2A2A" stroke="{lib.INK}" stroke-width="5"/>')
            elif pose == "sit_bench":   # ngồi mép chõng/sập: không vẽ ghế, cảnh tự vẽ chõng/sập cao 70
                if of == "aodai":   # tà trước áo dài vắt qua đùi, rủ xuống mép sập
                    pass
            else:      # ghế tựa gỗ
                lower.append(lib.rect(-78, seat - 190, 16, 190 - seat * 0 + 0, wood, 3)
                             + lib.rect(-78, seat - 190, 16, 190, wood, 3) + lib.rect(-80, seat - 150, 20, 10, wd, 2) + lib.rect(-80, seat - 110, 20, 10, wd, 2)
                             + lib.rect(-74, seat, 14, -seat, wd, 2) + lib.rect(44, seat, 14, -seat, wood, 2) + lib.rect(-84, seat - 8, 150, 18, wood, 4))
            far_k = (knee[0] - 14, knee[1] - 6); far_f = (ft[0] - 16, ft[1] - (2 if not high else 4))
            if skirtish:
                lower.append(tube([(far_k[0] - 6, far_k[1] + 6), far_f], skin_d, lt * 0.95) + foot(far_f[0], far_f[1], shoe, True))
                lower.append(tube([(knee[0] - 6, knee[1] + 6), ft], sk, lt) + foot(ft[0], ft[1], shoe, True))
                lower.append(shape([(hip[0] - 46, waist_y), (hip[0] + 30, waist_y + 4), (knee[0] + 18, knee[1] - 16), (knee[0] + 22, knee[1] + 18), (hip[0] - 50, hip_y + 20)], skirt))
            else:
                lower.append(tube([(hip[0] - 6, hip_y - 4), far_k, far_f], dk_p, lt * 2.1) + foot(far_f[0], far_f[1], shoe))
                lower.append(tube([(hip[0], hip_y), knee, ft], pants, lt * 2.2) + foot(ft[0], ft[1], shoe))
            if of == "aodai":   # vạt trước áo dài phủ lên đùi rồi rủ xuống qua đầu gối
                lower.append(shape([(hip[0] - 20, waist_y + 6), (hip[0] + 34, waist_y + 4), (knee[0] + 18, knee[1] - 16), (knee[0] + 22, knee[1] + 46), (knee[0] - 16, knee[1] + 50), (hip[0] - 6, hip_y + 14)], coat))
                lower.append(stroke([(hip[0] + 20, waist_y + 20), (knee[0] + 4, knee[1] + 40)], 2.2, _mix(coat, "#000000", 0.35), 0.6))
            REST = ((knee[0] - 18, knee[1] - 22), (knee[0] + 4, knee[1] - 30))   # tay xa lộ nửa bàn tay phía trước gối
        elif pose == "kneel2":   # QUỲ HAI GỐI: hai đầu gối chạm đất, đùi dựng thẳng, cẳng chân nằm rạp ra sau, gan bàn chân ngửa
            hip_y = -14 - 88 * h; top = hip_y - 172 * h; waist_y = hip_y - 34 * h
            hip = (2, hip_y); kA = (14, -16); kB = (-2, -14)
            fA = (kA[0] - 104 * h, -12); fB = (kB[0] - 104 * h, -10)
            def sole(f, col): return shape([(f[0] - 22, f[1] - 18), (f[0] + 6, f[1] - 12), (f[0] + 6, f[1] + 4), (f[0] - 20, f[1] + 2)], col, 4)
            if skirtish:   # váy dài phủ đùi tới gối, cẳng chân trần sau gối
                lower.append(tube([kB, fB], skin_d, lt * 0.95) + sole(fB, _mix(shoe, "#000000", 0.12)))
                lower.append(tube([kA, fA], sk, lt) + sole(fA, shoe))
                lower.append(shape([(hip[0] - 44, waist_y), (hip[0] + 36, waist_y + 4), (kA[0] + 34, kA[1] - 6), (kA[0] + 40, kA[1] + 12), (kB[0] - 30, kB[1] + 12), (kB[0] - 50, kB[1] + 2), (hip[0] - 50, hip_y + 24)], skirt))
                lower.append(stroke([(kA[0] + 40, kA[1] + 10), (kB[0] - 48, kB[1] + 10)], 3, _mix(skirt, "#FFFFFF", 0.2), 0.7))   # vạt váy xòe chạm đất
            else:
                lower.append(tube([(hip[0] - 8, hip_y), kB, fB], dk_p, lt * 2.1) + sole(fB, _mix(shoe, "#000000", 0.12)))
                lower.append(tube([hip, kA, fA], pants, lt * 2.2) + sole(fA, shoe))
            REST = ((kA[0] + 10, hip_y + 40), (kA[0] + 30, hip_y + 30))   # tay xa: lộ khoảng nửa bàn tay sau tay gần, phần còn lại bị đùi/thân che
        elif pose == "sit_cross":   # ngồi xếp bằng trên chiếu/chõng (mặt ngồi tại y=0 của cảnh)
            hip_y = -22; top = hip_y - 172 * h; waist_y = hip_y - 34 * h
            hip = (-6, hip_y); kA = (82 * h, -26); kB = (-60 * h, -24)
            if skirtish:
                lower.append(shape([(hip[0] - 56, waist_y), (hip[0] + 30, waist_y + 4), (kA[0] + 24, -40), (kA[0] + 20, -2), (kB[0] - 20, -2), (kB[0] - 26, -30)], skirt))
                lower.append(foot(kA[0] - 40, -6, shoe, True))
            else:
                lower.append(tube([hip, kB, (40, -8)], dk_p, lt * 2.1))
                lower.append(tube([hip, kA, (-20, -10)], pants, lt * 2.2) + foot(-30, -4, shoe))
            REST = ((kA[0] - 20, -54), (kB[0] + 30, -50))
        elif pose == "squat":   # NGỒI XỔM: hai bàn chân bệt đất, gối dựng cao, mông sát gót
            hip_y = -76 * h; top = hip_y - 168 * h; waist_y = hip_y - 34 * h
            hip = (-22, hip_y); kA = (54 * h, -128 * h); kB = (40 * h, -120 * h); fA = (40, 0); fB = (24, -2)
            if skirtish:
                lower.append(tube([kB, fB], skin_d, lt * 0.95) + foot(fB[0], fB[1], _mix(shoe, "#000000", 0.12)))
                lower.append(tube([kA, fA], sk, lt) + foot(fA[0], fA[1], shoe))
                lower.append(shape([(hip[0] - 40, waist_y), (hip[0] + 30, waist_y + 4), (kA[0] + 22, kA[1] - 12), (kA[0] + 26, kA[1] + 30), (hip[0] + 10, -20), (hip[0] - 46, hip_y + 24)], skirt))
            else:
                lower.append(tube([(hip[0] - 4, hip_y), kB, fB], dk_p, lt * 2.1) + foot(fB[0], fB[1], _mix(shoe, "#000000", 0.12)))
                lower.append(tube([hip, kA, fA], pants, lt * 2.2) + foot(fA[0], fA[1], shoe))
            REST = ((kA[0] - 6, kA[1] - 18), (kB[0] - 20, kB[1] - 12))
        else:   # quỳ một gối: chân trước dựng, gối sau chạm đất
            hip_y = -150 * h; top = hip_y - 172 * h; waist_y = hip_y - 34 * h
            hip = (0, hip_y); k1 = (hip[0] + 70 * h, hip_y + 52 * h); f1 = (k1[0] + 4, 0)
            k2 = (hip[0] - 8, -14); f2 = (hip[0] - 92 * h, -10)
            if skirtish:
                lower.append(tube([k2, f2], skin_d, lt * 0.95) + lib.g(shape([(f2[0] - 26, f2[1] - 8), (f2[0] + 4, f2[1] - 12), (f2[0] + 6, f2[1] + 6), (f2[0] - 26, f2[1] + 8)], shoe, 4), ""))
                lower.append(tube([k1, f1], sk, lt) + foot(f1[0], f1[1], shoe, True))
                lower.append(shape([(hip[0] - 44, waist_y), (hip[0] + 34, waist_y + 4), (k1[0] + 20, k1[1] - 14), (k1[0] + 16, k1[1] + 16), (k2[0] + 20, k2[1] + 4), (k2[0] - 24, k2[1] + 2), (hip[0] - 50, hip_y + 16)], skirt))
            else:
                lower.append(tube([(hip[0] - 6, hip_y), k2, f2], dk_p, lt * 2.1) + shape([(f2[0] - 30, f2[1] - 10), (f2[0] + 4, f2[1] - 14), (f2[0] + 6, f2[1] + 6), (f2[0] - 30, f2[1] + 8)], shoe, 4))
                lower.append(tube([hip, k1, f1], pants, lt * 2.2) + foot(f1[0], f1[1], shoe))
            REST = ((k1[0] - 14, k1[1] - 24), (k1[0] - 34, k1[1] - 18))
        upper, hem = _upper(c, m, who, fem, top, waist_y, B, 1.0, "sit" if pose != "stand" else pose)
        neck = (0, top)
    else:  # bust
        top = -232; waist_y = 60
        upper, hem = _upper(c, m, who, fem, top, waist_y, B, 1.9, pose)
        neck = (0, top)
    cy = neck[1]; kk = 2.0 if pose == "bust" else 1.0
    nk = 12 * kk * (1.25 if m.get("build") == "fat" else 1.0)
    upper.insert(0, shape([(-nk, cy + 8), (-nk * 0.9, cy - 26 * kk), (nk, cy - 26 * kk), (nk * 1.1, cy + 8)], sk, 4))
    # ---- tương tác: thay phiên nói, khoa tay, người nghe gật đầu
    talk, beat = _turn(s, pose, op)
    hs = 0.5 if pose != "bust" else 0.84
    if not talk and beat: nod = nod + 5 * math.sin(lib.TL * 3.0)   # người nghe gật gù
    _TALK[0] = talk
    upper.append(face(neck[0] - 6 * hs, neck[1] - 140 * hs, hs, who, expr, nod=nod))
    _TALK[0] = False
    if m.get("khanran"):   # khăn rằn: vải ca rô đen trắng quàng cổ, một đầu thả trước ngực
        k2_ = 2.0 if pose == "bust" else 1.0
        def plaid(P, x0, y0, x1, y1, cid):
            d = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in P) + "Z"
            sq = "".join(lib.rect(x0 + i * 7 * k2_, y0 + j * 7 * k2_, 7 * k2_, 7 * k2_, "#1A1A1E", 0) for i in range(int((x1 - x0) / (7 * k2_)) + 1) for j in range(int((y1 - y0) / (7 * k2_)) + 1) if (i + j) % 2 == 0)
            return (f'<clipPath id="{cid}"><path d="{d}"/></clipPath>' + shape(P, "#E6E0D2", 0) + f'<g clip-path="url(#{cid})">{sq}</g>' + shape(P, "none", 4))
        uid = f"kr{abs(hash((who, round(cy, 1), pose))) % 99999}"
        bandP = [(-30 * k2_, cy - 6 * k2_), (34 * k2_, cy - 8 * k2_), (38 * k2_, cy + 16 * k2_), (-34 * k2_, cy + 18 * k2_)]
        tailP = [(-26 * k2_, cy + 10 * k2_), (-6 * k2_, cy + 10 * k2_), (-10 * k2_, cy + 80 * k2_), (-20 * k2_, cy + 90 * k2_), (-34 * k2_, cy + 78 * k2_)]
        upper.append(plaid(tailP, -36 * k2_, cy + 8 * k2_, -4 * k2_, cy + 92 * k2_, uid + "t") + plaid(bandP, -36 * k2_, cy - 10 * k2_, 40 * k2_, cy + 20 * k2_, uid + "b"))
    if c.get("collar"):
        k2 = hs / 0.5
        upper.append(shape([(-60 * k2, cy + 10), (64 * k2, cy + 10), (72 * k2, cy - 70 * k2), (20 * k2, cy - 40 * k2), (-50 * k2, cy - 62 * k2)], c.get("cc", coat)))
    st = m.get("stoop", 0)
    up = "".join(upper)
    if st and pose == "stand": up = lib.g(up, f"rotate({-st} 0 {-0.5*340*h})")
    # Quy ước cảnh: nhân vật không lật nhìn sang phải (+x); thân + mặt vẽ hướng -x nên lật gương.
    up = lib.g(up, "scale(-1,1)")
    lo = "".join(lower)
    if pose == "stand": lo = lib.g(lo, "scale(-1,1)")
    # ---- hai tay (hệ toạ độ cuối, mặt nhìn +x, thân 3/4):
    # tay GẦN (phía người xem) ở mép sau của thân, vẽ đè lên thân; tay XA ở mép trước, nằm sau thân.
    kk = 1.9 if pose == "bust" else 1.0
    shk = B[0] * kk; sy = top + 30 * kk
    L = 78 * h * kk
    N = (-0.8 * shk, sy + 6 * kk); F = (0.72 * shk, sy + 4 * kk)   # khớp vai, không sát cổ
    cw = 34 * B[5] * (1.4 if pose == "bust" else 1.0); fc = _mix(coat, "#000000", 0.25); fs = _mix(sk, "#000000", 0.12)
    A = list(arms or [])
    # tay khai báo kiểu "buông xuôi hơi chếch" (cảnh cũ) → để tay tự nhiên có khuỷu thay vì một đường chéo ngang ngực
    A = [a for a in A if not (len(a) == 4 and a[3] >= 110 and a[2] <= 120)]
    near = far = ""
    jig = lambda k: (14 * math.sin(lib.T * 2.8) if talk else 2 * math.sin(lib.T * 1.3 + k), 10 * math.sin(lib.T * 3.6) if talk else 0)
    if A:
        a0 = A[0]; dx, dy = jig(0)
        near = "" if (len(a0) > 4 and a0[4] == "none") else arm(N[0], N[1], a0[2] + dx, top + a0[3] + dy, coat, w=cw, skin=sk, kind=a0[4] if len(a0) > 4 else "open", L=max(L, 0))   # "none": tay này vẽ riêng ở lớp trên (vd. bế con)
    elif pose in ("stand", "sit", "sit_high", "sit_bench", "squat", "kneel", "kneel2", "sit_cross"):
        if talk:   # khoa tay: cẳng tay gập lên ở khuỷu, đưa ra trước theo nhịp
            hx = 0.1 * shk + 40 + 22 * math.sin(lib.T * 2.6); hy = sy + 70 - 36 * abs(math.sin(lib.T * 3.1))
        elif REST:   # ngồi/quỳ: tay đặt lên đùi / đầu gối
            hx, hy = REST[0][0], REST[0][1] + 2 * math.sin(lib.T * 1.1)
        else:
            hx = N[0] + 8 + B[3] * 0.2; hy = sy + 1.78 * L + 3 * math.sin(lib.T * 1.1)
        near = arm(N[0], N[1], hx, hy, coat, w=cw, skin=sk, L=L)
    if len(A) > 1:
        a1 = A[1]; dx, dy = jig(1)
        far = "" if (len(a1) > 4 and a1[4] == "none") else arm(F[0], F[1], a1[2] + dx * 0.6, top + a1[3] + dy * 0.6, fc, w=cw * 0.95, skin=fs, kind=a1[4] if len(a1) > 4 else "open", L=L)
    elif pose in ("stand", "sit", "sit_high", "sit_bench", "squat", "kneel", "kneel2", "sit_cross"):
        fx, fy2 = (REST[1][0], REST[1][1]) if REST else (F[0] + 8 + B[3] * 0.2, sy + 1.76 * L)
        far = arm(F[0], F[1], fx, fy2 + 3 * math.sin(lib.T * 1.2 + 1), fc, w=cw * 0.95, skin=fs, L=L)
    br = 1 + 0.012 * math.sin(lib.T * 2.0 + lib._ph(x, y))
    LAST.update(N=(x + f * s * N[0], y + s * br * N[1]), F=(x + f * s * F[0], y + s * br * F[1]), top=y + s * br * top, s=s, f=f, x=x, y=y, coat=coat, fc=fc, skin=sk, cw=cw * s)   # vai gần/xa (tọa độ màn hình) để vẽ riêng tay ở lớp trên
    return lib.g(far + lo + up + near, f"translate({x},{y}) scale({f*s},{s*br})", op)

# ---- lượt nói trong cảnh: đếm số nhân vật "chính" vẽ trong mỗi khung, chia lượt theo thời gian
_TALK = [False]
_FR = {"key": None, "i": 0, "scene": None}
_NF = {}
def _turn(s, pose, op):
    if getattr(lib, "STILL", False) or s < 0.5 or op < 0.9 or pose not in ("stand", "sit", "sit_high", "sit_bench", "squat", "kneel", "kneel2", "sit_cross", "bust"):
        return False, False
    key = (getattr(lib, "SCENE", None), round(getattr(lib, "TL", 0.0), 4))
    if key != _FR["key"]:
        if _FR["scene"] is not None: _NF[_FR["scene"]] = _FR["i"]
        _FR.update(key=key, i=0, scene=key[0])
    idx = _FR["i"]; _FR["i"] += 1
    n = max(_NF.get(key[0], 1), idx + 1)
    if n < 2: return False, False          # một mình: không tự nói (lời kể đã do người dẫn chuyện)
    slot = 2.6; tl = getattr(lib, "TL", 0.0)
    who = int(tl / slot) % n
    return (who == idx and (tl % slot) < 2.0), True

# ---------------------------------------------------------------- NGƯỜI DẪN CHUYỆN NHÌN THẲNG
def _front_eye(ex, ey, expr, gx, gy, I):
    if expr == "closed":
        return stroke([(ex - 13, ey), (ex, ey + 6), (ex + 13, ey)], 4.5)
    r = 13
    o = f'<circle cx="{ex}" cy="{ey}" r="{r}" fill="#F6F0E2" stroke="{I}" stroke-width="3"/>'
    px, py = ex + gx, ey + gy
    o += lib.circ(px, py, 7.5, "#2A2018", 0) + lib.circ(px - 3, py - 3.5, 2.4, "#FFFFFF", 0)
    o += f'<path d="M{ex-r} {ey-1} A{r} {r} 0 0 1 {ex+r} {ey-1}" fill="none" stroke="{I}" stroke-width="4" stroke-linecap="round"/>'
    return o

def face_front(who, expr="calm", talking=False, t=0.0):
    """Mặt nhìn thẳng ra khán giả (gốc toạ độ = tâm đầu)."""
    c = lib.WHO[who]; m = MH.get(who, {}); sk = c["skin"]; I = lib.INK
    hc = c.get("hc", "#6A6660"); lt = _mix(hc, "#FFFFFF", 0.3)
    out = []
    # tai
    for sx in (-1, 1):
        out.append(f'<path d="M{sx*104} -14 C{sx*134} -26,{sx*142} 20,{sx*108} 40" fill="{sk}" stroke="{I}" stroke-width="3.5"/>')
        out.append(stroke([(sx * 112, -4), (sx * 124, 10), (sx * 112, 26)], 2.2, None, 0.6))
    head = [(0, -150), (78, -134), (110, -66), (110, 24), (86, 98), (42, 140), (0, 150), (-42, 140), (-86, 98), (-110, 24), (-110, -66), (-78, -134)]
    out.append(shape(head, sk))
    out.append(blob([(70, -110), (106, -40), (100, 60), (70, 110), (84, 20)], c["dark"], 0.35))
    for sx in (-1, 1): out.append(blob([(sx * 46, 30), (sx * 82, 26), (sx * 86, 62), (sx * 50, 66)], CHEEK, 0.5))
    # tóc chải ngược hoa râm
    out.append(shape([(-114, -30), (-112, -104), (-64, -158), (0, -172), (64, -158), (112, -104), (114, -30), (98, -40), (92, -92), (50, -122), (0, -130), (-50, -122), (-92, -92), (-98, -40)], hc))
    for i in range(-3, 4): out.append(stroke([(i * 22, -128), (i * 26, -150), (i * 30, -164)], 2.5, lt, 0.8))
    # lông mày (nhướng lên khi nhấn giọng)
    up = 8 * max(0.0, math.sin(t * 1.7)) if talking else 0
    for sx in (-1, 1):
        out.append(stroke([(sx * 18, -44 - up * 0.6), (sx * 40, -52 - up), (sx * 62, -46 - up * 0.8)], 5))
    # mắt: nhìn khán giả, thỉnh thoảng liếc sang nội dung bên phải
    u = (t * 0.2) % 1.0
    gx = 5 * math.sin((u - 0.55) / 0.25 * math.pi) if 0.55 < u < 0.8 else 0.0
    blink = (t % 3.7) < 0.12
    for sx in (-1, 1): out.append(_front_eye(sx * 40, -12, "closed" if blink else expr, gx, 0, I))
    # kính tròn
    for sx in (-1, 1):
        out.append(f'<circle cx="{sx*40}" cy="-12" r="27" fill="#FFFFFF" fill-opacity="0.1" stroke="{I}" stroke-width="4"/>')
        out.append(stroke([(sx * 67, -16), (sx * 106, -22)], 3.5))
    out.append(f'<path d="M-13 -14 Q0 -22 13 -14" fill="none" stroke="{I}" stroke-width="4"/>')
    # mũi
    out.append(stroke([(-4, 6), (-12, 36), (-2, 46), (10, 42)], 4))
    # ria mép
    if c.get("mustache"):
        out.append(shape([(-40, 66), (-16, 54), (0, 60), (16, 54), (40, 66), (18, 72), (0, 66), (-18, 72)], _mix(hc, "#000000", 0.25), 3, off=False))
    # miệng: mấp máy khi nói
    if talking and math.sin(t * 14) > -0.2:
        oy = 6 + 5 * abs(math.sin(t * 9))
        out.append(f'<ellipse cx="0" cy="{88+oy*0.3:.1f}" rx="{16 - oy*0.3:.1f}" ry="{oy:.1f}" fill="#5E2A22" stroke="{I}" stroke-width="3.5"/>')
        out.append(f'<ellipse cx="0" cy="{88+oy*0.8:.1f}" rx="7" ry="{oy*0.35:.1f}" fill="#C8605A"/>')
    else:
        out.append(stroke([(-22, 84), (0, 92), (22, 84)], 4.5))
    return "".join(out)

def narrator_front(t, talking=False, who="nv2"):
    """Người dẫn chuyện nhìn thẳng: thân trong vòng tròn, đầu nhô lên khỏi vành, tay cầm bút khoa theo lời nói, tay kia cầm sách."""
    c = lib.WHO[who]; m = MH.get(who, {}); I = lib.INK
    coat = m.get("coat", c["shirt"]); dk = _mix(coat, "#000000", 0.25); sk = c["skin"]
    tiec = "#A33A2A"
    out = []
    out.append(lib.ell(0, 40, 250, 250, "#F4EAD6", 0, 0.94))
    # thân (cắt trong vòng tròn)
    body = (shape([(-56, -10), (56, -10), (150, 40), (196, 120), (220, 320), (-220, 320), (-196, 120), (-150, 40)], coat)
            + blob([(40, 0), (150, 40), (196, 130), (210, 300), (110, 300), (90, 120)], dk, 0.45)
            + shape([(-44, -8), (44, -8), (0, 120)], CUFF, 4, off=False)
            + shape([(-12, 4), (12, 4), (18, 120), (0, 140), (-18, 120)], tiec, 3)
            + stroke([(-44, -8), (-80, 70), (-4, 150)], 4) + stroke([(44, -8), (80, 70), (4, 150)], 4)
            + lib.circ(-10, 190, 6, "#1E1A16", 0) + lib.circ(-10, 236, 6, "#1E1A16", 0))
    out.append('<clipPath id="narbody"><ellipse cx="0" cy="40" rx="246" ry="246"/></clipPath>')
    out.append(f'<g clip-path="url(#narbody)">{body}</g>')
    out.append(f'<circle cx="0" cy="40" r="250" fill="none" stroke="{I}" stroke-width="8"/>')
    # cổ + đầu (nhô ra khỏi vòng tròn)
    tilt = 3 * math.sin(t * 1.3) + (2.5 * math.sin(t * 4.2) if talking else 0)
    out.append(shape([(-26, 0), (-24, -40), (24, -40), (26, 0)], sk, 4))
    out.append(shape([(-44, -8), (44, -8), (30, 14), (-30, 14)], CUFF, 4, off=False))
    out.append(lib.g(face_front(who, "calm", talking, t), f"translate(0,-150) scale(0.82) rotate({tilt:.2f} 0 140)"))
    # tay TRÁI của nhân vật (bên phải màn hình) ôm sách
    bob = 4 * math.sin(t * 1.1)
    out.append(arm(150, 60, 120, 200 + bob, coat, w=40, hand=False, back=1))
    out.append(lib.g(lib.book_prop(0, 0, 0.9), f"translate(95,{235+bob:.1f})"))
    # tay PHẢI của nhân vật (bên trái màn hình) cầm bút, khoa theo nhịp nói
    if talking:
        hx = -135 - 25 * math.sin(t * 2.7); hy = 40 - 55 * abs(math.sin(t * 2.1)); pr = -25 - 25 * math.sin(t * 3.3)
    else:
        hx = -140 - 4 * math.sin(t); hy = 150; pr = -20
    out.append(arm(-150, 60, hx, hy, coat, w=40))
    out.append(lib.g(lib.pen_prop(0, 0, 1.1, pr), f"translate({hx-18:.1f},{hy+4:.1f}) scale(-1,1)"))
    return "".join(out)

# ---------------------------------------------------------------- CHÓ (cậu Vàng) — cùng nét vẽ minh họa
# Chó không nói được: cảm xúc dồn vào MẶT — tai, mày, mắt (mí, tròng, ánh nước), mõm, lưỡi, độ nghiêng đầu, đuôi.
DOG_MOOD = {
    #         tai(gần,xa)  mày: (nâng trong, nâng ngoài)  mắt            mõm        nghiêng đầu  đuôi
    "happy":   ((0, 6),    (2, 2),                         "smile",       "tongue",  -4,          "wag"),
    "calm":    ((4, 8),    (0, 0),                         "open",        "closed",   0,          "slow"),
    "curious": ((-8, 30),  (8, -2),                        "big",         "closed",  14,          "slow"),
    "love":    ((14, 18),  (4, 0),                         "half",        "smile",   -8,          "wag"),
    "sad":     ((30, 36),  (12, -6),                       "wet",         "down",     8,          "down"),
    "fear":    ((46, 52),  (14, 8),                        "white",       "tense",    4,          "tuck"),
    "whimper": ((40, 46),  (16, -4),                       "wet",         "whine",   10,          "tuck"),
    "sleep":   ((30, 34),  (0, 0),                         "closed",      "closed",   0,          "down"),
}
def _dog_face(hx, hy, col, dk, lt, mood, T, look=0.0):
    """Đầu chó nhìn sang +x, tâm (hx,hy). look: -1..1 liếc lên/xuống."""
    ears, brow, eye, mouth, tilt, _ = DOG_MOOD.get(mood, DOG_MOOD["calm"])
    o = []
    # tai: dựng nhọn, chóp hơi gập; xoay ra sau khi buồn/sợ (cụp sát đầu)
    for k, (ex0, cc) in enumerate(((hx - 30, dk), (hx - 4, col))):
        a = ears[k] + (3 * math.sin(T * 5 + k) if mood in ("happy", "curious") else 0)
        o.append(f'<g transform="rotate({a:.1f} {ex0 + 4} {hy - 30})">' + shape([(ex0 - 15, hy - 30), (ex0 - 4, hy - 70), (ex0 + 2, hy - 88), (ex0 + 10, hy - 74), (ex0 + 20, hy - 32)], cc, 3.5)
                 + (shape([(ex0 - 6, hy - 38), (ex0 + 1, hy - 74), (ex0 + 10, hy - 40)], "#E8B8A0", 0, off=False) if k == 1 else "") + '</g>')
    # sọ + mõm
    head = [(hx - 46, hy + 14), (hx - 44, hy - 24), (hx - 14, hy - 46), (hx + 24, hy - 40), (hx + 44, hy - 16), (hx + 82, hy - 4), (hx + 88, hy + 14), (hx + 70, hy + 30), (hx + 30, hy + 38), (hx - 14, hy + 42)]
    o.append(shape(head, col))
    o.append(blob([(hx + 30, hy + 2), (hx + 84, hy + 2), (hx + 82, hy + 26), (hx + 36, hy + 34), (hx + 18, hy + 20)], lt, 0.85))       # mõm sáng
    o.append(blob([(hx - 40, hy + 18), (hx - 10, hy + 40), (hx - 34, hy + 38)], lt, 0.5))                                              # má
    o.append(stroke([(hx + 24, hy - 18), (hx + 46, hy - 8)], 2.2, None, 0.5))                                                          # sống mũi
    # mũi: bóng, có lỗ mũi và đốm sáng
    o.append(lib.ell(hx + 84, hy + 4, 11, 8, "#1A1614", 2.5) + lib.circ(hx + 81, hy + 1, 2.5, "#FFFFFF", 0, 0.8))
    # mõm / miệng
    my = hy + 24
    if mouth == "tongue":
        op_ = 6 + 3 * abs(math.sin(T * 7))   # thở hổn hển vui
        o.append(shape([(hx + 22, my - 4), (hx + 70, my), (hx + 64, my + op_ + 8), (hx + 34, my + op_ + 6)], "#5E2A22", 3))
        o.append(shape([(hx + 44, my + 2), (hx + 62, my + 2), (hx + 64, my + op_ + 22), (hx + 50, my + op_ + 26), (hx + 42, my + op_ + 14)], "#E07A7A", 2.5))
        o.append(stroke([(hx + 52, my + 6), (hx + 53, my + op_ + 18)], 1.5, "#B04A4A", 0.7))
    elif mouth == "smile":
        o.append(stroke([(hx + 78, my - 6), (hx + 60, my + 2), (hx + 38, my - 2), (hx + 26, my - 10)], 3.2))
    elif mouth == "down":
        o.append(stroke([(hx + 78, my - 6), (hx + 60, my - 2), (hx + 40, my + 4), (hx + 28, my + 10)], 3.2))
        o.append(stroke([(hx + 30, my + 8), (hx + 22, my + 16)], 2.2, None, 0.6))
    elif mouth == "tense":
        o.append(stroke([(hx + 78, my - 6), (hx + 56, my), (hx + 30, my - 2)], 3.2) + stroke([(hx + 54, my + 1), (hx + 40, my)], 6, "#F4F0E4"))
    elif mouth == "whine":
        o.append(lib.ell(hx + 62, my + 2, 7, 5 + 2 * abs(math.sin(T * 6)), "#5E2A22", 2.5) + stroke([(hx + 78, my - 6), (hx + 68, my)], 3))
        for i in range(2):   # tiếng ư ử: nét sóng nhỏ thoát ra
            yy = my - 20 - i * 16
            o.append(stroke([(hx + 100 + i * 10, yy), (hx + 110 + i * 10, yy - 6), (hx + 120 + i * 10, yy), (hx + 130 + i * 10, yy - 6)], 2.2, None, 0.5 + 0.4 * abs(math.sin(T * 4 + i))))
    else:
        o.append(stroke([(hx + 78, my - 6), (hx + 60, my), (hx + 38, my - 2)], 3.2))
    # mắt (kiểu B: tròn, có ánh sáng) — vị trí, cỡ, mí theo cảm xúc
    ex, ey = hx + 6, hy - 10
    gy = 3 * look
    blink = (not getattr(lib, "STILL", False)) and math.sin(T * 1.7 + hx * 0.01) > 0.965
    if eye == "closed" or blink:
        o.append(stroke([(ex - 10, ey + 2), (ex, ey + 6), (ex + 10, ey + 2)], 3))
    elif eye == "smile":
        o.append(f'<path d="M{ex-11},{ey+4} Q{ex},{ey-10} {ex+11},{ey+4}" fill="none" stroke="{lib.INK}" stroke-width="4" stroke-linecap="round"/>')
    else:
        r = {"big": 12, "wet": 12, "white": 13, "half": 10, "open": 10}[eye]
        pr = {"white": 4.5, "big": 8, "wet": 8.5}.get(eye, 7)
        px = ex + (2 if eye != "white" else 4)
        o.append(lib.ell(ex, ey, r * 0.9, r, "#F8F2E6", 3))
        o.append(lib.circ(px, ey + 1 + gy, pr, "#2A1A12", 0) + lib.circ(px, ey + 1 + gy, pr * 0.55, lib.INK, 0))
        o.append(lib.circ(px + 2.5, ey - 3 + gy, 2.6, "#FFFFFF", 0))
        if eye == "wet":   # ánh nước: đốm sáng thứ hai + mí dưới ướt + giọt lệ lăn
            o.append(lib.circ(px - 3, ey + 5 + gy, 1.6, "#FFFFFF", 0, 0.9))
            o.append(stroke([(ex - 9, ey + 9), (ex, ey + 12), (ex + 9, ey + 9)], 2.5, "#9AC0D8", 0.9))
            if mood == "whimper" or math.sin(T * 0.9) > 0:
                k = (T * 0.35) % 1
                o.append(f'<path d="M{ex+4},{ey+12+26*k} q-4,7 0,10 q4,-3 0,-10z" fill="#B8D8EE" stroke="{lib.INK}" stroke-width="1.5" opacity="{0.9*(1-k):.2f}"/>')
        if eye == "half":   # mí sụp hiền: nhìn trìu mến
            o.append(shape([(ex - r, ey - r), (ex + r, ey - r), (ex + r, ey - 1), (ex - r, ey + 1)], col, 3, off=False))
        else:
            o.append(f'<path d="M{ex-r*0.9},{ey-1} A{r*0.9},{r} 0 0 1 {ex+r*0.9},{ey-1}" fill="none" stroke="{lib.INK}" stroke-width="3"/>')
    # mày (u lông mày chó): nâng đầu trong (phía mõm) khi buồn — mắt "cún con"
    bi, bo = brow
    o.append(stroke([(ex - 14, ey - 16 - bo), (ex - 2, ey - 20 - (bi + bo) / 2), (ex + 12, ey - 16 - bi)], 3.2, dk))
    return lib.g("".join(o), f"rotate({tilt} {hx} {hy + 20})")

def cho(x, y, s=1.0, flip=False, pose="stand", mood="happy", col="#D9A441", op=1, look=0.0):
    """Chó vàng ta. pose: stand | walk | eat | sit | lie | bound (nằm ngửa, bốn chân chụm lên trời bị trói) | head (cận mặt).
    mood: happy | calm | curious | love | sad | fear | whimper | sleep."""
    T = lib.T; dk = _mix(col, "#000000", 0.28); lt = _mix(col, "#FFFFFF", 0.4)
    tailk = DOG_MOOD.get(mood, DOG_MOOD["calm"])[5]
    wag = {"wag": 24 * math.sin(T * 14), "slow": 8 * math.sin(T * 3), "down": 2 * math.sin(T * 1.5), "tuck": 3 * math.sin(T * 9)}[tailk]
    o = []
    if pose == "head":   # cận mặt: chỉ đầu + cổ
        o.append(shape([(-90, 160), (-60, 40), (20, 30), (50, 160)], col))
        o.append(_dog_face(0, 0, col, dk, lt, mood, T, look))
        sx = -s if flip else s
        return lib.g("".join(o), f"translate({x},{y}) scale({sx},{s})", op)
    if pose == "bound":
        # nằm ngửa trên nền, lưng xuống đất, bụng sáng lên trên; bốn chân chụm lên trời, dây trói quấn quanh cổ chân
        twitch = 4 * math.sin(T * 7)
        o.append(stroke([(-108, -26), (-150, -14), (-168, -4)], 13, col) + stroke([(-108, -26), (-150, -14), (-168, -4)], 3.5))   # đuôi rũ
        # chân: đùi/cánh tay to từ thân, gập ở khớp, cẳng chân chụm vào giữa; bàn chân tròn bị buộc chung
        def leg(hipx, kx, ky, cc):
            return (shape([(hipx - 18, -70), (hipx + 18, -74), (kx + 13, ky + 4), (kx - 13, ky + 6)], cc, 3.5)
                    + shape([(kx - 12, ky + 6), (kx + 12, ky), (6 + twitch * 0.3, -168), (-8 + twitch * 0.3, -166)], cc, 3.5))
        o.append(leg(-66, -46, -122, dk) + leg(70, 44, -126, dk))       # chân xa (tối)
        o.append(shape([(-116, -14), (-110, -58), (-50, -84), (40, -86), (106, -62), (120, -22), (70, 0), (-70, 0)], col))
        o.append(blob([(-86, -50), (-30, -74), (40, -76), (94, -54), (40, -46), (-40, -44)], lt, 0.9))     # bụng ngửa lên
        o.append(leg(-44, -26, -112, col) + leg(48, 26, -118, col))     # chân gần
        for px in (-14, 0, 12, 24):                                     # bốn bàn chân chụm
            o.append(lib.ell(px - 4 + twitch * 0.3, -176, 11, 9, _mix(col, "#000000", 0.12), 3))
        for i, ry in enumerate((-160, -150)):   # dây thừng quấn bó cổ chân
            o.append(stroke([(-24, ry + 4), (-6, ry - 3), (14, ry + 3), (34, ry - 3)], 6, "#9A7A44") + stroke([(-24, ry + 4), (34, ry - 3)], 1.5, None, 0.6))
        o.append(stroke([(34, -154), (70, -176), (104, -170)], 4, "#9A7A44"))                                   # đầu dây thả lỏng
        # đầu ngoẹo ngửa sang phải, mặt hướng về người xem/lão Hạc
        o.append(lib.g(_dog_face(150, -78, col, dk, lt, mood, T, look), "rotate(-4 150 -50)"))
        sx = -s if flip else s
        return lib.g("".join(o), f"translate({x},{y}) scale({sx},{s})", op)
    hx, hy = 104, -168
    if pose == "eat": hx, hy = 140, -80
    if pose == "sit": hx, hy = 72, -214
    if pose == "lie": hx, hy = 118, -76
    if mood in ("sad", "fear", "whimper") and pose in ("stand", "walk"): hy += 22   # cúi đầu
    # đuôi
    tb = (-92, -132) if pose not in ("sit", "lie") else (-104, -40)
    up = {"wag": (40, 70), "slow": (30, 56), "down": (-34, -64)}.get(tailk)
    if tailk == "tuck":   # sợ: đuôi cụp hẳn, quặp vào giữa hai chân sau
        tp = [(tb[0] + 6, tb[1] + 4), (tb[0] - 6, tb[1] + 44), (tb[0] + 22, tb[1] + 74), (tb[0] + 50, tb[1] + 72)] if pose not in ("sit", "lie") else [tb, (tb[0] + 10, tb[1] + 24), (tb[0] + 60, tb[1] + 30)]
    else:
        tp = [tb, (tb[0] - 32, tb[1] - up[0]), (tb[0] - 12, tb[1] - up[1])]
    tail_svg = f'<g transform="rotate({wag:.1f} {tb[0]} {tb[1]})">' + stroke(tp, 15, _mix(col, "#000000", 0.1) if tailk == "tuck" else col) + stroke(tp, 3.5) + '</g>'
    if tailk != "tuck": o.append(tail_svg)
    # chân
    if pose in ("stand", "eat", "walk"):
        st = 12 * math.sin(T * 7) if pose == "walk" or (mood == "happy" and pose == "stand") else 0
        for lx, far in ((-80, True), (44, True), (-56, False), (70, False)):
            c2 = dk if far else col; d = (st if far else -st) * 0.5
            o.append(shape([(lx - 13, -100), (lx + 12, -100), (lx + 7 + d, -12), (lx + 18 + d, -8), (lx + 18 + d, 2), (lx - 8 + d, 2), (lx - 7 + d, -12)], c2, 3.5))
    elif pose == "sit":
        o.append(shape([(-60, -110), (20, -96), (24, -10), (-74, -4), (-90, -50)], dk, 3.5))
        for lx in (44, 70):
            o.append(shape([(lx - 12, -130), (lx + 12, -130), (lx + 9, -10), (lx + 20, -6), (lx + 20, 2), (lx - 12, 2)], col, 3.5))
    elif pose == "lie":
        o.append(shape([(40, -26), (170, -22), (172, -6), (40, -6)], col, 3.5))
    # thân
    if pose == "sit":
        body = [(-90, -40), (-80, -120), (-10, -180), (60, -214), (100, -184), (84, -110), (34, -24)]
    elif pose == "lie":
        body = [(-120, -18), (-110, -72), (-20, -90), (80, -86), (120, -56), (100, -8), (0, -4)]
    else:
        body = [(-104, -118), (-80, -160), (0, -156), (70, -170), (104, -146), (92, -100), (54, -86), (-20, -92), (-92, -92)]
    o.append(shape(body, col))
    o.append(blob([(p[0] * 0.8, p[1] * 0.5 - 10) for p in body[-4:]], lt, 0.5))
    if tailk == "tuck": o.append(tail_svg)   # đuôi cụp quặp giữa hai chân sau: vẽ đè lên thân cho thấy rõ
    if mood in ("fear", "whimper") and pose in ("stand", "sit"):   # run rẩy
        o = [f'<g transform="translate({1.5 * math.sin(T * 40):.1f},0)">' + "".join(o) + '</g>']
    o.append(_dog_face(hx, hy, col, dk, lt, mood, T, look))
    sx = -s if flip else s
    br = 1 + 0.015 * math.sin(T * (3 if mood == "happy" else 1.4))
    return lib.g("".join(o), f"translate({x},{y}) scale({sx},{s * br})", op)
