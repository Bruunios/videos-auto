"""Compositor de trilhas ORIGINAIS por código (25/12/2026) — sem crédito, sem música de terceiros.
  python3 musica.py <canal> <estilo> <nome> [semente] [segundos]   → trilhas/<canal>/<nome>.mp3
  python3 musica.py estilos                                        → lista os estilos
Cada semente gera uma música diferente (melodia, acordes e arranjo próprios).
Precisa: apt-get install -y fluidsynth fluid-soundfont-gm ; pip install --break-system-packages mido
(banco de instrumentos FluidR3, licença MIT)."""
import os, random, subprocess, sys

SF = "/usr/share/sounds/sf2/FluidR3_GM.sf2"
MA, ME, DO, FR, HM, PE = [0, 2, 4, 5, 7, 9, 11], [0, 2, 3, 5, 7, 8, 10], [0, 2, 3, 5, 7, 9, 10], [0, 1, 3, 5, 7, 8, 10], [0, 2, 3, 5, 7, 8, 11], [0, 2, 4, 6, 7, 9, 11]
# bateria: 16 passos por compasso; K bumbo, S caixa, H chimbal, O aberto, C palma, R aro, P pandeiro, T tom, X prato, W woodblock, A agogô, G surdo
D = dict(
    pop=dict(K="x.....x.x.......", S="....x.......x...", H="x.x.x.x.x.x.x.x."),
    lofi=dict(K="x......x..x.....", S="....x.......x...", H="x.x.x.xxx.x.x.x."),
    rock=dict(K="x..x..x.x..x....", S="....x.......x..x", H="x.x.x.x.x.x.x.x.", X="x..............."),
    baiao=dict(K="x..x....x..x....", P="x.xxx.xxx.xxx.xx", W="..x..x....x..x.."),
    samba=dict(G="....x.......x.xx", P="xxxxxxxxxxxxxxxx", R="x.x..x.x.x.x..x.", A="x..x..x...x.x..."),
    marcha=dict(K="x...x...x...x...", S="..x...x...x.x.xx", X="x..............."),
    taiko=dict(T="x..x..x.x.x.....", G="x.......x.......", K="x.......x..x...."),
    tique=dict(W="x...x...x...x...", R="......x.......x."),
    disco=dict(K="x...x...x...x...", S="....x.......x...", O="..x...x...x...x.", C="....x.......x..."),
    leve=dict(K="x.......x.......", C="....x.......x...", P="..x...x...x...x."))
DN = dict(K=36, S=38, H=42, O=46, C=39, R=37, P=54, T=45, X=49, W=76, A=67, G=41)
# estilo: bpm, escala, progressões (graus), acorde(instr, jeito), baixo(instr, jeito), melodia(instr, oitava, densidade), cama, bateria
E = dict(
    tensao=dict(bpm=(96, 104), esc=HM, prog=["i i VI V", "i VI iv V"], ac=(48, "pulso"), bx=(43, "pulso"), me=(71, 5, .35), cama=48, bat="taiko"),
    investigacao=dict(bpm=(104, 116), esc=DO, prog=["i i iv i", "i VII i V"], ac=(45, "contratempo"), bx=(32, "andando"), me=(11, 5, .5), cama=None, bat="tique"),
    heroico=dict(bpm=(118, 128), esc=ME, prog=["i VI III VII", "VI VII i i"], ac=(48, "pulso"), bx=(43, "oitava"), me=(60, 4, .5), cama=61, bat="marcha"),
    comedia=dict(bpm=(118, 130), esc=MA, prog=["I V I V", "I IV V I"], ac=(45, "contratempo"), bx=(58, "marcha"), me=(71, 5, .75), cama=None, bat="tique"),
    triste=dict(bpm=(68, 76), esc=ME, prog=["i VI III VII", "i iv VI V"], ac=(0, "arpejo"), bx=(42, "longa"), me=(40, 5, .4), cama=48, bat=None),
    terror=dict(bpm=(72, 80), esc=FR, prog=["i i II i", "i II i VII"], ac=(10, "arpejo"), bx=(43, "longa"), me=(8, 6, .3), cama=52, bat=None),
    divertido=dict(bpm=(112, 122), esc=MA, prog=["I V vi IV", "I IV I V"], ac=(24, "batida"), bx=(33, "oitava"), me=(12, 5, .7), cama=None, bat="leve"),
    maravilha=dict(bpm=(92, 100), esc=PE, prog=["I II I II", "I vi II I"], ac=(46, "arpejo"), bx=(43, "longa"), me=(9, 6, .45), cama=89, bat="leve"),
    espaco=dict(bpm=(100, 108), esc=ME, prog=["i VI VII i", "VI VII i v"], ac=(81, "arpejo"), bx=(38, "pulso"), me=(80, 5, .4), cama=95, bat="pop"),
    baiao=dict(bpm=(104, 114), esc=[0, 2, 4, 5, 7, 9, 10], prog=["I I IV I", "I VII IV I"], ac=(24, "contratempo"), bx=(33, "baiao"), me=(21, 5, .75), cama=None, bat="baiao"),
    sambinha=dict(bpm=(96, 104), esc=MA, prog=["I vi ii V", "I IV ii V"], ac=(24, "samba"), bx=(33, "samba"), me=(73, 5, .6), cama=None, bat="samba"),
    disco=dict(bpm=(116, 122), esc=DO, prog=["i IV i IV", "i VII IV i"], ac=(28, "contratempo"), bx=(38, "oitava"), me=(4, 5, .6), cama=50, bat="disco"),
    batalha=dict(bpm=(146, 156), esc=ME, prog=["i VI VII i", "i VII VI V"], ac=(30, "pulso"), bx=(34, "pulso"), me=(48, 5, .6), cama=61, bat="rock"),
    emocional=dict(bpm=(78, 86), esc=MA, prog=["IV V iii vi", "vi IV I V"], ac=(0, "arpejo"), bx=(42, "longa"), me=(73, 5, .5), cama=48, bat="lofi"),
    treino=dict(bpm=(128, 138), esc=MA, prog=["I V vi IV", "IV V iii vi"], ac=(29, "pulso"), bx=(34, "pulso"), me=(81, 5, .6), cama=50, bat="rock"),
    escola=dict(bpm=(114, 124), esc=MA, prog=["I IV V I", "I vi IV V"], ac=(25, "batida"), bx=(32, "oitava"), me=(78, 5, .7), cama=None, bat="leve"),
    sombrio=dict(bpm=(84, 92), esc=HM, prog=["i VI i V", "i iv i V"], ac=(6, "arpejo"), bx=(43, "pulso"), me=(77, 5, .4), cama=52, bat="taiko"),
    citypop=dict(bpm=(104, 112), esc=MA, prog=["IV V iii vi", "ii V I vi"], ac=(4, "samba"), bx=(36, "oitava"), me=(65, 5, .5), cama=89, bat="pop"))
GR = dict(i=0, ii=1, iii=2, iv=3, v=4, vi=5, vii=6)
RIT = [[0, 4, 6, 8, 12], [0, 3, 6, 8, 11, 14], [0, 2, 4, 8, 10, 12], [0, 6, 8, 14], [2, 4, 6, 10, 12, 14], [0, 4, 7, 10, 12]]


def compoe(estilo, semente, seg=72):
    import mido
    e, r = E[estilo], random.Random(f"{estilo}-{semente}")
    bpm, tom, esc = r.randint(*e["bpm"]), r.randint(-4, 5), e["esc"]
    n = lambda grau, oit: 12 * (oit + 1) + tom + esc[grau % 7] + 12 * (grau // 7)
    ncomp = int(seg / (240 / bpm)) + 1
    nt = []                                   # (canal, início em 16 avos, duração, nota, força)
    def add(c, t, d, k, v):
        nt.append((c, max(0, t + r.uniform(-.06, .06) * (c != 9)), d, k, max(1, min(127, int(v + r.uniform(-7, 7))))))
    progs = [[GR[x.lower()] for x in p.split()] for p in e["prog"]]
    motivos = []
    for _ in range(2):                        # dois temas próprios (A e B), cada um com 2 compassos
        m = []
        for _c in range(2):
            rit = r.choice(RIT)
            rit = [p for p in rit if p in (0, 8) or r.random() < e["me"][2] + .25]
            m.append([(p, r.choice([-2, -1, -1, 1, 1, 2]) if i else 0) for i, p in enumerate(rit)])
        motivos.append(m)
    #        cama, acorde, baixo, bateria, melodia, tema, brilho
    secs = [(1, 1, 0, 0, 0, 0, 0), (1, 1, 1, 1, 1, 0, 0), (1, 1, 1, 1, 1, 0, 1), (1, 1, 1, 1, 1, 1, 0), (1, 1, 0, 0, 1, 1, 0), (1, 1, 1, 1, 1, 0, 1), (1, 1, 1, 1, 1, 1, 1)]
    altura = r.choice([2, 4])
    for b in range(ncomp):
        s = b // 4
        S = secs[s] if s < len(secs) else secs[5 + s % 2]
        if s == 0 and b >= 2:                 # entrada rápida: vídeo curto não espera
            S = (1, 1, 1, 1, 0, 0, 0)
        pr = progs[S[5]]; g = pr[b % len(pr)]; t0 = b * 16
        tri = [g, g + 2, g + 4]
        if S[0] and e["cama"] is not None:
            for k in tri: add(3, t0, 15.5, n(k, 4), 46)
        jeito = e["ac"][1]
        if S[1]:
            if jeito == "arpejo":
                sq = [0, 2, 4, 7, 4, 2, 4, 7] if S[5] == 0 else [0, 4, 7, 9, 7, 4, 2, 4]
                for i, k in enumerate(sq): add(0, t0 + i * 2, 3, n(g + k, 4), 66 + 8 * (i % 4 == 0))
            else:
                P = dict(pulso=[0, 2, 4, 6, 8, 10, 12, 14], contratempo=[2, 6, 10, 14], batida=[0, 4, 6, 10, 12, 14], samba=[0, 3, 6, 10, 12, 15])[jeito]
                for i, p in enumerate(P):
                    ks = tri if jeito != "pulso" or e["ac"][0] not in (29, 30) else [g, g + 4]
                    for z, k in enumerate(ks): add(0, t0 + p + z * .08, 1.4 if jeito != "batida" else 2.4, n(k, 4 if e["ac"][0] not in (29, 30) else 3), 60 + 12 * (p % 8 == 0))
        if S[2]:
            j = e["bx"][1]
            P = dict(pulso=[(i, 0) for i in range(0, 16, 2)], oitava=[(0, 0), (3, 7), (6, 0), (8, 0), (11, 7), (14, 4)], longa=[(0, 0)], andando=[(0, 0), (4, 2), (8, 4), (12, 5)],
                     marcha=[(0, 0), (8, 4)], baiao=[(0, 0), (3, 4), (8, 0), (11, 4)], samba=[(0, 0), (6, 4), (8, 4), (14, 0)])[j]
            for i, (p, k) in enumerate(P):
                d = 15 if j == "longa" else ((P[i + 1][0] if i + 1 < len(P) else 16) - p) * .85
                add(1, t0 + p, d, n(g + k, 2), 84)
        if S[3] and e["bat"]:
            for q, pat in D[e["bat"]].items():
                for p, c in enumerate(pat):
                    if c == "x" and not (q == "X" and b % 4):
                        add(9, t0 + p, .9, DN[q], (92 if q in "KSGT" else 58) + (10 if p % 4 == 0 else 0))
            if b % 4 == 3:                    # virada
                for i, p in enumerate((12, 13, 14, 15)): add(9, t0 + p, .9, (48, 47, 45, 43)[i], 74 + i * 8)
        if S[4]:
            m = motivos[S[5]][b % 2]; cur = g + altura
            for i, (p, dlt) in enumerate(m):
                cur += dlt
                if p % 8 == 0:                # tempo forte cai em nota do acorde
                    cur = min((g + o + 7 * z for o in (0, 2, 4) for z in (-1, 0, 1)), key=lambda q: (abs(q - cur), q))
                if b % 4 == 3 and i == len(m) - 1:
                    cur = min((g + o + 7 * z for o in (0, 2, 4) for z in (0, 1)), key=lambda q: abs(q - cur))
                cur = max(-2, min(11, cur))
                d = ((m[i + 1][0] if i + 1 < len(m) else 16) - p) * .92
                add(2, t0 + p, d, n(cur, e["me"][1]), 88 + 8 * (p == 0))
                if S[6] and i % 2 == 0: add(4, t0 + p, d, n(cur + 7, e["me"][1]), 50)
    f = mido.MidiFile(ticks_per_beat=480); tr = mido.MidiTrack(); f.tracks.append(tr)
    ev = [(0, 0, mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(bpm)))]
    for c, i, pan, vol, rev in ((0, e["ac"][0], 44, 84, 45), (1, e["bx"][0], 64, 98, 15), (2, e["me"][0], 72, 100, 60), (3, e["cama"] or 48, 64, 62, 70), (4, 9 if e["me"][0] != 9 else 11, 88, 74, 75)):
        ev += [(0, 1, mido.Message("program_change", channel=c, program=i))] + [(0, 1, mido.Message("control_change", channel=c, control=k, value=v)) for k, v in ((10, pan), (7, vol), (91, rev))]
    for c, t, d, k, v in nt:
        a = int(t * 120); ev += [(a, 3, mido.Message("note_on", channel=c, note=k, velocity=v)), (a + max(20, int(d * 120)), 2, mido.Message("note_off", channel=c, note=k))]
    ev.sort(key=lambda x: (x[0], x[1])); u = 0
    for t, _, m in ev:
        tr.append(m.copy(time=t - u)); u = t
    return f, bpm


def grava(estilo, destino, semente=1, seg=72):
    f, bpm = compoe(estilo, semente, seg)
    mid, wav = destino + ".mid", destino + ".wav"
    f.save(mid)
    subprocess.run(["fluidsynth", "-ni", "-q", "-g", "0.6", "-r", "44100", "-F", wav, SF, mid], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    base = "highpass=f=35,acompressor=threshold=-20dB:ratio=2.5:attack=15:release=200"
    m = subprocess.run(["ffmpeg", "-hide_banner", "-t", str(seg), "-i", wav, "-af", base + ",ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    g = -16 - float(m.rsplit("I:", 1)[1].split("LUFS")[0])          # ganho fixo até -16 LUFS + limitador (sem bombear o volume)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-af", f"{base},volume={g:.1f}dB,alimiter=limit=0.85:level=0,atrim=0:{seg},afade=t=out:st={seg-3}:d=3",
                    "-ar", "44100", "-b:a", "112k", destino], check=True)
    os.remove(mid); os.remove(wav)
    print(destino, estilo, bpm, "bpm")


if __name__ == "__main__":
    if len(sys.argv) < 4:
        print(" ".join(E))
    else:
        c, es, nome = sys.argv[1:4]
        os.makedirs(f"trilhas/{c}", exist_ok=True)
        grava(es, f"trilhas/{c}/{nome}.mp3", sys.argv[4] if len(sys.argv) > 4 else random.randint(1, 10**6), int(sys.argv[5]) if len(sys.argv) > 5 else 72)
