import sys, io, subprocess, os; _d=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(_d,'..','..','scripts')); sys.path.insert(0,_d)
import lib, vgfig, styles
from PIL import Image
st=sys.argv[1]; vgfig.FACE="simple"; vgfig.TEXTURE=(st=="vg_tho")
from nhanvat_scenes import F
for k in ["1_laohac_cauvang","2_laohac_khoc"]:
    v=F[k]; lib.T=0.7
    svg=lib.svg(v["svg"]()).replace('width="2560" height="1440"','width="1920" height="1080"')
    im=Image.open(io.BytesIO(subprocess.run(['rsvg-convert'],input=svg.encode(),capture_output=True,check=True).stdout)).convert('RGB')
    out = styles.vg_tho(im,v["vortices"],v["stars"]) if st=="vg_tho" else styles.STYLES[st](im)
    out.save(f'st_{st}_{k[0]}.png')
