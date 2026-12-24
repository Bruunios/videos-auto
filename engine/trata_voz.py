"""Deixa a voz de IA menos "robô": cadeia de estúdio de narrador.
Uso: python3 trata_voz.py entrada.mp3 saida.wav [ritmo=1.05]

O que faz (nesta ordem):
1. tira graves inúteis (< 75 Hz) e o "embolado" em 300 Hz;
2. calor (+2,5 dB em 140 Hz) e presença (+3 dB em 3,2 kHz): voz mais cheia e mais perto, de locutor;
3. de-esser (corta o chiado de "s" entre 6 e 8 kHz) e um pouco de ar (+1,5 dB em 11 kHz);
4. compressor suave + saturação leve de válvula (harmônicos que tiram o som "limpo demais" de sintetizador);
5. sala bem pequena e discreta (reflexões curtas, sem eco aparente): a voz deixa de soar "dentro do computador";
6. ritmo um pouco mais rápido, sem mudar o tom (1,05x: mais energia, melhor retenção);
7. leve variação de tom ao longo do tempo (±0,4%, lenta), que quebra a afinação perfeita de máquina;
8. normaliza para -15 LUFS (o pipeline normaliza de novo no mix).
"""
import subprocess
import sys


def trata(ent, sai, ritmo=1.05):
    cadeia = ",".join([
        "aresample=44100", "aformat=channel_layouts=mono",
        "highpass=f=75",
        "equalizer=f=300:t=q:w=1.2:g=-2.5",
        "equalizer=f=140:t=q:w=0.9:g=2.5",
        "equalizer=f=3200:t=q:w=1.0:g=3",
        "deesser=i=0.4:m=0.5:f=0.5",
        "equalizer=f=11000:t=q:w=1.0:g=1.5",
        "acompressor=threshold=0.09:ratio=3:attack=6:release=90:makeup=1.6",
        "asoftclip=type=tanh:output=0.95",
        # sala pequena: duas reflexões curtas e fracas
        "aecho=0.9:0.9:18|31:0.07|0.045",
        f"atempo={ritmo}",
        # vibrato bem lento e bem fundo raso = micro variação de tom (humana)
        "vibrato=f=0.35:d=0.004",
        "loudnorm=I=-15:TP=-1.5:LRA=9",
        "aresample=44100",
    ])
    # stdin/stdout fechados: com eles abertos o ffmpeg às vezes gerava um wav mudo (24/12)
    for _ in range(3):
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", ent, "-af", cadeia, "-ac", "1", sai], check=True,
                       stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
        vol = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", sai, "-af", "volumedetect", "-f", "null", "-"],
                             stdin=subprocess.DEVNULL, capture_output=True, text=True).stderr
        if "mean_volume: -91" not in vol:
            return
        print("voz tratada saiu muda, refazendo...")
    raise RuntimeError("trata_voz: saída muda")


if __name__ == "__main__":
    trata(sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 1.05)
    print("voz tratada:", sys.argv[2])
