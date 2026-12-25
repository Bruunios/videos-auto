"""Pack de efeitos sonoros sintetizados (originais, livres de direitos).
Uso: from sfx import make; make('whoosh') -> np.array float32 mono 44.1 kHz"""
import numpy as np, wave

SR = 44100
rng = np.random.default_rng(11)


def _t(d):
    return np.arange(int(d * SR)) / SR


def _env(n, a=0.005, r=0.2):
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(r, 1e-4))
    return e


def _lp(x, k):
    k = max(1, int(k))
    return np.convolve(x, np.ones(k) / k, mode="same")


def _hp(x, k):
    return x - _lp(x, k)


def whoosh(d=0.35):
    t = _t(d); n = len(t)
    noise = rng.normal(0, 1, n)
    # varredura: filtro passa-baixa variando
    out = np.zeros(n)
    seg = 256
    for i in range(0, n, seg):
        p = i / n
        k = int(40 - 34 * np.sin(np.pi * p))
        out[i:i + seg] = _lp(noise[max(0, i - 64):i + seg + 64], k)[64 if i else 0:][:len(out[i:i + seg])]
    env = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 2
    return out * env * 1.6


def pop(d=0.12):
    t = _t(d)
    f = 900 * np.exp(-t * 30) + 300
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(len(t), 0.002, 0.04)


def boing(d=0.45):
    t = _t(d)
    f = 220 + 120 * np.sin(2 * np.pi * 14 * t) * np.exp(-t * 6)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(len(t), 0.005, 0.18)


def impact(d=0.7):
    t = _t(d); n = len(t)
    thump = np.sin(2 * np.pi * (70 * np.exp(-t * 8) + 35) * t) * np.exp(-t * 7)
    crack = _hp(rng.normal(0, 1, n), 6) * np.exp(-t * 35)
    return 1.2 * thump + 0.5 * crack


def ding(d=1.2):
    t = _t(d)
    x = sum(a * np.sin(2 * np.pi * f * t) for f, a in ((1320, 1), (2640, 0.35), (3960, 0.15)))
    return x * _env(len(t), 0.002, 0.35) * 0.7


def sparkle(d=0.8):
    out = np.zeros(int(d * SR))
    for k in range(7):
        st = int(k * 0.08 * SR)
        tt = _t(0.3)
        f = 1800 + k * 260
        s = np.sin(2 * np.pi * f * tt) * _env(len(tt), 0.002, 0.08)
        out[st:st + len(s)] += s[:len(out) - st] * 0.5
    return out


def riser(d=1.6):
    t = _t(d); n = len(t)
    f = 120 + 900 * (t / d) ** 2
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR)
    noise = _hp(rng.normal(0, 1, n), 10)
    return (0.5 * tone + 0.4 * noise) * (t / d) ** 2


def boom(d=1.6):
    t = _t(d); n = len(t)
    low = np.sin(2 * np.pi * (55 * np.exp(-t * 2) + 28) * t) * np.exp(-t * 2.5)
    rumble = _lp(rng.normal(0, 1, n), 60) * 8 * np.exp(-t * 2)
    return 1.3 * low + 0.6 * rumble


def heartbeat(d=0.8):
    out = np.zeros(int(d * SR))
    for st, a in ((0, 1.0), (0.22, 0.65)):
        tt = _t(0.25)
        s = a * np.exp(-tt * 22) * np.sin(2 * np.pi * (55 - 30 * tt) * tt)
        i = int(st * SR)
        out[i:i + len(s)] += s
    return out * 1.5


def click(d=0.05):
    t = _t(d)
    return _hp(rng.normal(0, 1, len(t)), 3) * np.exp(-t * 120) * 0.8


def pencil(d=0.6):
    t = _t(d); n = len(t)
    scr = _hp(rng.normal(0, 1, n), 4) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 9 * t)))
    return scr * np.sin(np.pi * t / d) * 0.35


def paper(d=0.35):
    t = _t(d); n = len(t)
    return _hp(rng.normal(0, 1, n), 8) * np.exp(-t * 9) * (0.6 + 0.4 * rng.random(n)) * 0.6


def tick(d=0.08):
    t = _t(d)
    return np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 90) * 0.6


def glitch(d=0.3):
    t = _t(d); n = len(t)
    sq = np.sign(np.sin(2 * np.pi * 180 * t)) * (rng.random(n) > 0.4)
    return sq * 0.35 * (np.floor(t * 40) % 2)


def swoosh_down(d=0.5):
    t = _t(d)
    f = 1200 * np.exp(-t * 6) + 80
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) * 0.4 + whoosh(d) * 0.5


def camera(d=0.4):
    out = np.zeros(int(d * SR))
    c = click()
    out[:len(c)] += c
    i = int(0.12 * SR)
    out[i:i + len(c)] += c * 0.8
    return out


SOUNDS = dict(whoosh=whoosh, pop=pop, boing=boing, impact=impact, ding=ding, sparkle=sparkle, riser=riser,
              boom=boom, heartbeat=heartbeat, click=click, pencil=pencil, paper=paper, tick=tick,
              glitch=glitch, swoosh_down=swoosh_down, camera=camera)


def _banco(name):
    import os
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sfx_banco", name + ".ogg")
    return p if os.path.exists(p) else None


def nomes():
    """todos os efeitos disponíveis (sintetizados + sfx_banco/)"""
    import glob, os
    return sorted(set(SOUNDS) | {os.path.basename(f)[:-4] for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sfx_banco", "*.ogg"))})


def make(name):
    p = _banco(name)
    if p:       # banco (47 sons, 25/12): volume igualado pelo trecho mais forte de 0,1 s
        import subprocess
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
        x = np.frombuffer(r, np.float32).copy()
        q = np.sqrt(np.convolve(x ** 2, np.ones(4410) / 4410, "same").max()) + 1e-9
        return (x * min(0.32 / q, 0.95 / (np.abs(x).max() + 1e-9))).astype(np.float32)
    if name not in SOUNDS:
        print("AVISO: efeito desconhecido:", name, "- opções:", ", ".join(nomes())); name = "pop"
    x = SOUNDS[name]()
    x = x / (np.abs(x).max() + 1e-9) * 0.9
    return x.astype(np.float32)


def save(x, path):
    y = (np.clip(x, -1, 1) * 32767).astype(np.int16)
    w = wave.open(path, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes()); w.close()


if __name__ == "__main__":
    import os
    os.makedirs("sfx", exist_ok=True)
    demo = []
    for k in SOUNDS:
        x = make(k)
        save(x, f"sfx/{k}.wav")
        demo += [x, np.zeros(int(0.45 * SR), np.float32)]
    save(np.concatenate(demo), "sfx/_preview.wav")
    print(list(SOUNDS))
