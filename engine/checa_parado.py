"""Trava de dinâmica: acha trechos do vídeo em que NADA de novo acontece na tela.
Uso: python3 checa_parado.py video.mp4 [limite_s=1.0] [--sem-legenda-y=1250]
Sai com código 1 (e lista os trechos) se algum trecho passar do limite.

Como mede: amostra a 10 qps em baixa resolução, ignora a faixa da legenda (que muda sempre) e compensa o
movimento de câmera (deslocamento e zoom leves); um "evento" é quando a imagem muda de verdade depois de
compensar a câmera (personagem gesticula, objeto entra, cena troca, texto aparece...)."""
import subprocess
import sys

import cv2
import numpy as np

FPS_A = 10
LW, LH = 216, 384


def quadros(path):
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-vf", f"fps={FPS_A},scale={LW}:{LH},format=gray", "-f", "rawvideo", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, LH, LW).astype(np.float32)


def mudanca(a, b, corte):
    """diferença entre a e b depois de alinhar b em a (só translação + escala pequena via ECC)"""
    a, b = a[:corte], b[:corte]
    warp = np.eye(2, 3, dtype=np.float32)
    try:
        _, warp = cv2.findTransformECC(a, b, warp, cv2.MOTION_AFFINE,
                                       (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 30, 1e-4), None, 3)
        b2 = cv2.warpAffine(b, warp, (a.shape[1], a.shape[0]), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP,
                            borderMode=cv2.BORDER_REPLICATE)
    except cv2.error:
        b2 = b
    m = 6
    d = np.abs(a[m:-m, m:-m] - b2[m:-m, m:-m])
    return float((d > 22).mean())          # fração de pixels que mudaram de verdade


def analisa(path, limite=1.0, legenda_y=1250):
    q = quadros(path)
    corte = int(legenda_y / 1920 * LH)
    eventos = [0.0]
    serie = []
    for i in range(1, len(q)):
        # compara com 0,3 s atrás: mudanças lentas também contam, ruído de granulado não
        j = max(0, i - 3)
        v = mudanca(q[j], q[i], corte)
        serie.append(v)
        if v > 0.012:
            eventos.append(i / FPS_A)
    dur = len(q) / FPS_A
    eventos.append(dur)
    buracos = []
    ini = eventos[0]
    for t in eventos[1:]:
        if t - ini > limite + 0.05:
            buracos.append((round(ini, 1), round(t, 1)))
        ini = t
    return buracos, dur


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    leg = next((int(a.split("=")[1]) for a in sys.argv if a.startswith("--sem-legenda-y=")), 1250)
    lim = float(args[1]) if len(args) > 1 else 1.0
    b, dur = analisa(args[0], lim, leg)
    if b:
        print(f"TELA PARADA (> {lim} s) em {len(b)} trecho(s) de {dur:.1f} s:")
        for s, e in b:
            print(f"  {s:6.1f} – {e:6.1f} s  ({e - s:.1f} s sem nada novo)")
        sys.exit(1)
    print(f"ok: algo novo na tela a cada {lim} s ou menos ({dur:.1f} s)")
