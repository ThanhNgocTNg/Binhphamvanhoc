import sys, io, subprocess; import os; _d=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(_d,'..','..','scripts')); sys.path.insert(0,_d)
import lib, vangogh
from PIL import Image
from nhanvat_scenes import F
flat = len(sys.argv)>2
for k in sys.argv[1].split(','):
    v=F[k]; lib.T=0.7
    svg=lib.svg(v["svg"]()).replace('width="2560" height="1440"','width="1920" height="1080"')
    im=Image.open(io.BytesIO(subprocess.run(['rsvg-convert'],input=svg.encode(),capture_output=True,check=True).stdout)).convert('RGB')
    if flat: im.save(f'flat_{k}.png'); continue
    p=vangogh.Painter(im,v["vortices"],v["stars"],seed=3,spacing=7,length=(10,22),width=(4,7),ink_col=(30,42,96))
    p.frame(0.7).save(f'{k}.png')
