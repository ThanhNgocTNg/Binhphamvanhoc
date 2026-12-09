# Các cảnh đã duyệt ở bước phác thảo (09/12/2026) — ghi đè lên bản cũ
from helpers import *
import sketch
S = {3: sketch.K["A_ho_rang_sang"], 21: sketch.K["B_phong_lam_viec_dem"], 70: sketch.K["C_live_house"],
     45: sketch.K["D_gantetsu_bar"], 61: sketch.K["E_hem_mua"]}
VG = {}

# Hiện trường hồ Mizumoto lúc rạng sáng: pháp y Kokuoku khám nghiệm bọc bạt, Reiko ghi chép (tay phải cầm bút, tay trái cầm sổ),
# Kikuta rọi đèn pin. Không máu, không vết thương — chỉ bọc bạt buộc dây và một bàn tay tái thò ra.
S[35] = lambda: (pond(None, True)
    + "".join(ell(x, 440, 90, 55, "#1E2E24", 4) for x in (90, 220, 1150, 1260))
    + tape(470) + police_lights(1120, 410) + glow(1100, 560, 300, "#FF2A3A", 0.22, 60)
    + streetlamp(150, 700, 1.0) + shade(620, 610, 300, 0.35, ry=90)
    + bundle(640, 612, 1.25) + hand_out(560, 655)
    + marker(470, 650, 1) + marker(820, 685, 2) + marker(880, 628, 3)
    + camera_flash(600, 560)
    + figure(270, 700, 0.74, "reiko", "focus", "stand", arms=[(30, 40, 46, 104, "pen"), (40, 40, 66, 132, "notebook")])
    + figure(890, 690, 0.72, "kokuoku", "think", "squat", flip=True, arms=[(40, 40, 150, 150, "glove"), (40, 40, 130, 170, "glove")])
    + figure(1110, 700, 0.74, "kikuta", "stern", "stand", flip=True, arms=[(40, 40, 100, 120, "flashlight")])
    + label(1000, 80, "Công viên Mizumoto · rạng sáng", 26))
