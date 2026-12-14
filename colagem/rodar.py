"""Comandos do vídeo de colagem. Rode DENTRO da pasta de trabalho (que tem video.json, roteiro.txt, cenas.py, fotos/).

    python3 $C/rodar.py prep voz.mp3            corta silêncios e alinha as palavras (audio/words.json, audio/voice.wav)
    python3 $C/rodar.py frases                  mostra a narração com os tempos (para escrever cenas.py)
    python3 $C/rodar.py quadros [1,3]           prévia: 1 quadro a cada 1,5 s de cada segmento → out/folha_N.jpg
    python3 $C/rodar.py video                   renderiza todos os segmentos (2 processos) → out/sN.mp4
    python3 $C/rodar.py final                   junta, efeitos + voz (sem música), legenda karaokê, capa → out/final.mp4
($C = caminho desta pasta colagem/)
"""
import importlib.util
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ENGINE = AQUI.parent / "engine"


def sh(cmd):
    print("+", cmd if isinstance(cmd, str) else " ".join(map(str, cmd)))
    subprocess.run(cmd, check=True, shell=isinstance(cmd, str))


def dur(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                          "csv=p=0", str(f)]))


def segs():
    sys.path.insert(0, str(AQUI))
    import kit as K
    spec = importlib.util.spec_from_file_location("cenas", Path.cwd() / "cenas.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return K, m.SEGS


def prep(audio):
    for f in ("audio_cut.py", "align2.py", "refine.py", "pipeline.py"):
        shutil.copy(ENGINE / f, f)
    sh([sys.executable, "pipeline.py", "prep", audio, "roteiro.txt"])
    for f in ("audio_cut.py", "align2.py", "refine.py", "pipeline.py"):
        os.remove(f)


def frases():
    W = json.load(open("audio/words.json"))
    linha, st = [], None
    for w in W:
        st = w["s"] if st is None else st
        linha.append(w["w"])
        if w["w"][-1] in ".?:,!" or len(linha) >= 9:
            print(f"{st:6.2f}-{w['e']:6.2f}  {' '.join(linha)}")
            linha, st = [], None
    print("fim da voz:", W[-1]["e"])


def _um(i, modo, tempos=None):
    K, S = segs()
    s = K.montar(S[i]())
    if modo == "quadros":
        qs = [int(round((t - s.t0) * 24)) for t in tempos] if tempos else list(range(6, s.n, 36))
        K.M.render(s.c, s.cam, K.fundo(s), s.n, K.OUT / f"q_{s.nome}", quadros=qs, transicoes=s.trans)
        sh(f"ffmpeg -v error -y -pattern_type glob -i '{K.OUT}/q_{s.nome}/q*.png' -vf scale=216:-1,tile=8x2 "
           f"-frames:v 1 {K.OUT}/folha_{i + 1}.jpg")
    else:
        K.M.render(s.c, s.cam, K.fundo(s), s.n, K.OUT / f"s{i + 1}.mp4", transicoes=s.trans, crf=20)
    print("ok", s.nome, s.n)


def checa():
    K, S = segs()
    ss = [f() for f in S]
    t = 0.0
    for s in ss:
        assert abs(s.t0 - t) < 1e-6, f"{s.nome}: começa em {s.t0}, devia começar em {t} (sem buracos)"
        assert abs(s.t0 * 4 - round(s.t0 * 4)) < 1e-6, f"{s.nome}: t0 deve ser múltiplo de 0,25 s"
        t = s.t1
    assert abs(t - K.DUR) < 1e-6, f"o último segmento deve terminar em K.DUR={K.DUR} (termina em {t})"
    print("segmentos ok:", len(ss), "duração", K.DUR)
    return len(ss)


def todos(modo, quais=None, tempos=None):
    n = checa()
    idx = quais or list(range(n))
    if modo == "quadros" and tempos:
        for i in idx:
            _um(i, modo, tempos)
        return
    # 2 processos em paralelo (a máquina tem 2 núcleos)
    metades = [idx[0::2], idx[1::2]]
    ps = [subprocess.Popen([sys.executable, __file__, "_lote", modo, ",".join(map(str, m))]) for m in metades if m]
    for p in ps:
        if p.wait() != 0:
            raise SystemExit("falha na renderização")


def escolhe_trilha(canal):
    """reveza as trilhas originais do canal (colagem/trilhas/<canal>/): usa a que está há mais tempo sem tocar"""
    pasta = AQUI / "trilhas" / canal
    uso_f = AQUI / "trilhas" / "uso.json"
    uso = json.load(open(uso_f)) if uso_f.exists() else {}
    faixas = sorted(pasta.glob("*.mp3"))
    escolhida = min(faixas, key=lambda f: (uso.get(f"{canal}/{f.name}", ""), f.name))
    import datetime
    uso[f"{canal}/{escolhida.name}"] = datetime.datetime.now().isoformat(timespec="seconds")
    json.dump(uso, open(uso_f, "w"), indent=1, sort_keys=True)
    return escolhida


def final():
    K, S = segs()
    n = len(S)
    out = K.OUT
    with open(out / "lista.txt", "w") as f:
        for i in range(n):
            f.write(f"file 's{i + 1}.mp4'\n")
    sh(f"ffmpeg -v error -y -f concat -safe 0 -i {out}/lista.txt -c copy {out}/cenas.mp4")
    sys.path.insert(0, str(AQUI))
    import sfx_col
    ss = [K.montar(f()) for f in S]
    sfx_col.gerar(ss, K.DUR, out / "sfx.wav")
    d = K.DUR
    trilha = escolhe_trilha(K.CANAL)
    print("trilha:", trilha)
    sh(["ffmpeg", "-v", "error", "-y", "-i", "audio/voice.wav", "-i", str(out / "sfx.wav"), "-stream_loop", "-1",
        "-i", str(trilha), "-filter_complex",
        f"[0:a]aresample=48000,pan=stereo|c0=c0|c1=c0,loudnorm=I=-15:TP=-1.5:LRA=11,apad=whole_dur={d}[v];"
        f"[v]asplit[v1][v2];"
        f"[2:a]aresample=48000,atrim=0:{d},loudnorm=I=-26:TP=-3,afade=t=in:d=1.2,afade=t=out:st={d - 2.5}:d=2.5[m];"
        f"[m][v2]sidechaincompress=threshold=0.05:ratio=4:attack=25:release=450[md];"
        f"[1:a]aresample=48000,volume=1.4[s];[v1][md][s]amix=inputs=3:normalize=0:duration=first,"
        f"alimiter=limit=0.89[o]", "-map", "[o]", "-t", str(d), "-c:a", "pcm_s16le", str(out / "mix.wav")])
    sh(["ffmpeg", "-v", "error", "-y", "-i", str(out / "cenas.mp4"), "-i", str(out / "mix.wav"), "-map", "0:v",
        "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", str(out / "com_som.mp4")])
    import legenda_karaoke as LK
    LK.aplicar("audio/words.json", str(out / "com_som.mp4"), str(out / "legendado.mp4"), K.TEMA["destaque"])
    capa = out / "capa.jpg"
    if capa.exists():
        import capa as CP
        CP.carimba(str(out / "legendado.mp4"), str(capa), str(out / "final.mp4"))
    else:
        shutil.copy(out / "legendado.mp4", out / "final.mp4")
    print("FINAL:", out / "final.mp4", round(dur(out / "final.mp4"), 2), "s",
          round((out / "final.mp4").stat().st_size / 1e6, 1), "MB")


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "prep":
        prep(sys.argv[2])
    elif c == "frases":
        frases()
    elif c == "checa":
        checa()
    elif c == "quadros":
        q = [int(x) - 1 for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else None
        todos("quadros", q, [float(t) for t in sys.argv[3].split(",")] if len(sys.argv) > 3 else None)
    elif c == "video":
        todos("video", [int(x) - 1 for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else None)
    elif c == "_lote":
        for i in sys.argv[3].split(","):
            _um(int(i), sys.argv[2])
    elif c == "final":
        final()
