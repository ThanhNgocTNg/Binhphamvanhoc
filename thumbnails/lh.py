import sys; sys.path.insert(0, '/home/claude/thumbs'); from base import *
sys.path.insert(0, '/home/claude/lh'); import os; os.chdir('/home/claude/lh')
from helpers import *; import minhhoa as M, script
lib.SCENE = "thumb"; TOD_MAP["thumb"] = "dusk"
body = (bg_lang("dusk", house_x=None) + glow(900, 300, 420, "#FFC880", 0.25)
        + figure(880, 960, 1.75, "lao", "cry", "bust", nod=12)
        + M.cho(1150, 640, 1.05, flip=True, pose="head", mood="whimper", look=-0.5)
        + bat(660, 700, 1.3) + SH([(560, 690), (610, 684), (614, 712), (562, 716)], "#E2D6B4", 3))
im = compose(raster(body, script.GRADE), "LÃO HẠC", "CÓ TIỀN MÀ VẪN CHẾT?", sub="Nam Cao · 1943")
im.save('/home/claude/thumbs/Lao Hac - Thumbnail.jpg', quality=92)
