"""Painel de números para o ciclo de melhoria (pedido do Bruno em 01/01/2027).

Uso: python3 engine/aprender.py <arquivo list_posts com métricas> [outro arquivo...] [--grava]
Junta os posts do Buffer aos vídeos do diário e mostra, por canal: cada vídeo com ≥ 24 h (tempo médio no Instagram, views,
comentários), o placar (últimos 10 vídeos contra os 10 anteriores) e os extremos. --grava → diario_animacao/numeros.json.
Ele só mede. O que continuar, parar e testar é decidido em diario_animacao/aprendizados.md.
"""
import datetime, glob, json, os, statistics as st, sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLAT = ("youtube", "instagram", "tiktok")


def med(xs):
    xs = [x for x in xs if x is not None]
    return round(st.median(xs), 1) if xs else None


def main():
    arqs = [a for a in sys.argv[1:] if not a.startswith("--")]
    posts = {}
    for a in arqs:
        d = json.load(open(a, encoding="utf-8"))
        for b in d if isinstance(d, list) else [d]:
            for e in b.get("edges", []):
                n = e["node"]
                posts[n["id"]] = {"m": {m["type"]: m["value"] for m in n.get("metrics") or []},
                                  "ini": n.get("sentAt") or n.get("dueAt"), "lido": n.get("metricsUpdatedAt")}
    antigos = {}
    saida = os.path.join(REPO, "diario_animacao", "numeros.json")
    if os.path.exists(saida):
        antigos = {v["id"]: v for v in json.load(open(saida, encoding="utf-8"))["videos"]}
    iso = lambda s: datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))
    for vj in glob.glob(os.path.join(REPO, "diario_animacao", "*", "*", "video.json")):
        v = json.load(open(vj, encoding="utf-8")); data, pasta = vj.split(os.sep)[-3:-1]
        r = {"id": f"{pasta.replace('-tarde', '')}-{data}{'-tarde' if pasta.endswith('-tarde') else ''}",
             "canal": pasta.replace("-tarde", ""), "data": data, "rodada": "tarde" if pasta.endswith("-tarde") else "manha",
             "titulo": v.get("titulo", ""), "obra": v.get("obra"), "formato": v.get("formato"), "look": v.get("look"),
             "duracao_s": v.get("duracao_s"), "teste": v.get("teste")}
        achou = False
        for p in PLAT:
            x = posts.get((v.get("buffer") or {}).get(p))
            if not x or not x["m"] or not x["lido"] or not x["ini"]:
                continue
            idade = (iso(x["lido"]) - iso(x["ini"])).total_seconds() / 3600
            if idade < 20:  # cedo demais para julgar
                continue
            achou = True
            r[p] = {"views": x["m"].get("views"), "coment": x["m"].get("comments"), "curtidas": x["m"].get("reactions", x["m"].get("likes")),
                    "tempo_s": next((round(x["m"][k] / (1000 if x["m"][k] > 500 else 1), 1) for k in
                                     ("averageTimeWatched", "averageWatchTime", "avgTimeWatched", "averageViewDuration") if x["m"].get(k)), None)}
        if achou:
            antigos[r["id"]] = {**antigos.get(r["id"], {}), **r}
    vs = sorted(antigos.values(), key=lambda v: (v["data"], v["rodada"] == "tarde"))
    g = lambda v, p, k: (v.get(p) or {}).get(k)
    placar = {}
    for c in sorted({v["canal"] for v in vs}):
        L = [v for v in vs if v["canal"] == c]
        print(f"\n== {c} ({len(L)} vídeos com ≥ 20 h)")
        for v in L:
            print(f"{v['data']} {v['rodada'][:5]:5} IG {str(g(v, 'instagram', 'tempo_s')):>5}s {str(g(v, 'instagram', 'views')):>5} | YT {str(g(v, 'youtube', 'views')):>5}"
                  f" | TT {str(g(v, 'tiktok', 'tempo_s')):>5}s {str(g(v, 'tiktok', 'views')):>5} | com {sum(g(v, p, 'coment') or 0 for p in PLAT):>3} | {v.get('look') or '-':7} {v['titulo'][:52]}")
        bloco = lambda X: {"videos": len(X), "ig_tempo": med([g(v, "instagram", "tempo_s") for v in X]),
                           "ig_views": med([g(v, "instagram", "views") for v in X]), "yt_views": med([g(v, "youtube", "views") for v in X]),
                           "tt_views": med([g(v, "tiktok", "views") for v in X]),
                           "ig_acima_1000": sum((g(v, "instagram", "views") or 0) >= 1000 for v in X)}
        placar[c] = {"ultimos10": bloco(L[-10:]), "10_anteriores": bloco(L[-20:-10])}
        for k, x in placar[c].items():
            print("  ", k, x)
    if "--grava" in sys.argv:
        json.dump({"atualizado": datetime.datetime.now().isoformat(timespec="minutes"), "placar": placar, "videos": vs},
                  open(saida, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("\ngravado", saida)


main()
