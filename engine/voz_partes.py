"""Voz em partes: o motor MiniMax do Higgsfield "trava" em textos longos (sai um pedaço repetido, como um
metrônomo, e a voz fica com 2x o tempo). Em partes curtas (≤ 170 caracteres) ele fica perfeito.

  python3 voz_partes.py partes roteiro.txt            → partes.json (lista de textos; gere 1 áudio por parte)
  python3 voz_partes.py checa parte_00.mp3 "texto"    → ok / DEFEITO (duração fora do esperado ou batida repetida)
  python3 voz_partes.py junta saida.mp3 p0.mp3 p1.mp3 ...  → junta na ordem, com respiro de 0,12 s
"""
import json
import re
import subprocess
import sys

import numpy as np

LIM = 170


def partes(roteiro):
    t = re.sub(r"\s+", " ", open(roteiro).read()).strip()
    frases = re.findall(r"[^.?!]+[.?!]+|[^.?!]+$", t)
    out, cur = [], ""
    for f in (x.strip() for x in frases if x.strip()):
        if cur and len(cur) + len(f) + 1 > LIM:
            out.append(cur)
            cur = f
        else:
            cur = (cur + " " + f).strip()
    if cur:
        out.append(cur)
    return out


def _dur(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                          "csv=p=0", f]))


def checa(f, texto):
    d = _dur(f)
    n = len(texto.split())
    esperado = n / 2.4
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", "silencedetect=noise=-36dB:d=0.25", "-f", "null",
                          "-"], capture_output=True, text=True).stderr
    fins = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    passos = np.diff(fins) if len(fins) > 2 else np.array([])
    batida = False
    for i in range(len(passos) - 7):
        janela = passos[i:i + 8]
        if janela.std() < 0.05 and janela.mean() < 1.2:
            batida = True
            break
    ruim = batida or d > esperado * 1.7 + 1.5 or d < esperado * 0.45
    return (not ruim), d, esperado, batida


def junta(saida, arquivos):
    filt = ""
    for i in range(len(arquivos)):
        filt += f"[{i}:a]aresample=44100,aformat=channel_layouts=mono,apad=pad_dur=0.12[a{i}];"
    filt += "".join(f"[a{i}]" for i in range(len(arquivos))) + f"concat=n={len(arquivos)}:v=0:a=1[o]"
    cmd = ["ffmpeg", "-v", "error", "-y"]
    for a in arquivos:
        cmd += ["-i", a]
    subprocess.run(cmd + ["-filter_complex", filt, "-map", "[o]", "-b:a", "256k", saida], check=True)


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "partes":
        p = partes(sys.argv[2])
        json.dump(p, open("partes.json", "w"), ensure_ascii=False, indent=1)
        for i, x in enumerate(p):
            print(i, len(x), x)
    elif c == "checa":
        ok, d, e, b = checa(sys.argv[2], sys.argv[3])
        print(("ok" if ok else "DEFEITO") + f": {d:.1f} s (esperado ~{e:.1f} s){' batida repetida' if b else ''}")
        sys.exit(0 if ok else 1)
    elif c == "junta":
        junta(sys.argv[2], sys.argv[3:])
        print("voz junta:", sys.argv[2], f"{_dur(sys.argv[2]):.1f} s")
