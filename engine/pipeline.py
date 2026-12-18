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


def escolhe_trilha(canal):
    """trilha original do canal (engine/trilhas/<canal>/), revezando: a menos usada recentemente"""
    import json, glob, datetime
    base = os.environ.get("ENGINE_REPO", "/home/claude/videos-auto/engine")   # uso.json fica no repositório
    if not os.path.isdir(os.path.join(base, "trilhas")):
        base = os.path.dirname(os.path.abspath(__file__))
    fs = sorted(glob.glob(os.path.join(base, "trilhas", canal, "*.mp3")))
    if not fs:
        return None
    up = os.path.join(base, "trilhas", "uso.json")
    uso = json.load(open(up)) if os.path.exists(up) else {}
    hist = uso.get(canal, [])
    nunca = [f for f in fs if os.path.basename(f) not in hist]
    esc = nunca[0] if nunca else min(fs, key=lambda f: hist.index(os.path.basename(f)))
    hist = [h for h in hist if h != os.path.basename(esc)] + [os.path.basename(esc)]
    uso[canal] = hist
    json.dump(uso, open(up, "w"), ensure_ascii=False, indent=1)
    print("trilha:", esc)
    return esc


def mix(canal=None):
    sh([sys.executable, "render.py", "--sfx"])
    tot = dur("audio/voice.wav") + 0.6
    sh(["ffmpeg", "-v", "error", "-y", "-i", "audio/voice.wav", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100", "-ac", "1", "audio/voice_n.wav"])
    sh(["ffmpeg", "-v", "error", "-y", "-i", "audio/voice_n.wav", "-i", "audio/sfx.wav", "-filter_complex",
        f"[0:a]aresample=44100,aformat=channel_layouts=stereo,apad[v];[1:a]aresample=44100,aformat=channel_layouts=stereo,volume=0.55[f];"
        f"[v][f]amix=inputs=2:normalize=0:duration=first,atrim=0:{tot},alimiter=limit=0.95", "audio/mix_sem_trilha.wav"])
    tr = escolhe_trilha(canal) if canal else None
    if not tr:
        shutil.copy("audio/mix_sem_trilha.wav", "audio/mix.wav")
        return
    # trilha original baixinha, abaixando quando a voz fala (sidechain), com fade no fim
    sh(["ffmpeg", "-v", "error", "-y", "-i", "audio/mix_sem_trilha.wav", "-i", "audio/voice_n.wav", "-stream_loop", "-1", "-i", tr,
        "-filter_complex",
        f"[2:a]aresample=44100,aformat=channel_layouts=stereo,atrim=0:{tot},loudnorm=I=-27:TP=-3,afade=t=in:d=0.8,"
        f"afade=t=out:st={max(0, tot-2)}:d=2[m];[1:a]aresample=44100,aformat=channel_layouts=stereo[sc];"
        f"[m][sc]sidechaincompress=threshold=0.05:ratio=4:attack=25:release=450[md];"
        f"[0:a][md]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95", "audio/mix.wav"])


if __name__ == "__main__":
    if sys.argv[1] == "prep":
        prep(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "mix":                 # mix [canal]  → com a trilha do canal (filmes|curiosidades|anime)
        mix(sys.argv[2] if len(sys.argv) > 2 else None)
    elif sys.argv[1] == "checa":          # trava de dinâmica: nada parado por mais de 1 s
        r = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "checa_parado.py"),
                            sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "1.0", "--sem-legenda-y=1450"])
        sys.exit(r.returncode)
