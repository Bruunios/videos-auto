"""Fórmula do canal (método do vídeo "3.098 Shorts", 24/12):
1) padrão = mediana das views dos últimos 20 vídeos do canal (por plataforma);
2) ACERTO = vídeo com pelo menos 3x o padrão em alguma plataforma;
3) depois de um acerto, os próximos 5 vídeos do canal repetem a fórmula dele (mesmo formato, mesmo tipo de
   primeiro segundo, mesmo tipo de ideia, com uma reviravolta nova);
4) 3+ fracassos seguidos (< 0,5x em todas as plataformas) → trocar o TIPO de ideia (não o horário).

Uso: python3 formula.py <arquivo do list_posts do Buffer com includeMetrics (JSON)> [--grava]
     (na rotina da manhã: list_posts status sent, últimos 10 dias, first 100, includeMetrics true,
      _save_result_to_file true → passe o caminho do arquivo salvo)
Grava diario_animacao/formula.json (com --grava) e imprime o resumo.
"""
import glob, json, os, statistics, sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLAT = ("youtube", "instagram", "tiktok")


def carrega_posts(path):
    d = json.load(open(path))
    blocos = d if isinstance(d, list) else [d]
    posts = {}
    for b in blocos:
        for e in b.get("edges", []):
            n = e["node"]
            posts[n["id"]] = {m["type"]: m["value"] for m in (n.get("metrics") or [])}
    return posts


def videos(posts):
    out = []
    for vj in sorted(glob.glob(os.path.join(REPO, "diario_animacao", "*", "*", "video.json"))):
        v = json.load(open(vj))
        pasta = vj.split(os.sep)[-2]
        canal = v.get("canal") or pasta.replace("-tarde", "")
        b = v.get("buffer", {})
        views = {}
        for p in PLAT:
            m = posts.get(b.get(p))
            if m is None:
                mf = os.path.join(os.path.dirname(vj), "metricas.json")
                if os.path.exists(mf):
                    mm = json.load(open(mf)).get(p, {})
                    if isinstance(mm, dict) and "views" in mm:
                        views[p] = mm["views"]
                continue
            views[p] = m.get("views", 0) or 0
        out.append(dict(data=vj.split(os.sep)[-3], pasta=pasta, canal=canal, titulo=v.get("titulo", ""),
                        tema=v.get("tema", ""), estrutura=v.get("estrutura"), views=views))
    return out


def analisa(vs):
    import datetime
    hoje = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=3)).strftime("%Y-%m-%d")
    vs = [v for v in vs if v["data"] < hoje]   # vídeo de hoje ainda não tem números confiáveis
    res = {}
    for canal in sorted({v["canal"] for v in vs}):
        lst = [v for v in vs if v["canal"] == canal and v["views"]][-20:]
        if not lst:
            continue
        med = {}
        for p in PLAT:
            vals = [v["views"].get(p) for v in lst if v["views"].get(p) is not None]
            vals = [x for x in vals if x > 0]
            med[p] = statistics.median(vals) if vals else 0
        for v in lst:
            v["x"] = {p: round(v["views"].get(p, 0) / med[p], 2) for p in PLAT if med[p]}
            v["acerto"] = any(x >= 3 for x in v["x"].values())
            v["fracasso"] = bool(v["x"]) and all(x < 0.5 for x in v["x"].values())
        acertos = [v for v in lst if v["acerto"]]
        ult = acertos[-1] if acertos else None
        depois = [v for v in lst if ult and (v["data"], v["pasta"]) > (ult["data"], ult["pasta"])] if ult else []
        seguidos = 0
        for v in reversed(lst):
            if v["fracasso"]:
                seguidos += 1
            else:
                break
        if ult and len(depois) < 5:
            acao = (f"REPETIR A FÓRMULA de \"{ult['titulo']}\" ({ult['data']}) — faltam {5 - len(depois)} vídeos: "
                    f"mesmo formato, mesmo tipo de 1º segundo e mesmo tipo de ideia, com reviravolta nova.")
        elif seguidos >= 3:
            acao = f"{seguidos} fracassos seguidos: TROQUE O TIPO DE IDEIA (mantenha horário e formato do canal)."
        else:
            acao = "Sem acerto recente: siga o formato do canal e as listas de temas que mais renderam."
        res[canal] = dict(padrao_mediana=med, acertos=[dict(data=v["data"], titulo=v["titulo"], x=v["x"]) for v in acertos],
                          ultimo_acerto=ult and dict(data=ult["data"], titulo=ult["titulo"], tema=ult["tema"], x=ult["x"]),
                          videos_depois_do_acerto=len(depois), fracassos_seguidos=seguidos, acao=acao)
    return res


if __name__ == "__main__":
    posts = carrega_posts(sys.argv[1]) if len(sys.argv) > 1 and os.path.exists(sys.argv[1]) else {}
    r = analisa(videos(posts))
    for c, x in r.items():
        print(f"== {c}: padrão {x['padrao_mediana']}")
        for a in x["acertos"]:
            print(f"   ACERTO {a['data']} {a['titulo']} {a['x']}")
        print("   →", x["acao"])
    if "--grava" in sys.argv:
        json.dump(r, open(os.path.join(REPO, "diario_animacao", "formula.json"), "w"), ensure_ascii=False, indent=1)
        print("gravado diario_animacao/formula.json")
