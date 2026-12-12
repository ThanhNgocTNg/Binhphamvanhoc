"""Dựng video phân cảnh có animation.
Dùng: python render.py <thu_muc_du_an> <off> <step>   (chạy 2 tiến trình: 0 2 và 1 2)
Thư mục dự án cần: script.py (SEG), shots.py (SHOTS), scenes_*.py (S = {câu_đầu: lambda: svg_body}),
tùy chọn anh/phan-canh/canh_NNN.png cho cảnh không có trong S (chỉ zoom).
Kết quả: <du_an>/video/cNNN.mp4 -> ghép bằng concat (xem SKILL.md)."""
import json, subprocess, os, sys, io, re, glob, importlib
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib
P = os.path.abspath(sys.argv[1]); sys.path.insert(0, P)
import script as _scriptmod
from script import SEG
GRADE = getattr(_scriptmod, "GRADE", {})  # tông màu riêng của tác phẩm (dùng với STYLE=tron)
from shots import SHOTS
S = {}
for f in sorted(glob.glob(os.path.join(P, "scenes_*.py"))):
    S.update(importlib.import_module(os.path.basename(f)[:-3]).S)
VD = os.environ.get("VIDDIR", "video")   # thư mục clip (đổi khi dựng thử)
STYLE = os.environ.get("STYLE", "tron")   # flat | tron (nét tròn vẽ tay, mặc định từ 09/12/2026) | vg_tho | dongho | sonmai | bieuhien
W, H, WPM = 1920, 1080, int(os.environ.get("WPM", 220))
FPS = int(os.environ.get("FPS", 15 if STYLE in ("flat", "tron") else 10))
# Phủ nét cọ ở 1080p gốc cho nét sắc; PAINT_RES=720 để dựng nháp nhanh gấp đôi (mềm hơn khi phóng)
PW, PH = (1280, 720) if (STYLE != "flat" and os.environ.get("PAINT_RES") == "720") else (W, H)
VG = {}
for f in sorted(glob.glob(os.path.join(P, "scenes_*.py"))):
    VG.update(getattr(importlib.import_module(os.path.basename(f)[:-3]), "VG", {}))
def stylize_keep_text(fr, svg, a, n, t):
    """Phủ nét cọ lên nền không chữ, rồi dán lại chữ sắc nét (chữ màu không bị nét cọ che)."""
    import numpy as np
    from scipy import ndimage as ndi
    if "<text" not in svg: return stylize(fr, a, n, t)
    bare = re.sub(r"<text[^>]*>.*?</text>", "", svg, flags=re.S)
    bg = Image.open(io.BytesIO(subprocess.run(['rsvg-convert'], input=bare.encode(), capture_output=True, check=True).stdout)).convert('RGB')
    A = np.asarray(fr).astype(int); B = np.asarray(bg).astype(int)
    m = ndi.binary_dilation(np.abs(A - B).sum(2) > 40, iterations=1)
    out = stylize(bg, a, n, t)
    big = fr.resize(out.size, Image.LANCZOS)
    mk = Image.fromarray((m * 255).astype(np.uint8)).resize(out.size, Image.BILINEAR)
    out.paste(big, (0, 0), mk)
    return out
if STYLE == "tron":
    lib.ROUND = float(os.environ.get("ROUND", "16"))
SVG_CSS = '<style>*{stroke-linejoin:round;stroke-linecap:round}</style>' if STYLE == "tron" else ""
def stylize(fr, a, n, t):
    if STYLE == "flat": return fr
    import styles
    v = VG.get(a, {})
    vort = v.get("vortices", [(330, 120, 200, 1), (930, 150, 220, -1)]); stars = v.get("stars", [])
    if STYLE == "vg_tho": out = styles.vg_tho(fr, vort, stars, seed=n, t=t)
    elif STYLE == "tron": out = styles.tron(fr, seed=n, t=t, **GRADE)
    else: out = styles.STYLES[STYLE](fr, seed=n, t=t)
    return out.resize((W, H), Image.LANCZOS) if out.size != (W, H) else out
BURN = os.environ.get("BURN_CAPTIONS") == "1"
NARR = os.environ.get("NARRATOR", "on") != "none"  # người dẫn chuyện ở đoạn bình phẩm / kết  # mặc định: phụ đề ghép sau bằng file .ass
FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", 44)
sents = []
for s in SEG:
    for para in s[3].split("\n\n"):
        sents += [(s[0], x.strip()) for x in re.split(r'(?<=[.?!])\s+', para) if x.strip()]
def syl(t): return len(t.split())
def capimg(t):
    """Chữ trắng viền đen, không nền (chỉ dùng khi BURN_CAPTIONS=1)."""
    d = ImageDraw.Draw(Image.new('L', (1, 1))); out = []; cur = ''
    for w in t.split():
        x = (cur + ' ' + w).strip()
        if d.textlength(x, font=FONT) > 1560 and cur: out.append(cur); cur = w
        else: cur = x
    t = '\n'.join(out + [cur])
    bb = d.multiline_textbbox((0, 0), t, font=FONT, spacing=14, align="center", stroke_width=4); tw, th = int(bb[2]-bb[0]), int(bb[3]-bb[1])
    im = Image.new('RGBA', (tw+20, th+20), (0, 0, 0, 0))
    ImageDraw.Draw(im).multiline_text((10-bb[0], 10-bb[1]), t, font=FONT, fill=(255, 255, 255, 255), spacing=14, align="center", stroke_width=4, stroke_fill=(0, 0, 0, 255))
    return im
SEGKIND = {s[0]: s[1] for s in SEG}
def is_comment(n):
    k = SEGKIND.get(sents[SHOTS[n-1][0]-1][0], "")
    if not NARR: return False
    if k.startswith("Bình") or k.startswith("Kết"): return True
    a, b = SHOTS[n-1][0], SHOTS[n-1][1]   # lời chào của kênh
    return any("Chào mừng các bạn" in sents[i-1][1] for i in range(a, b+1))
# ---- Giọng đọc thật: <du_an>/voice/timing.json (từ voice_align.py) → thời lượng cảnh + phụ đề khớp từng câu
_TF = os.path.join(P, "voice", "timing.json")
TIMING = json.load(open(_TF)) if os.path.exists(_TF) and os.environ.get("VOICE", "on") != "off" else None
def _split_caps(txt):
    if len(txt) < 110: return [txt]
    parts = []; cur = ''
    for p in re.split(r'(?<=[,:])\s+', txt):
        if cur and len(cur)+len(p) > 100: parts.append(cur); cur = p
        else: cur = (cur+' '+p).strip()
    parts.append(cur); return parts
def _shot_edges():
    """Mốc đầu/cuối mỗi cảnh (giây, làm tròn theo khung hình) trên trục thời gian giọng đọc."""
    T = TIMING; edges = [0.0]
    for k in range(1, len(SHOTS)):
        a = SHOTS[k][0]; edges.append((T[a-2][1] + T[a-1][0]) / 2)
    edges.append(T[-1][1] + 1.5)
    return [round(e*FPS)/FPS for e in edges]
def shot_plan(n):
    if TIMING:
        E = _shot_edges(); t0, t1 = E[n-1], E[n]; a, b = SHOTS[n-1][0], SHOTS[n-1][1]; caps = []
        for i in range(a, b+1):
            s, e = TIMING[i-1]; txt = sents[i-1][1]; nxt = TIMING[i][0] if i < len(TIMING) else e + 1.0
            e2 = min(nxt, e + 0.35); parts = _split_caps(txt); tot = sum(syl(p) for p in parts); u = s
            for p in parts:
                d = (e - s) * syl(p) / tot; caps.append((p, u - t0, (u + d if p is not parts[-1] else e2) - t0)); u += d
        return caps, t1 - t0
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
    N = int(round(dur*FPS)); out = os.path.join(P, VD, f"c{n:03d}"); tmp = out+".tmp.mp4"
    p = subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-r','30','-c:v','libx264','-crf','24','-preset','veryfast','-pix_fmt','yuv420p',tmp], stdin=subprocess.PIPE)
    dark = Image.new('RGB', (W, H), (14, 12, 10))
    for i in range(N):
        t = i/FPS; z = z0+(z1-z0)*(i/max(1, N-1)); lib.T = t+n*0.37; lib.TL = t; lib.SCENE = a
        if static is not None:
            SW, SH = static.size; cw, ch = SW/z, SH/z; x0, y0 = (SW-cw)/2, (SH-ch)/2
            fr = static.transform((W, H), Image.EXTENT, (x0, y0, x0+cw, y0+ch), Image.BILINEAR)
        else:
            nar = ""
            if is_comment(n):
                talking = any(x <= t <= y for _, x, y in caps)
                sl = 0.0
                if first: sl = max(sl, 1 - min(1, t / 0.6))
                if last: sl = max(sl, 1 - min(1, (dur - t) / 0.6))
                nar = lib.narrator(t + n * 0.37, talking, sl * sl)
            svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{PW}" height="{PH}" viewBox="0 0 1280 720">{SVG_CSS}<rect width="1280" height="720" fill="{lib.PAPER}"/>'
                   f'<g transform="translate(640 360) scale({z}) translate(-640 -360)">{S[a]()}</g>{nar}</svg>')
            fr = Image.open(io.BytesIO(subprocess.run(['rsvg-convert'], input=svg.encode(), capture_output=True, check=True).stdout)).convert('RGB')
            if STYLE != "flat":
                fr = stylize_keep_text(fr, svg, a, n, t)
        if BURN:
            for im, x, y in ims:
                if x <= t <= y: fr.paste(im, ((W-im.width)//2, H-im.height-60), im); break
        f = min(1.0, t/0.4 if first else 1, (dur-t)/0.4 if last else 1)
        if f < 1: fr = Image.blend(dark, fr, max(0, f))
        p.stdin.write(fr.tobytes())
    p.stdin.close(); assert p.wait() == 0; os.rename(tmp, out+".mp4")
def still(n, path):
    """Xuất ảnh tĩnh 2560x1440 của cảnh n (để duyệt / lưu thư mục anh)."""
    a = SHOTS[n-1][0]
    mid = min(6.0, clip_durations()[n-1] * 0.7) if 'clip_durations' in globals() else 4.0
    lib.T = mid + n * 0.37; lib.TL = mid; lib.SCENE = a; lib.STILL = True   # khung giữa cảnh: các chi tiết hiện dần đã hiện đủ
    body = S[a]() + (lib.narrator(lib.T, True) if is_comment(n) else "")
    open(path[:-4]+".svg", "w").write(lib.svg(body))
    subprocess.run(['rsvg-convert', path[:-4]+".svg", '-o', path], check=True); os.remove(path[:-4]+".svg")
    if STYLE != "flat":
        sv = lib.svg(body).replace('width="2560" height="1440"', f'width="{PW}" height="{PH}"').replace('<rect', SVG_CSS + '<rect', 1)
        im = Image.open(io.BytesIO(subprocess.run(['rsvg-convert'], input=sv.encode(), capture_output=True, check=True).stdout)).convert('RGB')
        stylize_keep_text(im, sv, a, n, 0.0).resize((2560, 1440), Image.LANCZOS).save(path)
def clip_durations():
    return [int(round(shot_plan(n)[1]*FPS))/FPS for n in range(1, len(SHOTS)+1)]
def ass_time(x):
    h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f"{h}:{m:02d}:{s:05.2f}"
def write_ass(path):
    head = ("[Script Info]\nScriptType: v4.00+\nPlayResX: 1920\nPlayResY: 1080\nWrapStyle: 0\n\n[V4+ Styles]\n"
            "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
            "Style: Default,DejaVu Serif,50,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,4.5,0,2,160,160,70,1\n"
            "Style: Watermark,DejaVu Sans,66,&HA0FFFFFF,&HA0FFFFFF,&HC8000000,&HFF000000,-1,0,0,0,100,100,1,0,1,1.5,0,2,0,0,190,1\n\n"
            "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
    lines = []; t0 = 0
    total = sum(clip_durations())
    if os.environ.get("WATERMARK", "on") != "none":   # chữ mờ tên kênh suốt video, giữa khung, ngay trên vùng phụ đề
        lines.append(f"Dialogue: 0,{ass_time(0)},{ass_time(total + 1)},Watermark,,0,0,0,,{os.environ.get('WATERMARK_TEXT', 'Bình phẩm văn học')}")
    for n, dur in enumerate(clip_durations(), 1):
        for p, a, b in shot_plan(n)[0]:
            ml = 520 if is_comment(n) else 0
            lines.append(f"Dialogue: 1,{ass_time(t0+a)},{ass_time(t0+b)},Default,,{ml},0,0,,{p}")
        t0 += dur
    open(path, "w", encoding="utf-8").write(head + "\n".join(lines) + "\n")
def finish(name, clipdir="video"):
    import sfx
    durs = clip_durations()
    log = sfx.build(SHOTS, durs, os.path.join(P, "sfx.wav"), real_dirs=[os.path.join(P, "sfx")])
    write_ass(os.path.join(P, "subs.ass"))
    lst = os.path.join(P, "list.txt")
    open(lst, "w").write("".join(f"file '{os.path.join(P, clipdir, f'c{n:03d}.mp4')}'\n" for n in range(1, len(SHOTS)+1)))
    out = os.path.join(P, name + ".mp4")
    aud = os.path.join(P, 'sfx.wav')
    if TIMING:   # trộn giọng đọc (to, rõ) với hiệu ứng (nhỏ lại, tự hạ thêm khi đang có lời)
        aud = os.path.join(P, 'mix.wav')
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',os.path.join(P,'sfx.wav'),'-i',os.path.join(P,'voice','voice.wav'),
                        '-filter_complex','[1:a]aresample=44100,pan=stereo|c0=c0|c1=c0,asplit=2[v][vk];[0:a]aresample=44100,volume=0.55[s];'
                        '[s][vk]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[sd];[v][sd]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.95[o]',
                        '-map','[o]',aud], check=True)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',lst,'-i',aud,
                    '-vf',f"subtitles={os.path.join(P,'subs.ass')}",'-map','0:v','-map','1:a','-c:v','libx264','-crf','23','-preset','veryfast',
                    '-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest',out], check=True)
    return out, log
if __name__ == '__main__':
    os.makedirs(os.path.join(P, VD), exist_ok=True)
    if sys.argv[2] == "finish":
        out, log = finish(sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else "video")
        print(out, len(log), "hiệu ứng")
        sys.exit()
    if sys.argv[2] == "stills":
        od = os.environ.get("OUT") or os.path.join(P, "anh/phan-canh"); os.makedirs(od, exist_ok=True)
        only = {int(v) for v in os.environ.get("ONLY", "").split(",") if v.strip().isdigit()}
        if os.environ.get("ONLY") == "narr": only = {n for n in range(1, len(SHOTS)+1) if is_comment(n)}
        for n in range(1, len(SHOTS)+1):
            if only and n not in only: continue
            if SHOTS[n-1][0] in S: still(n, os.path.join(od, f"canh_{n:03d}.png"))
    else:
        off, step = int(sys.argv[2]), int(sys.argv[3])
        only = {int(v) for v in os.environ.get("ONLY", "").split(",") if v.strip().isdigit()}
        for n in range(1+off, len(SHOTS)+1, step):
            if only and n not in only: continue
            if not os.path.exists(os.path.join(P, VD, f"c{n:03d}.mp4")): render(n)
