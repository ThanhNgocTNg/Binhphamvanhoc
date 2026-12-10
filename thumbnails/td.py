import sys; sys.path.insert(0, '/home/claude/thumbs'); from base import *
sys.path.insert(0, '/home/claude/td'); import os; os.chdir('/home/claude/td')
from helpers import *; import minhhoa as M, script
lib.SCENE = "thumb"; TOD_MAP["thumb"] = "night"
body = (trong_nha_tranh("night", lamp=False, door=False, bep_=False) + lib.rect(0, 0, 1280, 720, "#000000", 0, 0.35)
        + den_dau(1180, 560, 1.4, True) + glow(1180, 470, 380, "#FFB050", 0.45)
        + figure(840, 980, 1.85, "chidau", "angry", "bust")
        + glow(700, 420, 260, "#E05A30", 0.18))
im = compose(raster(body, script.GRADE), "TẮT ĐÈN", "BÁN CON ĐỂ NỘP SƯU", sub="Ngô Tất Tố · 1937")
im.save('/home/claude/thumbs/Tat Den - Thumbnail.jpg', quality=92)
