# Phác thảo 5 cảnh tiêu biểu — Cơn mưa vô hình (chờ người dùng duyệt)
from helpers import *
import lib

def A_hien_truong_mua():
    """Đêm mưa, hành lang chung cư: cửa 305 dán băng phong tỏa. Reiko ghi chép (tay phải bút, tay trái sổ), Kikuta rọi đèn pin vào cửa."""
    return (rect(0, 0, 1280, 720, "#1E2436") + rect(0, 0, 1280, 120, "#161A28") + rain(40, "#8AA4C4")
            + rect(0, 120, 1280, 440, "#2C3346") + "".join(rect(x, 150, 8, 410, "#262C3E", 0) for x in range(100, 1280, 240))
            + glow(640, 130, 60, "#FFE0A0", 0.9) + cone(640, 130, 60, 520, 430, "#FFD9A0", 0.2)
            + rect(0, 560, 1280, 160, "#262A38") + puddles(600, 4, 3)
            + apt_door(700, 560, 0.25) + police_lights(1180, 140) + glow(1180, 300, 260, "#2A6AFF", 0.18, 120)
            + figure(330, 690, 0.8, "reiko", "focus", "stand", arms=[(30, 40, 46, 104, "pen"), (40, 40, 66, 132, "notebook")])
            + figure(1030, 690, 0.8, "kikuta", "stern", "stand", flip=True, arms=[(40, 40, 100, 100, "flashlight")])
            + marker(560, 640, 1) + marker(840, 650, 2)
            + label(1040, 60, "Nakano · 2 giờ sáng", 26))

def B_lenh_cam():
    """Văn phòng cấp trên, mưa ngoài cửa kính. Imaizumi ngồi sau bàn, tay đặt lên tờ hồ sơ YANAI đóng dấu đỏ; Reiko đứng thẳng, nghiêm."""
    return (rect(0, 0, 1280, 720, "#283042") + rect(760, 80, 440, 320, "#1A2236", 6) + "".join(line(780 + i * 60, 90, 760 + i * 60, 390, 3, "#5A7090") for i in range(8))
            + rect(760, 80, 440, 320, "none", 6) + line(980, 80, 980, 400, 6, "#3A4258")
            + rect(0, 520, 1280, 200, "#222838") 
            + figure(330, 560, 0.85, "imaizumi", "stern", "sit", arms=[(40, 40, 140, 110, "open")])
            + desk(180, 500, 420) + rect(200, 470, 30, 30, "#2A2A30", 3) + line(215, 470, 236, 420, 5, "#2A2A30") + glow(240, 416, 40, "#FFE7B0", 0.7)
            + rect(400, 470, 130, 34, "#F2EEE4", 3) + text(465, 495, "YANAI", 22, INK, bold=True) + line(405, 498, 525, 474, 5, "#C0392B")
            + figure(860, 700, 0.95, "reiko", "stern", "stand", flip=True)
            + label(960, 40, "Lệnh: không được điều tra", 26, "#E8DCC0", "#7A1E1E"))

def C_quan_bar():
    """Quán bar nhỏ đêm mưa: Reiko và Makita ngồi cạnh quầy, mỗi người cầm một ly; mưa chảy trên ô kính phía sau."""
    streaks = "".join(line(880 + (i * 47) % 320, 100 + ((i * 31 + tt() * 160) % 220), 876 + (i * 47) % 320, 130 + ((i * 31 + tt() * 160) % 220), 3, "#7A90B0") for i in range(18))
    return (bar_room() + rect(860, 90, 360, 260, "#1A2236", 6) + streaks + glow(1040, 220, 120, "#E0306A", 0.25) + rect(860, 90, 360, 260, "none", 6)
            + glow(640, 300, 260, "#FFC890", 0.25)
            + figure(470, 640, 0.9, "reiko", "think", "sit_high", arms=[(30, 40, 120, 70, "cup")])
            + figure(830, 640, 0.95, "makita", "calm", "sit_high", flip=True, arms=[(30, 40, 110, 76, "cup")])
            + rect(560, 430, 160, 250, "#4A2A22", 4) + rect(540, 420, 200, 26, "#6A3A2A", 4))

def D_vay_bat():
    """Đêm mưa vây bắt: Kikuta còng Kawakami; Makita khuỵu xuống, Reiko quỳ bên đỡ vai. Không máu."""
    return (tokyo_night(True) + police_lights(200, 470) + police_lights(1100, 480) + glow(640, 600, 420, "#FF2A3A", 0.15, 90) + puddles(620, 6, 7)
            + figure(250, 690, 0.85, "kawakami", "angry", "stand", arms=[(30, 40, 40, 120, "fist")]) + cuffs(300, 590, 0.6)
            + figure(420, 690, 0.85, "kikuta", "stern", "stand", flip=True, arms=[(40, 40, 100, 110, "fist")])
            + figure(760, 690, 0.85, "makita", "tired", "kneel", flip=True)
            + figure(960, 690, 0.85, "reiko", "fear", "kneel", flip=True, arms=[(40, 40, 150, 40, "open")]))

def E_mua_tanh():
    """Bình minh sau mưa: Reiko đứng dưới mái hiên, chiếc ô đã khép trong tay; vũng nước phản chiếu trời hửng."""
    return (sky(False, "#C89A7A") + buildings(560) + rect(0, 560, 1280, 160, "#5A5A6A") + puddles(600, 5, 11)
            + glow(1000, 380, 300, "#FFD9A0", 0.35) + eaves(120)
            + figure(620, 690, 1.0, "reiko", "calm", "stand", arms=[(30, 40, 50, 140, "fist")])
            + g(umbrella(0, 0, 0.9, "#7A2A34", False), "translate(672,474) rotate(180)"))

K = {"A_hien_truong_mua": A_hien_truong_mua, "B_lenh_cam": B_lenh_cam, "C_quan_bar": C_quan_bar, "D_vay_bat": D_vay_bat, "E_mua_tanh": E_mua_tanh}
