"""Dựng video phân cảnh có animation.
Dùng: python render.py <thu_muc_du_an> <off> <step>   (chạy 2 tiến trình: 0 2 và 1 2)
Thư mục dự án cần: script.py (SEG), shots.py (SHOTS), scenes_*.py (S = {câu_đầu: lambda: svg_body}),
tùy chọn anh/phan-canh/canh_NNN.png cho cảnh không có trong S (chỉ zoom).
Kết quả: <du_an>/video/cNNN.mp4 -> ghép bằng concat (xem SKILL.md)."""
import subprocess, os, sys, io, re, glob, importlib
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib
P = os.path.abspath(sys.argv[1]); sys.path.insert(0, P)
from script import SEG
from shots import SHOTS
S = {}
for f in sorted(glob.glob(os.path.join(P, "scenes_*.py"))):
    S.update(importlib.import_module(os.path.basename(f)[:-3]).S)
W, H, FPS, WPM = 1920, 1080, 15, int(os.environ.get("WPM", 220))
FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", 44)
sents = []
for s in SEG:
    for para in s[3].split("\n\n"):
        sents += [(s[0], x.strip()) for x in re.split(r'(?<=[.?!])\s+', para) if x.strip()]
def syl(t): return len(t.split())
def capimg(t):
    d = ImageDraw.Draw(Image.new('L', (1, 1))); out = []; cur = ''
    for w in t.split():
        x = (cur + ' ' + w).strip()
        if d.textlength(x, font=FONT) > 1560 and cur: out.append(cur); cur = w
        else: cur = x
    t = '\n'.join(out + [cur])
    bb = d.multiline_textbbox((0, 0), t, font=FONT, spacing=14, align="center"); tw, th = int(bb[2]-bb[0]), int(bb[3]-bb[1])
    im = Image.new('RGBA', (tw+70, th+56), (27, 23, 18, 200))
    ImageDraw.Draw(im).multiline_text((35-bb[0], 26-bb[1]), t, font=FONT, fill=(244, 234, 214, 255), spacing=14, align="center")
    return im
def shot_plan(n):
    a, b = SHOTS[n-1][0], SHOTS[n-1][1]; caps = []; t = 0.15
    for i in range(a, b+1):
        txt = sents[i-1][1]; d = syl(txt)/WPM*60; parts = [txt]
        if len(txt) >= 110:
            parts = []; cur = ''
            for p in re.split(r'(?<=[,:])\s+', txt):
                if cur and len(cur)+len(p) > 100: parts.append(cur); cur = p
                else: cur = (cur+' '+p).strip()
            parts.append(cur)
        for p in parts:
            dd = d*syl(p)/syl(txt); caps.append((p, t, t+dd)); t += dd
    return caps, t+0.25
def render(n):
    caps, dur = shot_plan(n); a = SHOTS[n-1][0]; seg = sents[a-1][0]
    first = n == 1 or sents[SHOTS[n-2][1]-1][0] != seg; last = n == len(SHOTS) or sents[SHOTS[n][0]-1][0] != seg
    z0, z1 = (1.08, 1.0) if "lùi" in SHOTS[n-1][5] else (1.0, 1.08)
    ims = [(capimg(p), x, y) for p, x, y in caps]
    static = None if a in S else Image.open(os.path.join(P, f"anh/phan-canh/canh_{n:03d}.png")).convert('RGB')
    N = int(round(dur*FPS)); out = os.path.join(P, "video", f"c{n:03d}"); tmp = out+".tmp.mp4"
    p = subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-r','30','-c:v','libx264','-crf','24','-preset','veryfast','-pix_fmt','yuv420p',tmp], stdin=subprocess.PIPE)
    dark = Image.new('RGB', (W, H), (14, 12, 10))
    for i in range(N):
        t = i/FPS; z = z0+(z1-z0)*(i/max(1, N-1)); lib.T = t+n*0.37
        if static is not None:
            SW, SH = static.size; cw, ch = SW/z, SH/z; x0, y0 = (SW-cw)/2, (SH-ch)/2
            fr = static.transform((W, H), Image.EXTENT, (x0, y0, x0+cw, y0+ch), Image.BILINEAR)
        else:
            svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 1280 720"><rect width="1280" height="720" fill="{lib.PAPER}"/>'
                   f'<g transform="translate(640 360) scale({z}) translate(-640 -360)">{S[a]()}</g></svg>')
            fr = Image.open(io.BytesIO(subprocess.run(['rsvg-convert'], input=svg.encode(), capture_output=True, check=True).stdout)).convert('RGB')
        for im, x, y in ims:
            if x <= t <= y: fr.paste(im, ((W-im.width)//2, H-im.height-60), im); break
        f = min(1.0, t/0.4 if first else 1, (dur-t)/0.4 if last else 1)
        if f < 1: fr = Image.blend(dark, fr, max(0, f))
        p.stdin.write(fr.tobytes())
    p.stdin.close(); assert p.wait() == 0; os.rename(tmp, out+".mp4")
def still(n, path):
    """Xuất ảnh tĩnh 2560x1440 của cảnh n (để duyệt / lưu thư mục anh)."""
    a = SHOTS[n-1][0]; lib.T = 0
    open(path[:-4]+".svg", "w").write(lib.svg(S[a]()))
    subprocess.run(['rsvg-convert', path[:-4]+".svg", '-o', path], check=True); os.remove(path[:-4]+".svg")
if __name__ == '__main__':
    os.makedirs(os.path.join(P, "video"), exist_ok=True)
    if sys.argv[2] == "stills":
        os.makedirs(os.path.join(P, "anh/phan-canh"), exist_ok=True)
        for n in range(1, len(SHOTS)+1):
            if SHOTS[n-1][0] in S: still(n, os.path.join(P, f"anh/phan-canh/canh_{n:03d}.png"))
    else:
        off, step = int(sys.argv[2]), int(sys.argv[3])
        for n in range(1+off, len(SHOTS)+1, step):
            if not os.path.exists(os.path.join(P, "video", f"c{n:03d}.mp4")): render(n)
