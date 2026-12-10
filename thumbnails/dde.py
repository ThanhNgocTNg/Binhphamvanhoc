import sys; sys.path.insert(0, '/home/claude/thumbs'); from base import *
sys.path.insert(0, '/home/claude/dde'); import os; os.chdir('/home/claude/dde')
from helpers import *; import minhhoa as M, script
lib.SCENE = "thumb"
try: TOD_MAP["thumb"] = "night"
except NameError: pass
body = (pond(True) + lib.rect(0, 0, 1280, 720, "#000814", 0, 0.3)
        + tarp(1040, 650, 1.2) + glow(1040, 600, 260, "#3A6AC0", 0.35)
        + glow(840, 380, 320, "#C0304A", 0.22) + figure(840, 960, 1.7, "reiko", "stern", "bust", flip=True)
        + strawberry(1170, 230, 1.3) + glow(1170, 230, 130, "#E0306A", 0.45))
im = compose(raster(body, script.GRADE), "DÂU ĐÊM", "AI ĐANG XEM?", title_col="#FF4A5E", sub="Strawberry Night · Honda Tetsuya")
im.save('/home/claude/thumbs/Dau Dem - Thumbnail.jpg', quality=92)
