import sys, io, subprocess; sys.path.insert(0,'.')
import scenes_a, scenes_b, scenes_c, lib
from shots import SHOTS
from PIL import Image, ImageDraw
S={**scenes_a.S, **scenes_b.S, **scenes_c.S}
ims=[]; errs=[]
for n,(a,*_) in enumerate(SHOTS,1):
    lib.T=1.5
    try:
        svg=lib.svg(S[a]()).replace('width="2560" height="1440"','width="320" height="180"')
        im=Image.open(io.BytesIO(subprocess.run(['rsvg-convert'],input=svg.encode(),capture_output=True,check=True).stdout)).convert('RGB')
    except Exception as e:
        errs.append((n,a,repr(e)[:200])); im=Image.new('RGB',(320,180),(255,0,0))
    ImageDraw.Draw(im).text((4,2),f"{n}:{a}",fill=(255,255,0)); ims.append(im)
for k in range(0,len(ims),35):
    part=ims[k:k+35]; sh=Image.new('RGB',(320*5,180*7))
    for i,im in enumerate(part): sh.paste(im,((i%5)*320,(i//5)*180))
    sh.save(f'sheet{k//35}.jpg',quality=85)
print(errs)
