"""Khớp giọng đọc (mp3/wav) với từng câu của kịch bản bằng khoảng lặng.

Cách dùng:
    python voice_align.py <du_an> <file1> <đoạn_bắt_đầu_1> [<file2> <đoạn_bắt_đầu_2> ...]
vd: python voice_align.py ~/dde voice/a.mp3 1 voice/b.mp3 19

Kết quả:
    <du_an>/voice/voice.wav     giọng đã nối (44.1 kHz mono)
    <du_an>/voice/timing.json   [[bắt_đầu, kết_thúc], ...] cho từng câu (giây, trên trục thời gian của voice.wav)
    In báo cáo: số khoảng lặng dài / số ranh giới đoạn văn, câu nào lệch nhiều.

Nguyên tắc: khoảng lặng ≥ PARA giây = ranh giới đoạn văn (khớp đúng số lượng); trong mỗi đoạn văn,
ranh giới câu chọn bằng quy hoạch động: độ dài câu gần với số âm tiết × tốc độ đọc của đoạn đó,
ưu tiên khoảng lặng dài (≥0,55 s), phạt khi bỏ qua khoảng lặng dài hoặc dùng khoảng lặng ngắn (dấu phẩy).
"""
import sys, os, re, json, subprocess, importlib.util

PARA = 0.95     # khoảng lặng giữa hai đoạn văn
SENT = 0.55     # khoảng lặng giữa hai câu
GAP = 0.6       # khoảng nghỉ chèn giữa hai file

def load_script(P):
    s = importlib.util.spec_from_file_location("script", os.path.join(P, "script.py"))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    return m.SEG

def sentences(SEG):
    out = []   # (seg, para_index_global, text)
    pi = 0
    for sg in SEG:
        for para in sg[3].split("\n\n"):
            for x in re.split(r'(?<=[.?!])\s+', para):
                if x.strip(): out.append((sg[0], pi, x.strip()))
            pi += 1
    return out

def syl(t): return max(1, len(t.split()))

def duration(f):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f],
                                capture_output=True, text=True).stdout.strip())

def silences(f, db=-38, d=0.18):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-af', f'silencedetect=noise={db}dB:d={d}', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r'silence_start: ([0-9.]+)', r)]
    en = [float(x) for x in re.findall(r'silence_end: ([0-9.]+)', r)]
    return list(zip(st, en))

def align_file(f, sents):
    """sents: danh sách (seg, para, text) của file này. Trả về [(start, end)] theo giờ của file."""
    D = duration(f); sil = silences(f)
    lead = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    tail = sil[-1][0] if sil and sil[-1][1] > D - 0.05 else D
    pauses = [(s, e) for s, e in sil if s > lead + 0.01 and e < tail - 0.01]
    # nhóm câu theo đoạn văn
    paras = []
    for s in sents:
        if not paras or paras[-1][0] != s[1]: paras.append((s[1], []))
        paras[-1][1].append(s[2])
    need = len(paras) - 1
    longp = [p for p in pauses if p[1] - p[0] >= PARA]
    report = [f"{os.path.basename(f)}: {D:.1f}s, {len(paras)} đoạn văn / {len(sents)} câu; khoảng lặng dài {len(longp)} (cần {need})"]
    if len(longp) != need:
        # chọn need khoảng lặng dài nhất làm ranh giới đoạn văn
        longp = sorted(sorted(pauses, key=lambda p: p[0] - p[1])[:need])
        report.append("  ! số khoảng lặng dài không khớp số đoạn văn — lấy các khoảng lặng dài nhất")
    edges = [lead] + [x for p in longp for x in p] + [tail]
    spans = [(edges[2 * i], edges[2 * i + 1]) for i in range(len(paras))]   # (bắt đầu nói, kết thúc nói) mỗi đoạn văn
    out = []
    for (pi, texts), (a, b) in zip(paras, spans):
        inner = [p for p in pauses if p[0] > a and p[1] < b]
        k = len(texts); sy = [syl(t) for t in texts]; r = (b - a - sum(p[1] - p[0] for p in inner if p[1] - p[0] >= SENT)) / sum(sy)
        if k == 1:
            out.append((a, b)); continue
        # quy hoạch động: chọn k-1 khoảng lặng
        n = len(inner); INF = 1e18
        def seg_cost(s0, s1, i):
            exp = r * sy[i]; return ((s1 - s0 - exp) / (exp + 1.0)) ** 2 * 40
        def pause_cost(p):
            L = p[1] - p[0]; return 0 if L >= SENT else (3 if L >= 0.35 else 8)
        # dp[j][m] = chi phí khi câu j kết thúc tại khoảng lặng m
        dp = [[INF] * n for _ in range(k - 1)]; bk = [[-1] * n for _ in range(k - 1)]
        for m in range(n):
            dp[0][m] = seg_cost(a, inner[m][0], 0) + pause_cost(inner[m]) + 6 * sum(1 for q in inner[:m] if q[1] - q[0] >= SENT)
        for j in range(1, k - 1):
            for m in range(j, n):
                best = INF; arg = -1
                for q in range(j - 1, m):
                    if dp[j - 1][q] >= INF: continue
                    skip = sum(1 for z in inner[q + 1:m] if z[1] - z[0] >= SENT)
                    c = dp[j - 1][q] + seg_cost(inner[q][1], inner[m][0], j) + pause_cost(inner[m]) + 6 * skip
                    if c < best: best, arg = c, q
                dp[j][m] = best; bk[j][m] = arg
        best = INF; arg = -1
        for m in range(k - 2, n):
            if dp[k - 2][m] >= INF: continue
            skip = sum(1 for z in inner[m + 1:] if z[1] - z[0] >= SENT)
            c = dp[k - 2][m] + seg_cost(inner[m][1], b, k - 1) + 6 * skip
            if c < best: best, arg = c, m
        if arg < 0:   # không đủ khoảng lặng: chia theo âm tiết
            t = a; tot = sum(sy)
            for i in range(k): d = (b - a) * sy[i] / tot; out.append((t, t + d)); t += d
            report.append(f"  ! đoạn văn {pi}: không đủ chỗ ngừng, chia theo độ dài câu"); continue
        chosen = [arg]
        for j in range(k - 2, 0, -1): chosen.append(bk[j][chosen[-1]])
        chosen = chosen[::-1]
        starts = [a] + [inner[m][1] for m in chosen]; ends = [inner[m][0] for m in chosen] + [b]
        for i in range(k):
            out.append((starts[i], ends[i]))
            exp = r * sy[i]; got = ends[i] - starts[i]
            if abs(got - exp) > max(1.5, 0.45 * exp):
                report.append(f"  ? câu lệch: \"{texts[i][:60]}…\" đo {got:.1f}s, dự kiến {exp:.1f}s")
    return out, D, report

def main():
    P = os.path.abspath(sys.argv[1]); args = sys.argv[2:]
    files = [(os.path.join(P, args[i]) if not os.path.isabs(args[i]) else args[i], int(args[i + 1])) for i in range(0, len(args), 2)]
    SEG = load_script(P); S = sentences(SEG)
    vd = os.path.join(P, "voice"); os.makedirs(vd, exist_ok=True)
    timing = []; offset = 0.0; parts = []; rep = []
    for idx, (f, seg0) in enumerate(files):
        seg1 = files[idx + 1][1] - 1 if idx + 1 < len(files) else 10 ** 9
        mine = [s for s in S if seg0 <= s[0] <= seg1]
        t, D, r = align_file(f, mine); rep += r
        timing += [(offset + a, offset + b) for a, b in t]
        parts.append(f); offset += D + GAP
    # nối giọng
    inputs = []; flt = ""
    for i, f in enumerate(parts):
        inputs += ['-i', f]
        flt += f"[{i}:a]aresample=44100,aformat=channel_layouts=mono,apad=pad_dur={GAP}[a{i}];"
    flt += "".join(f"[a{i}]" for i in range(len(parts))) + f"concat=n={len(parts)}:v=0:a=1[out]"
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error'] + inputs + ['-filter_complex', flt, '-map', '[out]', os.path.join(vd, 'voice.wav')], check=True)
    json.dump(timing, open(os.path.join(vd, 'timing.json'), 'w'))
    print("\n".join(rep)); print(f"→ {len(timing)} câu, tổng {offset:.1f}s")

if __name__ == '__main__':
    main()
