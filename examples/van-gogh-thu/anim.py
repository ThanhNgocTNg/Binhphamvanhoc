import sys, io, subprocess, os; import os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','scripts')); sys.path.insert(0,'.')
import lib, vangogh
from PIL import Image
from bases import B
k=sys.argv[1]; dur=float(sys.argv[2]); FPS=15; v=B[k]
def base(t):
    lib.T=t; svg=lib.svg(v["svg"]()).replace('width="2560" height="1440"','width="1920" height="1080"')
    return Image.open(io.BytesIO(subprocess.run(['rsvg-convert'],input=svg.encode(),capture_output=True,check=True).stdout)).convert('RGB')
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r',str(FPS),'-i','-','-r','30','-vf','fade=t=in:d=0.5,fade=t=out:st=%f:d=0.5'%(dur-0.5),'-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p',f'{k}.mp4'],stdin=subprocess.PIPE)
for i in range(int(dur*FPS)):
    t=i/FPS; pt=vangogh.Painter(base(t),v["vortices"],v["stars"],seed=3)
    p.stdin.write(pt.frame(t).tobytes())
p.stdin.close(); p.wait()
