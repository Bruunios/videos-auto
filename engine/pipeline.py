"""Pipeline de um vídeo. Uso (dentro da pasta de trabalho, que é uma cópia de engine/):
  python3 pipeline.py prep   AUDIO.mp3 ROTEIRO.txt   # corta silêncios + alinha legenda
  python3 render.py --preview                         # confere as cenas (preview/NN.jpg)
  python3 pipeline.py mix <canal>                     # sfx + voz + trilha ORIGINAL do canal (engine/trilhas/<canal>/, revezando)
  OUT=out/final.mp4 python3 render.py                 # vídeo final 1080x1920
  python3 pipeline.py checa out/final.mp4             # trava de dinâmica (nada parado > 1 s)
"""
import os, sys, shutil, subprocess


def sh(cmd, **kw):
    print("+", cmd if isinstance(cmd, str) else " ".join(cmd))
    subprocess.run(cmd, check=True, shell=isinstance(cmd, str), **kw)


def dur(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))


def prep(audio, roteiro):
    os.makedirs("audio", exist_ok=True); os.makedirs("out", exist_ok=True); os.makedirs("cache", exist_ok=True)
    # voz de IA tratada (menos robô): EQ de locutor, compressor, saturação leve, sala pequena, ritmo e micro-variação de tom
    from trata_voz import trata
    ritmo = float(os.environ.get("RITMO", "1.05"))
    trata(audio, "audio/tratada.wav", ritmo)
    sh(["ffmpeg", "-v", "error", "-y", "-i", "audio/tratada.wav", "-b:a", "256k", "audio/raw.mp3"])
    if os.path.abspath(roteiro) != os.path.abspath("roteiro.txt"):
        shutil.copy(roteiro, "roteiro.txt")
    sh('ffmpeg -hide_banner -i audio/raw.mp3 -af silencedetect=noise=-36dB:d=0.12 -f null - 2> audio/sil.txt')
    sh([sys.executable, "audio_cut.py"])
    sh([sys.executable, "align2.py"])
    sh([sys.executable, "refine.py"])   # refina com núcleos silábicos do áudio real
    print("voz final:", round(dur("audio/voice.wav"), 1), "s")


def _trilhas(canal):
    """(arquivos do canal da menos para a mais usada recentemente, caminho do uso.json, uso)"""
    import json, glob
    base = os.environ.get("ENGINE_REPO", "/home/claude/videos-auto/engine")   # uso.json fica no repositório
    if not os.path.isdir(os.path.join(base, "trilhas")):
        base = os.path.dirname(os.path.abspath(__file__))
    fs = sorted(glob.glob(os.path.join(base, "trilhas", canal, "*.mp3")))
    up = os.path.join(base, "trilhas", "uso.json")
    uso = json.load(open(up)) if os.path.exists(up) else {}
    hist = uso.get(canal, [])
    fs.sort(key=lambda f: hist.index(os.path.basename(f)) if os.path.basename(f) in hist else -1)
    return fs, up, uso


def escolhe_trilha(canal, nome=None):
    """trilha original do canal: pelo nome (parte do nome do arquivo; procura também nos outros canais) ou a menos usada"""
    import json, glob
    fs, up, uso = _trilhas(canal)
    esc = next((f for f in fs if nome and nome in os.path.basename(f)), None)
    if nome and not esc:
        esc = next(iter(sorted(glob.glob(os.path.join(os.path.dirname(up), "*", f"*{nome}*.mp3")))), None)
        if not esc:
            print("AVISO: música não encontrada:", nome)
    esc = esc or (fs[0] if fs else None)
    if not esc:
        return None
    b = os.path.basename(esc)
    uso[canal] = [h for h in uso.get(canal, []) if h != b] + [b]
    json.dump(uso, open(up, "w"), ensure_ascii=False, indent=1)
    print("trilha:", esc)
    return esc


def mix(canal=None):
    sh([sys.executable, "render.py", "--sfx"])
    tot = dur("audio/voice.wav") + 0.6
    sh(["ffmpeg", "-v", "error", "-y", "-i", "audio/voice.wav", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100", "-ac", "1", "audio/voice_n.wav"])
    sh(["ffmpeg", "-v", "error", "-y", "-i", "audio/voice_n.wav", "-i", "audio/sfx.wav", "-filter_complex",
        f"[0:a]aresample=44100,aformat=channel_layouts=stereo,apad,asplit[v][vs];[1:a]aresample=44100,aformat=channel_layouts=stereo,volume=0.6[f0];"
        f"[f0][vs]sidechaincompress=threshold=0.08:ratio=2:attack=10:release=200[f];[v][f]amix=inputs=2:normalize=0:duration=first,atrim=0:{tot},alimiter=limit=0.95", "audio/mix_sem_trilha.wav"])
    if not canal or not _trilhas(canal)[0]:
        shutil.copy("audio/mix_sem_trilha.wav", "audio/mix.wav")
        return
    # músicas: a cena que tem musica="nome" troca a trilha ali (transição suave); sem nenhuma, 1 trilha revezando
    import json
    ped = json.load(open("audio/musicas.json")) if os.path.exists("audio/musicas.json") else []
    ped = [(t, n) for t, n in ped if t < tot - 3]
    if not ped or ped[0][0] > 1:
        ped = [(0, None)] + ped
    ped[0] = (0, ped[0][1])
    X = 0.7                                                      # sobreposição na troca
    ent, fl = [], []
    for k, (t, n) in enumerate(ped):
        fim = ped[k + 1][0] + X if k + 1 < len(ped) else tot
        ini = max(0, t - (X if k else 0)); d = fim - ini
        ent += ["-stream_loop", "-1", "-i", escolhe_trilha(canal, n)]
        fl.append(f"[{k}:a]aresample=44100,aformat=channel_layouts=stereo,atrim=0:{d:.3f},loudnorm=I=-25:TP=-3,aresample=44100,"
                  f"afade=t=in:d={X if k else 0.4},afade=t=out:st={max(0, d - (2 if k == len(ped) - 1 else X)):.3f}:d={2 if k == len(ped) - 1 else X},adelay={int(ini * 1000)}:all=1[m{k}]")
    sh(["ffmpeg", "-v", "error", "-y"] + ent + ["-filter_complex", ";".join(fl) + ";" + "".join(f"[m{k}]" for k in range(len(ped))) +
        f"amix=inputs={len(ped)}:normalize=0:duration=longest,apad,atrim=0:{tot}", "audio/trilha.wav"])
    # trilha baixinha, abaixando quando a voz fala (sidechain)
    sh(["ffmpeg", "-v", "error", "-y", "-i", "audio/mix_sem_trilha.wav", "-i", "audio/voice_n.wav", "-i", "audio/trilha.wav", "-filter_complex",
        f"[1:a]aresample=44100,aformat=channel_layouts=stereo,apad[sc];[2:a][sc]sidechaincompress=threshold=0.05:ratio=4:attack=25:release=450[md];"
        f"[0:a][md]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95", "audio/mix.wav"])


if __name__ == "__main__":
    if sys.argv[1] == "prep":
        prep(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "mix":                 # mix [canal]  → com a trilha do canal (filmes|curiosidades|anime)
        mix(sys.argv[2] if len(sys.argv) > 2 else None)
    elif sys.argv[1] == "sons":                # sons <canal> → músicas (da menos usada) e efeitos disponíveis
        from sfx import nomes
        print("músicas:", ", ".join(os.path.basename(f)[:-4] for f in _trilhas(sys.argv[2])[0])); print("efeitos:", ", ".join(nomes()))
    elif sys.argv[1] == "checa":          # trava de dinâmica: nada parado por mais de 1 s
        r = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "checa_parado.py"),
                            sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "1.0", "--sem-legenda-y=1450"])
        sys.exit(r.returncode)
