"""Fotos de domínio público / licença livre (Wikimedia Commons e NASA), baixadas com calma para não levar bloqueio.

    python3 fotos.py busca "termo em inglês" [n]          → lista títulos File:... com licença
    python3 fotos.py baixa nome "File:Titulo.jpg"          → fotos/ok/nome.jpg (+ créditos em fotos/creditos.json)
    python3 fotos.py nasa  "termo" [n]                     → busca no acervo da NASA (domínio público)
    python3 fotos.py baixa_url nome URL                    → baixa uma URL direta (NASA)
    python3 fotos.py recorta nome                          → fotos/ok/nome.png sem fundo (rembg), maior peça

Regras: só licenças livres (Public domain, CC0, CC BY, CC BY-SA). Nada de foto de gente comum/privada.
O Wikimedia bloqueia por alguns minutos se baixar originais em sequência: este script espera 20 s entre downloads
e tenta de novo com pausa maior se vier erro 429.
"""
import hashlib
import json
import re
import subprocess
import sys
import time
import urllib.parse
from pathlib import Path

UA = "videos-auto/1.0 (https://github.com/Bruunios/videos-auto; bruunios)"
API = "https://commons.wikimedia.org/w/api.php?"
OK = Path("fotos/ok")
RAW = Path("fotos/raw")
LIVRES = ("public domain", "pd", "cc0", "cc by", "cc-by", "no restrictions", "attribution")
_ultimo = Path("/tmp/.fotos_ultimo")


def _curl(url, saida=None, tempo=60):
    cmd = ["curl", "-sS", "-L", "-m", str(tempo), "-A", UA, "-w", "%{http_code}"]
    if saida:
        cmd += ["-o", str(saida)]
    r = subprocess.run(cmd + [url], capture_output=True, text=True)
    return r.stdout[-3:], (None if saida else r.stdout[:-3])


def api(**p):
    p["format"] = "json"
    for k in range(6):
        code, txt = _curl(API + urllib.parse.urlencode(p), tempo=30)
        if code == "200" and txt.startswith("{"):
            time.sleep(1.2)
            return json.loads(txt)
        time.sleep(15 * (k + 1))
    raise SystemExit("Wikimedia não respondeu (limite de acesso). Espere alguns minutos.")


def busca(q, n=12):
    d = api(action="query", generator="search", gsrsearch=q + " filetype:bitmap", gsrnamespace=6, gsrlimit=n,
            prop="imageinfo", iiprop="size|extmetadata")
    out = []
    for pg in sorted(d.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 0)):
        ii = pg["imageinfo"][0]
        m = ii.get("extmetadata", {})
        lic = re.sub("<[^>]+>", "", m.get("LicenseShortName", {}).get("value", ""))
        out.append((pg["title"], ii["width"], ii["height"], lic))
    return out


def info(titulo):
    d = api(action="query", titles=titulo, prop="imageinfo", iiprop="url|size|extmetadata")
    ii = list(d["query"]["pages"].values())[0]["imageinfo"][0]
    m = ii.get("extmetadata", {})
    g = lambda k: re.sub("<[^>]+>", "", m.get(k, {}).get("value", "")).strip()  # noqa: E731
    return dict(titulo=titulo, url=ii["url"], w=ii["width"], h=ii["height"], licenca=g("LicenseShortName"),
                autor=g("Artist")[:120])


def _espera():
    if _ultimo.exists():
        falta = 20 - (time.time() - _ultimo.stat().st_mtime)
        if falta > 0:
            time.sleep(falta)
    _ultimo.touch()


def _baixa(url, destino):
    RAW.mkdir(parents=True, exist_ok=True)
    for k in range(5):
        _espera()
        code, _ = _curl(url, destino, 120)
        if code == "200" and destino.stat().st_size > 10000:
            return True
        time.sleep(60 * (k + 1))
    return False


def _salva(nome, bruto, cred):
    from PIL import Image
    OK.mkdir(parents=True, exist_ok=True)
    im = Image.open(bruto).convert("RGB")
    im.thumbnail((2000, 2000), Image.LANCZOS)
    im.save(OK / f"{nome}.jpg", quality=92)
    cf = Path("fotos/creditos.json")
    cr = json.load(open(cf)) if cf.exists() else {}
    cr[nome] = cred
    json.dump(cr, open(cf, "w"), ensure_ascii=False, indent=1)
    print("ok", nome, im.size, cred.get("licenca", ""))


def baixa(nome, titulo):
    i = info(titulo)
    if not any(k in i["licenca"].lower() for k in LIVRES):
        raise SystemExit(f"licença não livre: {i['licenca']}")
    # miniatura padrão de 1280 px quando a original é grande (mais leve e menos bloqueio)
    n = titulo.split(":", 1)[1].replace(" ", "_")
    h = hashlib.md5(n.encode()).hexdigest()
    q = urllib.parse.quote(n)
    url = i["url"]
    if i["w"] > 1600 and not n.lower().endswith((".tif", ".tiff", ".svg")):
        url = f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/1280px-{q}"
    bruto = RAW / f"{nome}.img"
    if not _baixa(url, bruto) and url != i["url"] and not _baixa(i["url"], bruto):
        raise SystemExit(f"não consegui baixar {titulo}")
    _salva(nome, bruto, i)


def nasa(q, n=10):
    code, txt = _curl("https://images-api.nasa.gov/search?" + urllib.parse.urlencode(
        {"q": q, "media_type": "image", "page_size": n}), tempo=30)
    for it in json.loads(txt)["collection"]["items"][:n]:
        d = it["data"][0]
        print(d["nasa_id"], "|", d.get("title", "")[:70], "|",
              f"https://images-assets.nasa.gov/image/{d['nasa_id']}/{d['nasa_id']}~medium.jpg")


def baixa_url(nome, url):
    bruto = RAW / f"{nome}.img"
    if not _baixa(url, bruto):
        raise SystemExit("falhou")
    _salva(nome, bruto, {"url": url, "licenca": "NASA (domínio público)" if "nasa.gov" in url else "?"})


def recorta(nome):
    import cv2
    import numpy as np
    from PIL import Image
    from rembg import new_session, remove
    im = Image.open(OK / f"{nome}.jpg")
    a = np.asarray(remove(im, session=new_session("isnet-general-use"))).copy()
    m = (a[..., 3] > 128).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    n, lb, st, _ = cv2.connectedComponentsWithStats(m)
    if n > 1:
        keep = (lb == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])).astype(np.uint8)
        a[..., 3] = (a[..., 3] * cv2.dilate(keep, np.ones((3, 3), np.uint8))).astype(np.uint8)
    out = Image.fromarray(a)
    out.crop(out.getbbox()).save(OK / f"{nome}.png")
    print("recorte ok", nome)


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "busca":
        for t in busca(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 12):
            print(f"{t[0]} | {t[1]}x{t[2]} | {t[3]}")
    elif c == "baixa":
        baixa(sys.argv[2], sys.argv[3])
    elif c == "nasa":
        nasa(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 10)
    elif c == "baixa_url":
        baixa_url(sys.argv[2], sys.argv[3])
    elif c == "recorta":
        recorta(sys.argv[2])
