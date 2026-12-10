import sys, io, subprocess, os
sys.path.insert(0, '/home/claude/binhphamvanhoc/scripts'); sys.path.insert(0, '/home/claude/cln')
import lib, styles; lib.ROUND = 16; lib.STILL = True; lib.T = 3.0; lib.TL = 3.0
from PIL import Image
import script, sketch
os.makedirs('anh/phac-thao', exist_ok=True); ims = []
only = sys.argv[2:] 
for k, f in sketch.K.items():
    if only and k not in only: continue
    lib.SCENE = 0
    sv = lib.svg(f()).replace('<rect', '<style>*{stroke-linejoin:round;stroke-linecap:round}</style><rect', 1)
    im = Image.open(io.BytesIO(subprocess.run(['rsvg-convert', '-w', '1920', '-h', '1080'], input=sv.encode(), capture_output=True, check=True).stdout)).convert('RGB')
    im = styles.tron(im, seed=5, t=0, **script.GRADE); p = f'anh/phac-thao/{k}.png'; im.save(p); ims.append(im)
rows = (len(ims) + 1) // 2
sh = Image.new('RGB', (2 * 960, rows * 540), (20, 20, 20))
for i, im in enumerate(ims): sh.paste(im.resize((960, 540)), ((i % 2) * 960, (i // 2) * 540))
sh.save(sys.argv[1], quality=88)
