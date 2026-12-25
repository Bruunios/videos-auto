"""Gera engine/sfx_banco/*.ogg (originais): instrumentos do FluidR3 (MIT) + síntese. Rodar só para criar/alterar sons:
python3 sfx_banco.py   (precisa de fluidsynth, fluid-soundfont-gm e mido; o uso normal NÃO precisa de nada disso)"""
import os, subprocess, tempfile
import numpy as np
from sfx import SR, save
SF = "/usr/share/sounds/sf2/FluidR3_GM.sf2"
rng = np.random.default_rng(5)


def inst(notas, prog, dur, bend=None):
    """notas = [(início s, duração s, nota, força)]; prog = instrumento GM ou 'bat'"""
    import mido
    c = 9 if prog == "bat" else 0
    f = mido.MidiFile(ticks_per_beat=1000); tr = mido.MidiTrack(); f.tracks.append(tr)
    ev = [(0, mido.Message("program_change", channel=c, program=0 if c else prog))]
    for t, d, n, v in notas:
        ev += [(t, mido.Message("note_on", channel=c, note=n, velocity=v)), (t + d, mido.Message("note_off", channel=c, note=n))]
    for t, b in bend or []: ev.append((t, mido.Message("pitchwheel", channel=c, pitch=int(b))))
    ev.sort(key=lambda e: e[0]); u = 0
    for t, m in ev:
        k = int(t * 2000); tr.append(m.copy(time=k - u)); u = k
    with tempfile.TemporaryDirectory() as d_:
        f.save(d_ + "/a.mid")
        subprocess.run(["fluidsynth", "-ni", "-q", "-g", "0.8", "-r", str(SR), "-F", d_ + "/a.wav", SF, d_ + "/a.mid"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", d_ + "/a.wav", "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(r, np.float32).copy()
    x = np.pad(x, (0, max(0, int(dur * SR) - len(x))))[:int(dur * SR)]
    k = int(min(.25, dur * .3) * SR); x[-k:] *= np.linspace(1, 0, k)
    return x


def T(d): return np.arange(int(d * SR)) / SR
def curva(d, pts): return np.interp(T(d) / d, [p[0] for p in pts], [p[1] for p in pts])


def voz(d, f0, formantes, amp, ruido=.05, vib=0):
    """garganta: dente de serra + ressonâncias móveis (bichos). formantes = [(curva Hz, largura, ganho)]"""
    from scipy.signal import lfilter
    n = int(d * SR); f = curva(d, f0) * (1 + vib * np.sin(2 * np.pi * 7 * T(d)))
    ph = np.cumsum(f) / SR; src = 2 * (ph % 1) - 1 + ruido * rng.normal(0, 1, n); out = np.zeros(n)
    for c, bw, g in formantes:
        fr = curva(d, c); zi = np.zeros(2); b = 256
        for i in range(0, n, b):
            w = 2 * np.pi * fr[i] / SR; r = np.exp(-np.pi * bw / SR)
            y, zi = lfilter([1 - r], [1, -2 * r * np.cos(w), r * r], src[i:i + b], zi=zi); out[i:i + b] += g * y
    return out * curva(d, amp)


def ruido_banda(d, lo, hi):
    X = np.fft.rfft(rng.normal(0, 1, int(d * SR))); fr = np.fft.rfftfreq(int(d * SR), 1 / SR)
    X[(fr < lo) | (fr > hi)] = 0; x = np.fft.irfft(X, int(d * SR)); return x / (abs(x).max() + 1e-9)


def junta(d, *ps):
    o = np.zeros(int(d * SR))
    for t, x, g in ps:
        i = int(t * SR); x = x[:max(0, len(o) - i)]; o[i:i + len(x)] += g * x
    return o


def au(p=1.0): return voz(.2, [(0, 330 * p), (.25, 620 * p), (1, 260 * p)], [([(0, 500), (.3, 1050), (1, 600)], 160, 1), ([(0, 1200), (.3, 1900), (1, 1300)], 220, .7)], [(0, 0), (.08, 1), (.5, .8), (1, 0)], .35)
def miau(): return voz(.85, [(0, 520), (.25, 760), (.6, 690), (1, 430)], [([(0, 400), (.35, 1100), (.7, 900), (1, 450)], 140, 1), ([(0, 2300), (.35, 1900), (1, 1100)], 200, .6)], [(0, 0), (.12, .8), (.4, 1), (.8, .5), (1, 0)], .04, .012)
def muu(): return voz(1.3, [(0, 125), (.3, 165), (.75, 155), (1, 110)], [([(0, 260), (.4, 480), (1, 300)], 110, 1), ([(0, 800), (.4, 1000), (1, 700)], 160, .5)], [(0, 0), (.15, .9), (.7, 1), (1, 0)], .06, .01)
def galo():
    f = [([(0, 900), (1, 1100)], 260, 1), ([(0, 1900), (1, 2100)], 320, .7)]; e = [(0, 0), (.1, 1), (.8, .9), (1, 0)]
    return junta(1.7, (0, voz(.16, [(0, 560), (1, 720)], f, e, .2), 1), (.2, voz(.14, [(0, 700), (1, 760)], f, e, .2), .9), (.38, voz(.2, [(0, 760), (1, 980)], f, e, .2), 1), (.62, voz(.95, [(0, 900), (.2, 1020), (.6, 900), (1, 560)], f, e, .18, .02), 1))
def rugido():
    x = voz(1.5, [(0, 70), (.25, 118), (.7, 90), (1, 48)], [([(0, 350), (.3, 720), (1, 330)], 200, 1), ([(0, 1000), (.3, 1500), (1, 800)], 320, .6)], [(0, 0), (.1, 1), (.65, .9), (1, 0)], .9, .05)
    return x / abs(x).max() + .35 * ruido_banda(1.5, 60, 500) * curva(1.5, [(0, 0), (.15, 1), (1, 0)])
def baleia(): return voz(1.7, [(0, 210), (.4, 420), (.7, 330), (1, 170)], [([(0, 400), (.5, 800), (1, 400)], 120, 1)], [(0, 0), (.2, .8), (.7, 1), (1, 0)], .02, .02)
def motor(): return voz(1.4, [(0, 55), (.5, 105), (1, 70)], [([(0, 180), (1, 240)], 160, 1), ([(0, 700), (1, 900)], 400, .4)], [(0, 0), (.25, 1), (.7, .9), (1, 0)], .4)
def risada(): return junta(.9, *[(k * .13, voz(.1, [(0, 420 - k * 18), (1, 330 - k * 18)], [([(0, 850), (1, 750)], 150, 1), ([(0, 1500), (1, 1300)], 220, .6)], [(0, 0), (.2, 1), (1, 0)], .25), 1 - k * .09) for k in range(6)])
def passos(): return junta(1.2, *[(k * .16, ruido_banda(.07, 120, 1400) * np.exp(-T(.07) * 60) + .8 * np.sin(2 * np.pi * 95 * T(.07)) * np.exp(-T(.07) * 45), .9 if k % 2 else 1) for k in range(7)])
def splash(): return ruido_banda(1.1, 300, 6500) * curva(1.1, [(0, 0), (.03, 1), (.3, .4), (1, 0)]) + junta(1.1, *[(.25 + .09 * k, np.sin(2 * np.pi * np.cumsum(500 + 500 * T(.06) / .06 + 90 * k) / SR) * np.exp(-T(.06) * 50), .3) for k in range(7)])
def bolhas(): return junta(1.2, *[(float(rng.uniform(0, 1.05)), np.sin(2 * np.pi * np.cumsum(rng.uniform(350, 900) * (1 + 1.3 * T(.07) / .07)) / SR) * np.exp(-T(.07) * 38), float(rng.uniform(.4, 1))) for _ in range(15)])
def mola(): return np.sin(2 * np.pi * np.cumsum(curva(.35, [(0, 170), (1, 620)]) * (1 + .12 * np.sin(2 * np.pi * 26 * T(.35)))) / SR) * curva(.35, [(0, 0), (.05, 1), (1, 0)])
def chuva(): return ruido_banda(3, 900, 9000) * .5 * curva(3, [(0, 0), (.1, 1), (.85, 1), (1, 0)])
def vento(): return ruido_banda(2.6, 150, 900) * curva(2.6, [(0, 0), (.3, 1), (.5, .5), (.7, 1), (1, 0)])
def fogo(): return .25 * ruido_banda(2.2, 80, 700) + junta(2.2, *[(float(rng.uniform(0, 2.1)), ruido_banda(.02, 900, 7000) * np.exp(-T(.02) * 200), float(rng.uniform(.3, 1))) for _ in range(45)])
def carimbo(): return junta(.35, (0, np.sin(2 * np.pi * 85 * T(.2)) * np.exp(-T(.2) * 28), 1), (0, ruido_banda(.08, 300, 3000) * np.exp(-T(.08) * 60), .8))
def buzina(): return junta(.75, *[(t, sum(np.sign(np.sin(2 * np.pi * f * T(d))) for f in (392, 494)) * curva(d, [(0, 0), (.05, 1), (.9, 1), (1, 0)]), .3) for t, d in ((0, .16), (.26, .4))])
def mordida(): return junta(.5, *[(t, ruido_banda(.09, 700, 5500) * np.exp(-T(.09) * 38), g) for t, g in ((0, 1), (.13, .6), (.24, .45))])
def raio(): return ruido_banda(1.9, 40, 2400) * np.exp(-T(1.9) * 2.4) + ruido_banda(1.9, 1500, 9000) * np.exp(-T(1.9) * 22)


seq = lambda ns, p, d, v=95, t0=0: [(t0 + i * p, d, n, v) for i, n in enumerate(ns)]
BANCO = dict(
    latido=lambda: junta(.62, (0, au(), 1), (.3, au(1.06), .9)), miado=miau, mugido=muu, galo=galo, rugido=rugido, baleia=baleia, motor=motor, risadinha=risada, passos=passos,
    splash=splash, bolhas=bolhas, mola=mola, chuva=chuva, vento=vento, fogo=fogo, carimbo=carimbo, buzina=buzina, mordida=mordida, trovao=raio,
    aplauso=lambda: inst([(0, 1.7, 60, 110)], 126, 2.0), passarinho=lambda: inst([(0, 1.0, 72, 100)], 123, 1.2), telefone=lambda: inst([(0, 1.0, 70, 100)], 124, 1.2), mar=lambda: inst([(0, 2.4, 60, 115)], 122, 2.8),
    harpa=lambda: inst(seq([60, 62, 64, 67, 69, 72, 74, 76, 79, 81, 84, 88], .045, 1.2), 46, 1.7), sininhos=lambda: inst(seq([84, 88, 91, 96, 100], .07, .8), 9, 1.3), magia=lambda: inst(seq([72, 76, 80, 84, 88, 92, 96], .05, 1), 8, 1.4),
    susto=lambda: inst([(0, .5, 48, 122), (0, .5, 54, 110)], 55, 1.0), sting=lambda: inst([(0, 1.2, n, 118) for n in (39, 40, 45, 51, 52)], 44, 1.5) , timpano=lambda: inst([(0, .4, 43, 118), (.16, 1, 38, 125)], 47, 1.4),
    rufo=lambda: inst([(i * .045, .04, 38, 45 + i * 2) for i in range(26)] + [(1.2, .5, 49, 115), (1.2, .2, 36, 120)], "bat", 2.0), prato=lambda: inst([(0, 1, 49, 110)], "bat", 1.6), badumtss=lambda: inst([(0, .1, 45, 110), (.17, .1, 41, 112), (.4, .8, 49, 108), (.4, .1, 36, 115)], "bat", 1.4),
    fanfarra=lambda: inst([(t, d, n + k, 108) for t, d, n in ((0, .12, 67), (.15, .12, 67), (.3, .12, 67), (.45, .75, 72)) for k in (0, 4, -5)], 61, 1.5),
    fracasso=lambda: inst([(0, .26, 58, 105), (.3, .26, 57, 105), (.6, .26, 56, 105), (.9, .8, 55, 110)], 57, 1.9, [(.9 + i * .05, -260 * i + 500 * np.sin(i * 1.6)) for i in range(16)]),
    duvida=lambda: inst([(0, .2, 64, 95), (.2, .2, 63, 90), (.42, .5, 68, 100)], 45, 1.0), pizz=lambda: inst(seq([60, 62, 64, 65, 67], .11, .15), 45, .9), marimba=lambda: inst(seq([72, 76, 79], .08, .3), 12, .7),
    queda=lambda: inst(seq(list(range(96, 66, -2)), .05, .12, 90), 78, 1.0), subida=lambda: inst(seq(list(range(66, 96, 2)), .045, .12, 90), 78, .95), tontura=lambda: inst([(i * .1, .14, 76 + (3 if i % 2 else 0) - i // 3, 85) for i in range(11)], 13, 1.4),
    moeda=lambda: inst([(0, .08, 95, 105), (.08, .5, 100, 110)], 80, .6), sino=lambda: inst([(0, 1.6, 67, 110)], 14, 2.0), coro=lambda: inst([(0, 1.4, n, 100) for n in (60, 67, 72, 76)], 52, 1.9), cuica=lambda: inst([(0, .14, 78, 110), (.18, .3, 79, 110), (.45, .14, 78, 105)], "bat", .8),
    apito=lambda: inst([(0, .1, 71, 105), (.16, .1, 71, 105), (.32, .5, 72, 110)], "bat", .9), despertador=lambda: inst([(i * .06 + (i // 6) * .14, .05, 96 if i % 2 else 100, 105) for i in range(18)], 112, 1.6), triangulo=lambda: inst([(0, .8, 81, 100)], "bat", 1.0),
    ronco=lambda: ruido_banda(1.5, 90, 520) * curva(1.5, [(0, 0), (.4, 1), (.55, .1), (.65, 0), (1, 0)]) * (.6 + .4 * np.sign(np.sin(2 * np.pi * 27 * T(1.5)))))

if __name__ == "__main__":
    os.makedirs("sfx_banco", exist_ok=True)
    for k, f in BANCO.items():
        x = np.nan_to_num(f()); x = x / (abs(x).max() + 1e-9) * .9
        s = np.flatnonzero(abs(x) > .02)[0]; x = x[max(0, s - 100):]      # sem silêncio no começo (senão atrasa)
        save(x.astype(np.float32), "/tmp/_s.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/_s.wav", "-c:a", "libvorbis", "-q:a", "4", f"sfx_banco/{k}.ogg"], check=True)
        print(f"{k:12s} {len(x)/SR:.2f}s rms {20*np.log10(np.sqrt((x**2).mean())):.0f} dB")
