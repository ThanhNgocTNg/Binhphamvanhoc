"""Thư viện hiệu ứng âm thanh + tự động đặt hiệu ứng theo phân cảnh.

- Mỗi hiệu ứng có bản tổng hợp sẵn. Nếu có file thật <du_an>/sfx/<ten>.wav hoặc scripts/../sfx/<ten>.wav
  (44.1 kHz) thì dùng file thật thay bản tổng hợp. Tên: bark, whine, rooster, birds, leaves, rain, crickets,
  crowd, applause, footsteps, door, chain, page, coins, bell, heartbeat, pock, click, trumpet, fire, water, knife, stamp,
  drum (trống thúc sưu), horn (tù và), thud (đánh, ngã).
- Không dùng nhạc nền, không âm trầm ù ù: âm nền đều lọc bỏ dải dưới ~250 Hz.
"""
import os, re, wave, math
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly

SR = 44100
rng = np.random.default_rng(11)
HERE = os.path.dirname(os.path.abspath(__file__))
REAL_DIRS = []

def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def tt(d): return np.arange(int(d * SR)) / SR
def env(n, a, r):
    e = np.ones(n); A = min(n, int(a * SR)); R = min(n, int(r * SR))
    if A: e[:A] = np.linspace(0, 1, A)
    if R: e[-R:] *= np.linspace(1, 0, R)
    return e
def norm(x, peak=1.0):
    m = np.abs(x).max() if len(x) else 0
    return x / m * peak if m > 0 else x

def load_real(name):
    for d in REAL_DIRS + [os.path.join(HERE, "..", "sfx")]:
        p = os.path.join(d, name + ".wav")
        if os.path.exists(p):
            w = wave.open(p); sr = w.getframerate(); ch = w.getnchannels(); sw = w.getsampwidth()
            a = np.frombuffer(w.readframes(w.getnframes()), dtype={2: '<i2', 4: '<i4'}[sw]).astype(float)
            a = a.reshape(-1, ch).mean(axis=1) / (2 ** (8 * sw - 1))
            if sr != SR: a = resample_poly(a, SR, sr)
            return norm(a)
    return None

# ---------- accents ----------
def bark(n=2):
    out = np.zeros(int(0.3 * SR * n + 0.3 * SR))
    for k in range(n):
        d = 0.16; t = tt(d); f0 = 520 - 900 * t
        ph = 2 * np.pi * np.cumsum(f0) / SR
        x = sum(np.sin(h * ph) / h for h in range(1, 9)) + 0.6 * rng.normal(0, 1, len(t))
        x = bp(x, 400, 3000) * np.exp(-t * 18) * np.minimum(1, t / 0.006)
        i = int(k * 0.28 * SR); out[i:i + len(x)] += norm(x) * (1 - 0.15 * k)
    return norm(out)
def whine(d=0.9):
    t = tt(d); f = 900 - 220 * t / d + 25 * np.sin(2 * np.pi * 7 * t)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.3 * np.sin(4 * np.pi * np.cumsum(f) / SR)
    return norm(x * env(len(t), 0.08, 0.35) * 0.7)
def rooster():
    d = 1.4; t = tt(d); f = np.interp(t, [0, 0.15, 0.5, 1.0, 1.4], [500, 900, 820, 700, 420])
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = sum(np.sin(h * ph) / h for h in range(1, 7)) * (1 + 0.3 * np.sin(2 * np.pi * 30 * t))
    return norm(bp(x, 400, 4000) * env(len(t), 0.05, 0.3))
def birds(d):
    out = np.zeros(int(d * SR)); t0 = rng.uniform(0.2, 1.0)
    while t0 < d - 0.5:
        for k in range(rng.integers(2, 5)):
            cd = 0.07; t = tt(cd); f = rng.uniform(2600, 3400) + 1500 * t / cd
            x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / cd) ** 2
            i = int((t0 + k * 0.11) * SR); out[i:i + len(x)] += x[:max(0, len(out) - i)] * rng.uniform(0.5, 1)
        t0 += rng.uniform(1.2, 3.0)
    return out
def leaves(d):
    n = rng.normal(0, 1, int(d * SR)); t = tt(d)
    gust = np.clip(0.5 + 0.5 * np.sin(2 * np.pi * 0.22 * t + rng.uniform(0, 6)) * np.sin(2 * np.pi * 0.07 * t + 1), 0.05, 1)
    x = bp(n, 1800, 7500) * gust
    cr = np.zeros(len(n)); idx = rng.integers(0, len(n), int(d * 40)); cr[idx] = rng.uniform(0.2, 1, len(idx))
    x = norm(x) + 0.6 * norm(bp(cr, 2500, 9000)) * gust
    return norm(x) * env(len(x), 0.8, 0.8)
def rain(d):
    n = hp(lp(rng.normal(0, 1, int(d * SR)), 6000), 800)
    drops = np.zeros(len(n)); idx = rng.integers(0, len(n), int(d * 90)); drops[idx] = rng.uniform(0.3, 1, len(idx))
    x = norm(n) + 0.8 * norm(bp(drops, 1500, 7000))
    return norm(x) * env(len(x), 1.0, 1.0)
def crickets(d):
    t = tt(d)
    c = np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 30 * t) > 0.3) * (np.sin(2 * np.pi * 1.1 * t) > 0)
    c2 = np.sin(2 * np.pi * 3900 * t) * (np.sin(2 * np.pi * 26 * t) > 0.4) * (np.sin(2 * np.pi * 0.8 * t + 1) > 0.2)
    return norm(c + 0.7 * c2) * env(len(t), 0.8, 0.8)
def crowd(d, voices=14):
    t = tt(d); out = np.zeros(len(t))
    for v in range(voices):
        rate = rng.uniform(3.5, 6.5); f = rng.uniform(500, 1800)
        am = np.clip(np.sin(2 * np.pi * rate * t + rng.uniform(0, 6)) * np.sin(2 * np.pi * 0.3 * t + rng.uniform(0, 6)), 0, 1)
        out += bp(rng.normal(0, 1, len(t)), f * 0.6, f * 1.6) * am
    return norm(hp(out, 300)) * env(len(t), 0.6, 0.6)
def applause(d):
    x = np.zeros(int(d * SR)); idx = rng.integers(0, len(x), int(d * 260)); x[idx] = rng.uniform(0.3, 1, len(idx))
    return norm(bp(x, 900, 6000)) * env(len(x), 0.4, 1.0)
def footsteps(d, rate=1.8):
    out = np.zeros(int(d * SR)); k = 0; t0 = 0.2
    while t0 < d - 0.2:
        s = tt(0.12); x = bp(rng.normal(0, 1, len(s)), 300, 2500) * np.exp(-s * 45)
        i = int(t0 * SR); out[i:i + len(x)] += x * (0.8 if k % 2 else 1.0); k += 1; t0 += 1 / rate
    return norm(out)
def door():
    d = 0.9; out = np.zeros(int(d * SR)); t0 = 0.0; f = 70
    while t0 < d - 0.02:
        s = tt(0.012); x = np.sin(2 * np.pi * 1400 * s) * np.exp(-s * 300)
        i = int(t0 * SR); out[i:i + len(x)] += x; t0 += 1 / f; f = min(320, f * 1.03)
    return norm(bp(out, 500, 3500)) * env(len(out), 0.05, 0.2)
def chain():
    out = np.zeros(int(0.8 * SR))
    for _ in range(9):
        s = tt(0.25); x = sum(np.sin(2 * np.pi * rng.uniform(2000, 5500) * s) * np.exp(-s * rng.uniform(25, 45)) for _ in range(3))
        i = int(rng.uniform(0, 0.55) * SR); out[i:i + len(x)] += x * rng.uniform(0.4, 1)
    return norm(out)
def page():
    s = tt(0.3); return norm(bp(rng.normal(0, 1, len(s)), 2000, 8000) * np.sin(np.pi * s / 0.3) ** 2)
def coins(n=3):
    out = np.zeros(int((0.25 * n + 1.0) * SR))
    for k in range(n):
        s = tt(1.0); f = rng.uniform(2300, 2900)
        x = sum(np.sin(2 * np.pi * f * r * s) * np.exp(-s * kk) for r, kk in [(1, 6), (2.4, 9), (3.9, 12), (5.6, 16)])
        i = int(k * 0.22 * SR); out[i:i + len(x)] += x
    return norm(out)
def bell(f=392, d=6):
    s = tt(d); return norm(sum(a * np.sin(2 * np.pi * f * r * s) * np.exp(-s / dc) for r, a, dc in [(1, 1, 2.5), (2.76, 0.5, 1.6), (5.4, 0.25, 0.9), (8.9, 0.1, 0.5)]))
def heartbeat(d, start_gap=0.8, slow=1.08):
    out = np.zeros(int(d * SR)); t0 = 0.1; gap = start_gap
    while t0 < d - 0.4:
        for o, a in [(0, 1.0), (0.18, 0.7)]:
            s = tt(0.18); x = bp(np.sin(2 * np.pi * (70 + 30 * np.exp(-s * 25)) * s) * np.exp(-s * 18) + 0.2 * rng.normal(0, 1, len(s)) * np.exp(-s * 60), 60, 900)
            i = int((t0 + o) * SR); out[i:i + len(x)] += x * a
        t0 += gap; gap *= slow
    return norm(out)
def pock():
    s = tt(0.12); return norm(np.sin(2 * np.pi * 520 * s) * np.exp(-s * 45) + 0.3 * bp(rng.normal(0, 1, len(s)), 1000, 4000) * np.exp(-s * 90))
def click():
    s = tt(0.06); return norm(bp(rng.normal(0, 1, len(s)), 1500, 7000) * np.exp(-s * 80))
def trumpet(d):
    notes = [440, 494, 587, 659, 587, 494, 440, 392]; out = np.zeros(int(d * SR)); t0 = 0; k = 0
    while t0 < d - 0.6:
        nd = 0.6; s = tt(nd); f = notes[k % len(notes)] * (1 + 0.006 * np.sin(2 * np.pi * 5.5 * s))
        ph = 2 * np.pi * np.cumsum(f) / SR; x = sum(np.sin(h * ph) / h for h in range(1, 10))
        x = lp(x, 3200) * env(len(s), 0.04, 0.12); i = int(t0 * SR); out[i:i + len(x)] += x; t0 += nd; k += 1
    return norm(hp(out, 300))
def fire(d):
    n = hp(rng.normal(0, 1, int(d * SR)), 1200) * 0.3
    cr = np.zeros(len(n)); idx = rng.integers(0, len(n), int(d * 25)); cr[idx] = rng.uniform(0.3, 1, len(idx))
    return norm(norm(n) * 0.4 + norm(bp(cr, 1000, 6000))) * env(len(n), 0.5, 0.5)
def water(d):
    out = hp(rng.normal(0, 1, int(d * SR)), 600) * 0.15; t0 = 0.0
    while t0 < d - 0.1:
        s = tt(0.05); f = rng.uniform(400, 1400) * (1 + 3 * s)
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * s / 0.05)
        i = int(t0 * SR); out[i:i + len(x)] += x * 0.5; t0 += rng.uniform(0.05, 0.3)
    return norm(out) * env(len(out), 0.6, 0.6)
def knife():
    s = tt(0.45); f = 3000 + 6000 * s / 0.45
    x = bp(rng.normal(0, 1, len(s)), 3000, 9000) * np.exp(-s * 8) * 0.6 + np.sin(2 * np.pi * 4200 * s) * np.exp(-s * 6) * 0.4
    return norm(x)
def stamp():
    s = tt(0.2); return norm(bp(np.sin(2 * np.pi * (120 + 80 * np.exp(-s * 30)) * s) + 0.4 * rng.normal(0, 1, len(s)), 150, 2500) * np.exp(-s * 25))

def _drumhit():
    s = tt(0.7); f = 150 + 70 * np.exp(-s * 18)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-s * 6) + 0.25 * bp(rng.normal(0, 1, len(s)), 300, 2500) * np.exp(-s * 30)
    return x
def drum(d):
    """Trống cái thúc sưu: tiếng đơn rồi dồn ba tiếng, lặp lại."""
    out = np.zeros(int(d * SR) + SR); t0 = 0.2; pat = [0, 1.1, 1.5, 1.9]
    while t0 < d - 0.3:
        for k, o in enumerate(pat):
            i = int((t0 + o) * SR)
            if t0 + o < d: h = _drumhit() * (1.0 if k == 0 else 0.75); out[i:i + len(h)] += h
        t0 += 3.0
    return norm(out[:int(d * SR)])
def horn():
    s = tt(3.2); f = 196 * (1 + 0.012 * np.sin(2 * np.pi * 4.5 * s)) * (1 + 0.03 * np.minimum(1, s * 2))
    ph = 2 * np.pi * np.cumsum(f) / SR; x = sum(np.sin(h * ph) * (0.7 ** h) for h in range(1, 8))
    x += 0.08 * bp(rng.normal(0, 1, len(s)), 400, 1800)
    return norm(lp(x, 2200) * env(len(s), 0.6, 1.0))
def thud():
    s = tt(0.35); x = np.sin(2 * np.pi * (180 + 90 * np.exp(-s * 25)) * s) * np.exp(-s * 14) + 0.5 * bp(rng.normal(0, 1, len(s)), 200, 1800) * np.exp(-s * 22)
    return norm(x)

SYNTH = dict(horn=horn, thud=thud, bark=bark, whine=whine, rooster=rooster, door=door, chain=chain, page=page, coins=coins, bell=bell,
             pock=pock, click=click, knife=knife, stamp=stamp)
BEDS = dict(drum=drum, birds=birds, leaves=leaves, rain=rain, crickets=crickets, crowd=crowd, applause=applause,
            footsteps=footsteps, trumpet=trumpet, fire=fire, water=water)

def get(name, d=None):
    real = load_real(name)
    if real is not None:
        if d is None: return real
        reps = int(math.ceil(d * SR / len(real)))
        x = np.tile(real, reps)[:int(d * SR)]
        return x * env(len(x), 0.6, 0.8)
    if name in BEDS: return BEDS[name](d)
    if name == "heartbeat": return heartbeat(d or 4)
    return SYNTH[name]()

# ---------- tự động đặt hiệu ứng theo phân cảnh ----------
def has(text, *ks): return any(re.search(r"(?<!\w)" + re.escape(k.strip()) + r"(?!\w)", text) for k in ks)

def plan_shot(sound, desc, anim, dur):
    """Trả về danh sách (ten, thoi_diem, do_dai_hoac_None, am_luong, pan)."""
    s = sound.lower(); d = (desc + " " + anim).lower().replace("thịt chó", "thịt").replace("sập gụ", "giường"); every = s + " " + d
    out = []
    night = has(every, "đêm", "trăng", "tối")
    # âm nền
    if has(every, "mưa"): out.append(("rain", 0, dur, 0.16, 0))
    if has(every, "tre", "lá ", "lá chuối", "vườn", "chuối", "gió", "sương", "lũy tre", "cành"): out.append(("leaves", 0, dur, 0.05, 0.2))
    if not night and has(every, "chim", "làng", "đồng", "ruộng", "nắng", "sáng sớm", "chim hót", "vườn") and not has(every, "mưa", "bão"):
        out.append(("birds", 0, dur, 0.07, -0.3))
    if night and not has(every, "trong nhà", "nhà tù"): out.append(("crickets", 0, dur, 0.04, 0.4))
    if has(s, "dế", "côn trùng"): out.append(("crickets", 0, dur, 0.05, -0.4))
    # tiếng đám đông chỉ cho nơi đông người thật ngoài trời; KHÔNG dùng cho họp/thảo luận/bàn tán (người dùng không thích tiếng xào xạc)
    if has(every, "chợ", "đám đông", "dân làng", "khán đài", "trẩy hội") and not has(every, "họp", "thảo luận", "ban chuyên án", "phòng", "bàn tán"):
        out.append(("crowd", 0, dur, 0.07, 0))
    if has(every, "vỗ tay", "hò reo", "tung hô", "công kênh"): out.append(("applause", 0, dur, 0.13, 0))
    if has(every, "sông", "ao ", "bên ao", "tắm", "thuyền", "nước sông"): out.append(("water", 0, dur, 0.06, 0.3))
    if has(every, "bếp", "đuốc", "lửa", "bốc khói", "cháo"): out.append(("fire", 0, dur, 0.05, -0.2))
    if has(every, "kèn"): out.append(("trumpet", 0, dur, 0.07, 0))
    if has(every, "trống", "thúc sưu"): out.append(("drum", 0, dur, 0.16, -0.2))
    if has(every, "tù và"): out.append(("horn", 0.3, None, 0.2, 0.3))
    if has(s, "bịch", "tát", "ngã", "đấm", "đánh", "đạp", "huỵch"):
        k = 0.7
        for _ in range(2 if has(s, "bịch", "đánh", "đấm") else 1): out.append(("thud", k, None, 0.35, 0)); k += 0.45
    if has(every, "bước đi", "chạy", "bước chân", "đi trên", "lảo đảo", "dắt", "giải đi", "bước ra", "bước lên"):
        out.append(("footsteps", 0, min(dur, 4.0), 0.12, 0))
    # điểm nhấn
    if has(every, "chó", "cậu vàng"):
        if has(every, "buồn", "trói", "ư ử", "cụp", "khóc", "rũ"): out.append(("whine", 0.8, None, 0.22, 0.3))
        else: out.append(("bark", 0.6, None, 0.28 if has(s, "sủa") else 0.18, 0.3))
    if has(every, "gà gáy"): out.append(("rooster", 0.3, None, 0.25, -0.3))
    if has(every, "chuông"): out.append(("bell", 0.3, None, 0.35, 0))
    if has(every, "đồng bạc", "đồng xu", "tờ bạc", "gói tiền", "đếm tiền", "rương tiền", "tiền"): out.append(("coins", 0.6, None, 0.25, 0.2))
    if has(every, "lật sách", "lật giấy", "trang lật", "trang sách", "tờ báo", "lật"): out.append(("page", 0.4, None, 0.3, 0))
    if has(every, "máy ảnh", "bấm máy", "chụp"): out.append(("click", 1.0, None, 0.4, 0.2))
    if has(every, "banh nảy", "banh bay", "đập banh", "vung vợt", "quần vợt"):
        k = 0.4
        while k < dur - 0.4: out.append(("pock", k, None, 0.3, 0.3 * (-1) ** int(k * 2))); k += 1.2
    if has(every, "cửa", "khóa"):
        if has(every, "đóng", "mở", "hé", "khóa xích", "cửa sắt"): out.append(("door", 0.4, None, 0.22, 0))
    if has(every, "xích"): out.append(("chain", 0.5, None, 0.25, 0.2))
    if has(s, "dao", "kéo cắt") or has(d, "dao lóe", "dao xoay", "vung dao", "cầm dao", "kéo khép"): out.append(("knife", 0.5, None, 0.2, 0))
    if has(every, "đóng dấu", "đập bàn") or has(s, "sập"): out.append(("stamp", 0.6, None, 0.4, 0))
    if has(s, "tim đập", "tim hẫng", "tim"):
        out.append(("heartbeat", 0.2, min(dur, 6.0), 0.4, 0))
    return out

def build(shot_rows, durations, out_wav, extra=None, real_dirs=()):
    """shot_rows: list các tuple SHOTS; durations: thời lượng thật của từng cảnh (giây)."""
    REAL_DIRS[:] = list(real_dirs)
    total = sum(durations) + 2; N = int(total * SR); mix = np.zeros((2, N))
    def add(sig, t, g, pan):
        i = int(t * SR); s = sig[:max(0, N - i)]
        mix[0, i:i + len(s)] += s * g * (1 - pan); mix[1, i:i + len(s)] += s * g * (1 + pan)
    t0 = 0; log = []; last = {}
    COOL = {"horn": 30, "bark": 25, "whine": 20, "rooster": 40, "bell": 20, "door": 12, "chain": 12, "knife": 10, "page": 10}
    for row, dur in zip(shot_rows, durations):
        for name, off, d, gain, pan in plan_shot(row[6], row[3], row[4], dur):
            if name in COOL and t0 + off - last.get(name, -1e9) < COOL[name]: continue
            last[name] = t0 + off
            add(get(name, d), t0 + off, gain, pan); log.append((round(t0 + off, 1), name))
        t0 += dur
    for name, t, d, gain, pan in (extra or []):
        add(get(name, d), t, gain, pan)
    ir = rng.normal(0, 1, int(1.2 * SR)) * np.exp(-np.arange(int(1.2 * SR)) / SR * 5); ir /= np.abs(ir).sum() / 5
    for ch in range(2): mix[ch] = mix[ch] * 0.85 + fftconvolve(mix[ch], ir)[:N] * 0.25
    mix = hp(mix, 120)
    mix /= max(1e-9, np.abs(mix).max()) * 1.25
    w = wave.open(out_wav, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix.T * 32767).astype('<i2').tobytes()); w.close()
    return log
