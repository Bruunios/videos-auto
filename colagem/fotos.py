"""Fotos de licença livre para os vídeos, baixadas com calma para não levar bloqueio.

Ordem de procura: 1) acervo (fotos que já usamos, branch `acervo`)  2) Openverse  3) Wikimedia  4) NASA.

    python3 fotos.py acervo_busca "termo"                  → fotos já guardadas no acervo (chave | termos | licença)
    python3 fotos.py acervo_pega nome CHAVE                → fotos/ok/nome.jpg a partir do acervo (+ créditos)
    python3 fotos.py acervo_guarda                         → guarda no acervo todas as fotos de fotos/ok (fim do vídeo)
    python3 fotos.py ov "termo em inglês" [n] [fonte]      → Openverse: 800 mi de imagens livres (Flickr, museus,
                                                             Wikimedia...); só licenças que permitem uso comercial
    python3 fotos.py ov_baixa nome ID                      → fotos/ok/nome.jpg via Openverse (até ~1000 px)
    python3 fotos.py busca "termo em inglês" [n]           → Wikimedia: lista títulos File:... com licença
    python3 fotos.py baixa nome "File:Titulo.jpg"          → fotos/ok/nome.jpg (+ créditos em fotos/creditos.json)
    python3 fotos.py nasa  "termo" [n]                     → busca no acervo da NASA (domínio público)
    python3 fotos.py baixa_url nome URL                    → baixa uma URL direta (NASA)
    python3 fotos.py recorta nome                          → fotos/ok/nome.png sem fundo (rembg), maior peça

Regras: só licenças livres (Public domain, CC0, CC BY, CC BY-SA). Nada de foto de gente comum/privada.
O Wikimedia bloqueia (erro 429) quem faz muitos pedidos juntos: todos os acessos a ele passam por UMA fila
(trava em /tmp/.fotos_trava, vale entre processos), com 20 s entre downloads. Não rode buscas e downloads do
Wikimedia em paralelo para ganhar tempo — a fila já faz isso, e o bloqueio custa muito mais.
Rede liberada nesta rotina: commons/upload.wikimedia.org, api.openverse.org, images-api.nasa.gov, github.
"""
import fcntl
import hashlib
import os
import shutil
import unicodedata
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
_trava = "/tmp/.fotos_trava"
OV = "https://api.openverse.org/v1/images/"
REPO = Path(__file__).resolve().parent.parent
ACERVO = Path(os.environ.get("ACERVO", "/tmp/acervo"))


def _curl(url, saida=None, tempo=60):
    cmd = ["curl", "-sS", "-L", "-m", str(tempo), "-A", UA, "-w", "%{http_code}"]
    if saida:
        cmd += ["-o", str(saida)]
    r = subprocess.run(cmd + [url], capture_output=True, text=True)
    return r.stdout[-3:], (None if saida else r.stdout[:-3])


class _Fila:
    """uma pessoa por vez no Wikimedia (entre processos), com intervalo mínimo entre pedidos"""

    def __init__(self, intervalo):
        self.intervalo = intervalo

    def __enter__(self):
        self.f = open(_trava, "a")
        fcntl.flock(self.f, fcntl.LOCK_EX)
        if _ultimo.exists():
            falta = self.intervalo - (time.time() - _ultimo.stat().st_mtime)
            if falta > 0:
                time.sleep(falta)

    def __exit__(self, *a):
        _ultimo.touch()
        fcntl.flock(self.f, fcntl.LOCK_UN)
        self.f.close()


def api(**p):
    p["format"] = "json"
    for k in range(6):
        with _Fila(2):
            code, txt = _curl(API + urllib.parse.urlencode(p), tempo=30)
        if code == "200" and txt.startswith("{") and "error" not in json.loads(txt):
            return json.loads(txt)
        time.sleep(20 * (k + 1))          # 429 ou "search too busy": espera crescente
    raise SystemExit("Wikimedia não respondeu (limite de acesso). Espere alguns minutos ou use o Openverse.")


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


def _imagem_ok(f):
    try:
        from PIL import Image
        with Image.open(f) as im:
            im.verify()
        return True
    except Exception:
        return False


def _baixa(url, destino, wiki=True):
    RAW.mkdir(parents=True, exist_ok=True)
    for k in range(4):
        if wiki:
            with _Fila(20):
                code, _ = _curl(url, destino, 120)
        else:
            code, _ = _curl(url, destino, 120)
        if code == "200" and _imagem_ok(destino):
            return True
        if not wiki and code in ("424", "404"):        # Openverse não alcança a origem (ex.: Wikimedia bloqueado)
            return False
        espera = (90 if wiki else 15) * (k + 1)
        print(f"  download falhou (HTTP {code}), tentando de novo em {espera} s", file=sys.stderr)
        time.sleep(espera)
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
    if i["w"] > 1280 and not n.lower().endswith((".tif", ".tiff", ".svg")):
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
    if not _baixa(url, bruto, wiki="wikimedia" in url):
        raise SystemExit("falhou")
    _salva(nome, bruto, {"url": url, "licenca": "NASA (domínio público)" if "nasa.gov" in url else "?"})


# ------------------------------------------------------------------ Openverse
def _ov(caminho, **p):
    url = OV + caminho + ("?" + urllib.parse.urlencode(p) if p else "")
    for k in range(4):
        code, txt = _curl(url, tempo=60)
        if code == "200" and txt.startswith("{"):
            return json.loads(txt)
        time.sleep(10 * (k + 1))
    raise SystemExit(f"Openverse não respondeu (HTTP {code})")


def ov(q, n=12, fonte=None):
    p = dict(q=q, page_size=n, license="cc0,pdm,by,by-sa", mature="false")   # sem NC e sem ND (recortamos e tingimos)
    if fonte:
        p["source"] = fonte
    d = _ov("", **p)
    for r in d.get("results", []):
        lic = f'{r["license"]} {r.get("license_version") or ""}'.strip()
        print(f'{r["id"]} | {r.get("width")}x{r.get("height")} | {lic} | {r["source"]} | {r["title"][:70]}')


def ov_baixa(nome, ident):
    r = _ov(ident + "/")
    if r["license"] not in ("cc0", "pdm", "by", "by-sa"):
        raise SystemExit(f"licença não permitida: {r['license']}")
    bruto = RAW / f"{nome}.img"
    if not _baixa(OV + ident + "/thumb/?full_size=true", bruto, wiki=False):
        raise SystemExit("não consegui baixar pelo Openverse")
    _salva(nome, bruto, dict(titulo=r["title"], url=r["foreign_landing_url"], openverse=ident,
                             licenca=f'{r["license"].upper()} {r.get("license_version") or ""}'.strip(),
                             licenca_url=r.get("license_url"), autor=(r.get("creator") or "")[:120],
                             fonte=r["source"], atribuicao=r.get("attribution", "")))


# ------------------------------------------------------------------ acervo (branch `acervo` do repositório)
def _sh(*cmd, cwd=None):
    return subprocess.run(cmd, cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


def _acervo():
    if (ACERVO / ".git").exists():
        subprocess.run(["git", "pull", "-q", "--rebase"], cwd=ACERVO, capture_output=True)
        return ACERVO
    origem = _sh("git", "remote", "get-url", "origin", cwd=REPO)
    r = subprocess.run(["git", "clone", "-q", "--depth", "1", "-b", "acervo", origem, str(ACERVO)],
                       capture_output=True, text=True)
    if r.returncode != 0:                                   # ainda não existe: cria o branch órfão
        ACERVO.mkdir(parents=True, exist_ok=True)
        _sh("git", "init", "-q", cwd=ACERVO)
        _sh("git", "checkout", "-q", "--orphan", "acervo", cwd=ACERVO)
        _sh("git", "remote", "add", "origin", origem, cwd=ACERVO)
        (ACERVO / "fotos").mkdir(exist_ok=True)
        json.dump({}, open(ACERVO / "indice.json", "w"))
    return ACERVO


def _norm(t):
    t = unicodedata.normalize("NFD", t.lower())
    return re.sub(r"[^a-z0-9 ]", " ", "".join(c for c in t if unicodedata.category(c) != "Mn"))


def _chave(cred, nome):
    base = cred.get("titulo") or cred.get("url") or nome
    base = re.sub(r"^file:", "", base, flags=re.I).rsplit(".", 1)[0]
    return re.sub(r"[^a-z0-9]+", "_", _norm(base)).strip("_")[:70] or nome


def acervo_busca(termo):
    A = _acervo()
    idx = json.load(open(A / "indice.json"))
    alvo = _norm(termo).split()
    achou = 0
    for k, v in sorted(idx.items()):
        texto = _norm(" ".join(v.get("termos", [])) + " " + k)
        if all(w in texto for w in alvo):
            achou += 1
            print(f'{k} | {", ".join(v.get("termos", [])[:8])} | {v["credito"].get("licenca", "")} | '
                  f'usada: {", ".join(v.get("usos", []))}')
    if not achou:
        print("(nada no acervo para esse termo)")


def acervo_pega(nome, chave):
    A = _acervo()
    idx = json.load(open(A / "indice.json"))
    if chave not in idx:
        raise SystemExit(f"chave não está no acervo: {chave}")
    OK.mkdir(parents=True, exist_ok=True)
    for ext in (".jpg", ".png"):
        if (A / "fotos" / (chave + ext)).exists():
            shutil.copy(A / "fotos" / (chave + ext), OK / f"{nome}{ext}")
    cf = Path("fotos/creditos.json")
    cr = json.load(open(cf)) if cf.exists() else {}
    cr[nome] = dict(idx[chave]["credito"], acervo=chave)
    json.dump(cr, open(cf, "w"), ensure_ascii=False, indent=1)
    print("ok", nome, "← acervo", chave)


def acervo_guarda(uso=None):
    """guarda no acervo as fotos de fotos/ok (com créditos) e manda para o GitHub"""
    A = _acervo()
    idx = json.load(open(A / "indice.json"))
    cr = json.load(open("fotos/creditos.json"))
    uso = uso or Path.cwd().name
    novos = 0
    for nome, cred in cr.items():
        k = cred.get("acervo") or _chave(cred, nome)
        if k not in idx:
            for ext in (".jpg", ".png"):
                if (OK / f"{nome}{ext}").exists():
                    shutil.copy(OK / f"{nome}{ext}", A / "fotos" / f"{k}{ext}")
            termos = sorted(set(w for w in _norm(nome + " " + k.replace("_", " ")).split() if len(w) > 2))
            idx[k] = dict(termos=termos, credito={c: v for c, v in cred.items() if c != "acervo"}, usos=[])
            novos += 1
        if uso not in idx[k]["usos"]:
            idx[k]["usos"].append(uso)
    json.dump(idx, open(A / "indice.json", "w"), ensure_ascii=False, indent=1, sort_keys=True)
    _sh("git", "add", "-A", cwd=A)
    if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=A).returncode == 0:
        print("acervo: nada novo")
        return
    _sh("git", "-c", "user.name=Claude", "-c", "user.email=noreply@anthropic.com", "commit", "-q", "-m",
        f"acervo: +{novos} fotos ({uso})", cwd=A)
    _sh("git", "push", "-q", "origin", "acervo", cwd=A)
    print(f"acervo: {novos} fotos novas, {len(idx)} no total")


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
    elif c == "ov":
        ov(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 12, sys.argv[4] if len(sys.argv) > 4 else None)
    elif c == "ov_baixa":
        ov_baixa(sys.argv[2], sys.argv[3])
    elif c == "acervo_busca":
        acervo_busca(sys.argv[2])
    elif c == "acervo_pega":
        acervo_pega(sys.argv[2], sys.argv[3])
    elif c == "acervo_guarda":
        acervo_guarda(sys.argv[2] if len(sys.argv) > 2 else None)
