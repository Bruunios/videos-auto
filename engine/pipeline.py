"""Pipeline de um vídeo. Uso (dentro da pasta de trabalho, que é uma cópia de engine/):
  python3 pipeline.py prep   AUDIO.mp3 ROTEIRO.txt   # corta silêncios + alinha legenda
  python3 render.py --preview                         # confere as cenas (preview/NN.jpg)
  python3 pipeline.py mix                             # sfx + voz (sem música: evita direitos autorais)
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
    shutil.copy(audio, "audio/raw.mp3")
    if os.path.abspath(roteiro) != os.path.abspath("roteiro.txt"):
        shutil.copy(roteiro, "roteiro.txt")
    sh('ffmpeg -hide_banner -i audio/raw.mp3 -af silencedetect=noise=-36dB:d=0.12 -f null - 2> audio/sil.txt')
    sh([sys.executable, "audio_cut.py"])
    sh([sys.executable, "align2.py"])
    sh([sys.executable, "refine.py"])   # refina com núcleos silábicos do áudio real
    print("voz final:", round(dur("audio/voice.wav"), 1), "s")


def mix():
    sh([sys.executable, "render.py", "--sfx"])
    tot = dur("audio/voice.wav") + 0.6
    sh(["ffmpeg", "-v", "error", "-y", "-i", "audio/voice.wav", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100", "-ac", "1", "audio/voice_n.wav"])
    sh(["ffmpeg", "-v", "error", "-y", "-i", "audio/voice_n.wav", "-i", "audio/sfx.wav", "-filter_complex",
        f"[0:a]aresample=44100,aformat=channel_layouts=stereo,apad[v];[1:a]aresample=44100,aformat=channel_layouts=stereo,volume=0.55[f];"
        f"[v][f]amix=inputs=2:normalize=0:duration=first,atrim=0:{tot},alimiter=limit=0.95", "audio/mix.wav"])


if __name__ == "__main__":
    if sys.argv[1] == "prep":
        prep(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "mix":
        mix()
    elif sys.argv[1] == "checa":          # trava de dinâmica: nada parado por mais de 1 s
        r = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "checa_parado.py"),
                            sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "1.0", "--sem-legenda-y=1450"])
        sys.exit(r.returncode)
