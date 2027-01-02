"""Trilhas ORIGINAIS no clima de RPG de videogame antigo (01/01/2027): piano, caixinha de música e som de 8 bits.
Melodias escritas à mão para os nossos canais: NÃO copiar tema, melodia ou arranjo de jogo nenhum.
  python3 musica_retro.py <canal> [nome]   → trilhas/<canal>/retro_<nome>.mp3
Notação: "nota:tempos" (c4:1, r:0.5 = pausa), um compasso por '|'. Precisa: fluidsynth, fluid-soundfont-gm, mido, scipy."""
import os, random, re, subprocess, sys
import numpy as np
SR = 44100; SF = "/usr/share/sounds/sf2/FluidR3_GM.sf2"
N = dict(c=0, d=2, e=4, f=5, g=7, a=9, b=11)
Q = {"": (0, 4, 7), "m": (0, 3, 7), "7": (0, 4, 10), "maj7": (0, 4, 11), "m7": (0, 3, 10), "sus": (0, 5, 7), "dim": (0, 3, 6), "add9": (0, 7, 14)}


def nota(s):
    m = re.match(r"([a-g])([#b]?)(-?\d)$", s)
    return 12 * (int(m[3]) + 1) + N[m[1]] + {"#": 1, "b": -1, "": 0}[m[2]]


def mel(txt, oit=0):
    """lista de compassos → [(tempo, nota, duração)]"""
    out = []
    for c in txt.split("|"):
        t, ev = 0, []
        for w in c.split():
            n, d = w.split(":"); d = float(d)
            if n != "r": ev.append((t, nota(n) + 12 * oit, d))
            t += d
        out.append(ev)
    return out


def ac(nome):
    """'F#m7' → (tônica 0-11, intervalos)"""
    m = re.match(r"([A-G][#b]?)(.*)$", nome)
    return (N[m[1][0].lower()] + {"#": 1, "b": -1}.get(m[1][1:], 0)) % 12, Q[m[2]]


class Peca:
    def __init__(s, bpm, tempos, comp, humano=.012, semente=1):
        s.q, s.tp, s.comp, s.r, s.h = 60 / bpm, tempos, comp, random.Random(semente), humano
        s.dur = comp * tempos * s.q; s.midi, s.chip = [], []
    def t(s, c, b): return (c * s.tp + b) * s.q
    def add(s, inst, c, b, n, d, v):            # inst int = instrumento real (GM); str = som de 8 bits
        t = s.t(c, b)
        if isinstance(inst, int): s.midi.append((inst, max(0, t + s.r.uniform(-s.h, s.h)), n, d * s.q, max(1, min(127, int(v + s.r.uniform(-6, 6))))))
        else: s.chip.append((inst, t, n, d * s.q, v / 127))
    def tema(s, inst, c0, comps, v, oit=0):
        for i, c in enumerate(comps):
            for b, n, d in c: s.add(inst, c0 + i, b, n + 12 * oit, d, v)


def onda(tipo, f, d, v):
    n = int(SR * (d + .12)); t = np.arange(n) / SR
    if tipo in ("bumbo", "caixa", "chimbal"):
        rg = np.random.default_rng(int(d * 1e4) + len(tipo)); rd = rg.uniform(-1, 1, n)
        if tipo == "bumbo": x = np.sin(2 * np.pi * (48 * t + 5.5 * (1 - np.exp(-t * 32)))) * np.exp(-t * 13)
        elif tipo == "caixa": x = np.repeat(rd[::5], 5)[:n] * np.exp(-t * 20) * .55
        else: x = np.diff(rd, prepend=0) * np.exp(-t * 60) * .3
        return x * v
    vib = .0045 * np.sin(2 * np.pi * 5.6 * t) * np.clip((t - .16) / .2, 0, 1) if tipo != "tri" else 0
    fase = np.cumsum(f * (1 + vib) * np.ones(n)) / SR
    if tipo == "tri": x = np.round(4 * np.abs((fase % 1) - .5) * 8 - 8) / 8 * .9
    else:
        du = {"p50": .5, "p25": .25, "p12": .125}[tipo]
        x = sum(np.sin(np.pi * k * du) / k * np.cos(2 * np.pi * k * (fase - du / 2)) for k in range(1, min(28, int(15000 / f)) + 1)) * .62     # pulso sem chiado
    env = np.minimum(1, t / .004) * (.62 + .38 * np.exp(-t * 7)) * np.clip((d - t) / .035 + 1, 0, 1)
    return x * env * v


def render(p, destino, vols, eco=.22):
    tot = int(SR * (p.dur + 3)); L = np.zeros((tot, 2))
    pan = dict(p50=.06, p25=-.28, p12=.34, tri=0, bumbo=0, caixa=.05, chimbal=.22)
    chip = np.zeros((tot, 2))
    for k, t, n, d, v in p.chip:
        x = onda(k, 440 * 2 ** ((n - 69) / 12), d, v) * vols.get(k, .2); i = int(t * SR); x = x[:tot - i]
        a = pan[k]; chip[i:i + len(x), 0] += x * (1 - max(0, a)); chip[i:i + len(x), 1] += x * (1 + min(0, a))
    at = int(SR * p.q * .75); e = chip.copy()
    for z in range(1, 4): e[at * z:] += chip[:-at * z][:, ::(-1 if z % 2 else 1)] * eco ** z
    L += e
    if p.midi:
        import mido
        from scipy.io import wavfile
        f = mido.MidiFile(ticks_per_beat=500); tr = mido.MidiTrack(); f.tracks.append(tr); ev = [(0, 0, mido.MetaMessage("set_tempo", tempo=500000))]
        cs = {k: (i if i < 9 else i + 1) for i, k in enumerate(dict.fromkeys(m[0] for m in p.midi))}
        for k, c in cs.items():
            ev += [(0, 1, mido.Message("program_change", channel=c, program=k)), (0, 1, mido.Message("control_change", channel=c, control=91, value=80)),
                   (0, 1, mido.Message("control_change", channel=c, control=7, value=int(vols.get(k, 90)))), (0, 1, mido.Message("control_change", channel=c, control=10, value=[64, 48, 82, 58, 74][c % 5]))]
        for k, t, n, d, v in p.midi:
            a = int(t * 1000); ev += [(a, 3, mido.Message("note_on", channel=cs[k], note=n, velocity=v)), (a + int(d * 1000), 2, mido.Message("note_off", channel=cs[k], note=n))]
        ev.sort(key=lambda x: x[:2]); u = 0
        for t, _, m in ev: tr.append(m.copy(time=t - u)); u = t
        f.save(destino + ".mid")
        subprocess.run(["fluidsynth", "-ni", "-q", "-g", "0.7", "-r", str(SR), "-F", destino + ".f.wav", SF, destino + ".mid"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        w = wavfile.read(destino + ".f.wav")[1] / 32768; k = min(len(w), tot); L[:k] += w[:k]
        os.remove(destino + ".mid"); os.remove(destino + ".f.wav")
    from scipy.io import wavfile
    L /= np.abs(L).max() / .8; wavfile.write(destino + ".wav", SR, (L * 32767).astype(np.int16))
    d = p.dur + 2
    b = "highpass=f=35,lowpass=f=13500,acompressor=threshold=-18dB:ratio=2:attack=20:release=250"
    m = subprocess.run(["ffmpeg", "-hide_banner", "-i", destino + ".wav", "-af", b + ",ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    g = -16 - float(m.rsplit("I:", 1)[1].split("LUFS")[0])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", destino + ".wav", "-af", f"{b},volume={g:.1f}dB,alimiter=limit=0.85:level=0,atrim=0:{d:.2f},afade=t=out:st={d-2.5:.2f}:d=2.5", "-b:a", "160k", destino], check=True)
    os.remove(destino + ".wav"); print(destino, round(d, 1), "s")


def lembranca():                                 # valsa de caixinha de música, nostálgica
    p = Peca(92, 3, 32, semente=3)
    A = "G D Em Bm C G Am D".split(); Bp = "Em C G D Em C Am D".split(); Af = A[:6] + ["D", "G"]; ch = A + Af + Bp + Af
    ta = mel("b4:1.5 a4:.5 g4:1|f#4:2 a4:1|g4:1 b4:1 e5:1|d5:3|c5:1.5 b4:.5 a4:1|b4:2 g4:1|a4:1 c5:1 b4:1|a4:3")
    ta2 = mel("b4:1.5 a4:.5 g4:1|f#4:2 a4:1|g4:1 b4:1 e5:1|f#5:2 d5:1|e5:1.5 d5:.5 c5:1|d5:1 b4:1 g4:1|a4:1.5 g4:.5 f#4:1|g4:3")
    tb = mel("e5:1 g5:2|e5:1.5 d5:.5 c5:1|d5:1 b4:2|a4:3|e5:1 g5:1.5 a5:.5|g5:1 e5:2|c5:1 e5:1 d5:1|d5:3")
    for i, c in enumerate(ch):
        r, q = ac(c); base = 43 + (r - 7) % 12
        p.add(0, i, 0, base, 2.8, 62)
        for b, k in ((1, 1), (1.5, 2), (2, 0), (2.5, 2)): p.add(0, i, b, 55 + (r + q[k] - 7) % 12, 1.2, 42)
        if i >= 16:
            for k in q: p.add(48, i, 0, 55 + (r + k - 7) % 12, 2.9, 34)
    p.tema(10, 0, ta, 84); p.tema(10, 8, ta2, 86); p.tema(73, 16, tb, 62); p.tema(10, 16, tb, 60); p.tema(10, 24, ta2, 88); p.tema("p50", 24, ta2, 40)
    return p, {0: 92, 10: 118, 73: 84, 48: 62, "p50": .10}


def passeio():                                   # 8 bits leve e brincalhão, andando na rua
    p = Peca(112, 4, 32, humano=0)
    A = "C Am F G C Am Dm G".split(); Bp = "F G Em Am F G C C".split(); ch = A + A + Bp + A
    ta = mel("g4:.5 e4:.5 r:.5 g4:.5 a4:.5 g4:1.5|c5:.5 b4:.5 a4:1 r:.5 e4:.5 a4:1|a4:.5 c5:.5 r:.5 a4:.5 f4:1 a4:1|g4:1.5 f4:.5 d4:2|g4:.5 e4:.5 r:.5 g4:.5 c5:.5 e5:1.5|d5:.5 c5:.5 a4:1 r:.5 c5:.5 e5:1|f5:1 e5:.5 d5:.5 a4:1 c5:1|b4:1 d5:1 g4:2")
    tb = mel("a4:1 c5:.5 f5:1 e5:.5 c5:1|d5:1.5 b4:.5 g4:2|g4:1 b4:.5 e5:1 d5:.5 b4:1|c5:1.5 a4:.5 e4:2|a4:1 c5:.5 f5:1 g5:.5 a5:1|g5:1 f5:.5 d5:.5 b4:1 d5:1|e5:1.5 d5:.5 c5:2|r:4")
    for i, c in enumerate(ch):
        r, q = ac(c); bx = 36 + r
        for b, k in ((0, 0), (1, 7), (2, 12), (3, 7)): p.add("tri", i, b, bx + k, .7, 100)
        for z in range(8): p.add("p25", i, z * .5, 60 + (r + q[z % 3]) % 12, .32, 62 if z % 2 else 46)
        if i >= 4:
            for b in (0, 2): p.add("bumbo", i, b, 36, .2, 100)
            for b in (1, 3): p.add("caixa", i, b, 38, .2, 70)
            for z in range(8): p.add("chimbal", i, z * .5, 42, .08, 60 if z % 2 else 36)
    p.tema("p50", 0, ta, 92); p.tema("p50", 8, ta, 92); p.tema(11, 8, ta, 60); p.tema("p12", 16, tb, 92); p.tema(11, 16, tb, 56); p.tema("p50", 24, ta, 92)
    for i, c in enumerate(ta):
        for b, n, d in c:
            if n % 12 in (0, 4, 7, 9) and d >= .5: p.add("p12", 24 + i, b, n - (5 if n % 12 in (0, 9) else 4 if n % 12 == 4 else 3), d, 46)
    return p, {"p50": .20, "p25": .10, "p12": .17, "tri": .30, "bumbo": .5, "caixa": .26, "chimbal": .22, 11: 74}


def saudade():                                   # piano sozinho, lento; cordas entram depois
    p = Peca(66, 4, 16, humano=.02, semente=5)
    ch = "Fmaj7 G Em Am Dm7 Am Bb E7 Fmaj7 G Em Am Dm7 E7 Am Am".split()
    t = mel("r:1 e5:1 c5:.5 b4:.5 a4:1|b4:2 d5:1 g4:1|g4:1.5 a4:.5 b4:2|c5:1 a4:3|r:1 a4:1 c5:.5 d5:.5 f5:1|e5:3 c5:1|d5:1.5 c5:.5 a#4:1 f4:1|g#4:4|"
            "r:1 e5:1 c5:.5 b4:.5 a4:1|b4:1 d5:1 g5:2|f#5:.5 g5:.5 e5:1 b4:2|c5:1 e5:3|f5:1.5 e5:.5 d5:1 c5:1|b4:2 g#4:2|a4:4|r:4")
    for i, c in enumerate(ch):
        r, q = ac(c); b0 = 36 + r if r < 9 else 24 + r
        seq = [b0, b0 + 7, b0 + 12, b0 + 12 + q[1], b0 + 19 if q[2] != 10 else b0 + 22, b0 + 12 + q[1], b0 + 12, b0 + 7]
        if i == 15: seq = seq[:5]
        for z, n in enumerate(seq): p.add(0, i, z * .5, n, 2.2, 46 if z else 58)
        if i >= 6:
            for k in q: p.add(48, i, 0, 52 + (r + k - 4) % 12, 3.95, 30 + min(14, i))
    p.tema(0, 0, t, 78); p.tema(10, 8, t[8:], 46)
    return p, {0: 112, 48: 66, 10: 70}


def virada():                                    # tensão que cresce: uma camada nova a cada 4 compassos
    p = Peca(100, 4, 24, humano=0, semente=7)
    ch = "Cm Cm Ab Ab Fm Fm G G".split() * 3
    t = mel("g4:3 ab4:1|g4:2 eb4:2|c5:3 b4:1|c5:4|ab4:2 c5:1 f5:1|eb5:3 db5:1|d5:2 b4:2|g4:4")
    for i, c in enumerate(ch):
        r, q = ac(c); f = .75 + .25 * i / 23
        for z, k in enumerate((0, 2, 1, 2, 0, 2, 1, 2)): p.add("p25", i, z * .5, 48 + r + q[k], .3, (58 + 16 * (z == 0)) * f)
        p.add(0, i, 0, 36 + r - (12 if r > 6 else 0), 3.5, 70)
        if i >= 4:
            for k in q: p.add(44, i, 0, 55 + (r + k - 7) % 12, 3.9, 50 + i)
        if i >= 8:
            for b in (0, 1.5, 2): p.add("bumbo", i, b, 36, .2, 90)
            for z in range(8): p.add("tri", i, z * .5, 24 + r + 12 * (z % 2), .35, 84)
        if i >= 16:
            for b in (1, 3): p.add("caixa", i, b, 38, .2, 74)
            for z in range(16): p.add("chimbal", i, z * .25, 42, .06, 46 if z % 4 else 66)
    p.tema(10, 4, t[4:], 62); p.tema("p50", 8, t, 74); p.tema("p50", 16, t, 84); p.tema(48, 16, t, 74, 1)
    return p, {"p25": .15, "p50": .15, "tri": .24, "bumbo": .5, "caixa": .24, "chimbal": .16, 0: 96, 44: 80, 48: 84, 10: 90}


PECAS = dict(lembranca=lembranca, passeio=passeio, saudade=saudade, virada=virada)
if __name__ == "__main__":
    c = sys.argv[1]; os.makedirs(f"trilhas/{c}", exist_ok=True)
    for n in sys.argv[2:] or PECAS: render(PECAS[n]()[0], f"trilhas/{c}/retro_{n}.mp3", PECAS[n]()[1])
