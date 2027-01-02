#!/usr/bin/env python3
"""Plateia simulada de 100 pessoas para Shorts/Reels/TikTok. Só biblioteca padrão + ffmpeg.

  cem.py preparar VIDEO PASTA --roteiro roteiro.txt     -> folhas de quadros + trechos.json
  cem.py roteiro roteiro.txt PASTA [--duracao 63]       -> só trechos.json, para testar o texto antes de gravar a voz
  cem.py simular PASTA [--titulo T]                     -> lê PASTA/notas.json; resultado.json + relatorio.html
  cem.py prever PASTA --id ID --livro previsoes.json    -> guarda a previsão ANTES de postar
  cem.py conferir --livro previsoes.json [--real ID=SEGUNDOS ...]   -> previsão x realidade
"""
import argparse, collections, html, json, math, os, random, re, statistics as st, subprocess

AQUI = os.path.dirname(os.path.abspath(__file__))
PERFIS = os.path.join(AQUI, "..", "references", "perfis.json")
DIM = ["curiosidade", "emocao", "visual", "clareza"]
FRACO = {"curiosidade": "não teve motivo para querer saber o que vem depois", "emocao": "não sentiu nada pela história",
         "visual": "a imagem não prendeu", "clareza": "não entendeu direito"}
NOMES = ("Ana Bia Caio Davi Edu Fabi Gil Hugo Iara João Karen Léo Malu Nando Olívia Paulo Rafa Sara Téo Vivi "
         "Yuri Zeca Duda Igor Lara Mateus Nina Otávio Priscila Renan Sofia Tiago").split()
ler = lambda p: json.load(open(p, encoding="utf-8"))


def gravar(p, d):
    with open(p, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)


def rodar(*c):
    r = subprocess.run(c, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"erro em {c[0]}: {r.stderr[-600:]}")
    return r.stdout


def so_roteiro(a):
    os.makedirs(a.pasta, exist_ok=True); dividir(a, a.duracao, "roteiro")


def preparar(a):
    os.makedirs(a.pasta, exist_ok=True)
    dur = float(rodar("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.video))
    # abertura a cada 0,5 s (12 quadros), depois a cada 2 s em folhas de 15
    esc = "scale=270:-2"
    rodar("ffmpeg", "-y", "-v", "error", "-t", "6", "-i", a.video, "-vf", f"fps=2:round=up,{esc},tile=6x2:padding=4",
          "-frames:v", "1", os.path.join(a.pasta, "folha_00_abertura.jpg"))
    rodar("ffmpeg", "-y", "-v", "error", "-ss", "6", "-i", a.video, "-vf", f"fps=1/2:round=up,{esc},tile=5x3:padding=4",
          os.path.join(a.pasta, "folha_%02d.jpg"))
    dividir(a, dur, os.path.basename(a.video))


def dividir(a, dur, nome):
    trechos = []
    if a.roteiro:
        txt = open(a.roteiro, encoding="utf-8").read().strip()
        frases = [f for f in re.split(r"(?<=[.!?])\s+", txt) if f]
        pesos = [len(f) + 6 for f in frases]  # tempo estimado pelo tamanho da frase + pausa
        t = 0.0
        for f, p in zip(frases, pesos):
            d = dur * p / sum(pesos)
            trechos.append({"ini": t, "fim": t + d, "fala": f})
            t += d
        junto = []  # junta frases muito curtas, menos na abertura
        for x in trechos:
            if junto and x["ini"] > 6 and (x["fim"] - x["ini"] < 2 or junto[-1]["fim"] - junto[-1]["ini"] < 2) \
                    and junto[-1]["ini"] > 6:
                junto[-1]["fim"] = x["fim"]; junto[-1]["fala"] += " " + x["fala"]
            else:
                junto.append(x)
        trechos = junto
    else:
        t = 0.0
        while t < dur - .5:
            f = min(dur, t + (2 if t < 6 else 4)); trechos.append({"ini": t, "fim": f, "fala": ""}); t = f
    for x in trechos:
        x["ini"], x["fim"] = round(x["ini"], 1), round(x["fim"], 1)
    trechos[-1]["fim"] = round(dur, 1)
    gravar(os.path.join(a.pasta, "trechos.json"), {"video": nome, "duracao": round(dur, 1),
           "tempos": "estimados pelo roteiro" if a.roteiro else "fixos, sem roteiro", "trechos": trechos})
    for i, x in enumerate(trechos):
        print(f"{i:2d} {x['ini']:5.1f}-{x['fim']:5.1f}  {x['fala']}")


# ---------- plateia ----------
def plateia(cfg, rng):
    g = []
    for p in cfg["perfis"]:
        for _ in range(p["share"]):
            g.append({"nome": rng.choice(NOMES), "idade": rng.randint(*p["idade"]), "p": p,
                      "som": rng.random() < p["som"],
                      # diferença grande entre pessoas: a maioria sai cedo, poucos ficam até o fim
                      "pac": p["paciencia"] * math.exp(rng.gauss(0, .75))})
    return g


def risco_base(t, a, c):
    return a * math.exp(-t / 2.2) + c


def nota(v, n, ini):
    """Nota 0-10 do trecho para esta pessoa; 5 = vídeo médio do canal."""
    w = v["p"]["gosto"]
    vals = [n[d] for d in DIM]
    if not v["som"]:  # sem som só sobram imagem e texto na tela
        vals = [n.get("sem_som", 4)] * 2 + [n["visual"], n.get("sem_som", 4)]
    s = sum(a * b for a, b in zip(w, vals)) / sum(w)
    for r, f in n.get("riscos", {}).items():
        s -= f["forca"] * v["p"].get("pesa", {}).get(r, .6) * .5
    return max(0, min(10, s))


def assistir(v, trechos, notas, a, c, rng):
    for tr, n in zip(trechos, notas):
        k = math.exp(-.24 * (nota(v, n, tr["ini"]) - 5)) / v["pac"]
        t = tr["ini"]
        while t < tr["fim"]:
            dt = min(.25, tr["fim"] - t)
            if rng.random() < 1 - math.exp(-risco_base(t, a, c) * k * dt):
                return t, tr, n
            t += dt
    return trechos[-1]["fim"], None, None


def motivo(v, n, rng):
    ops = [(f["forca"] * v["p"].get("pesa", {}).get(r, .6), r, f["texto"]) for r, f in n.get("riscos", {}).items()]
    ops += [(max(0, 5.5 - n[d]) * .6 * w / 3, d, FRACO[d]) for d, w in zip(DIM, v["p"]["gosto"])]
    if not v["som"]:
        ops.append((max(0, 7 - n.get("sem_som", 4)) * .8, "sem_som_perde", "sem som não dava para acompanhar"))
    ops.append((.5, "habito", "passou por hábito, nada de errado neste ponto"))
    return rng.choices(ops, [o[0] + 1e-6 for o in ops])[0]


NEUTRO = {**{d: 5 for d in DIM}, "sem_som": 5}


def calibrar(cfg, dur):
    """Ajusta o risco base para que um vídeo nota 5 em tudo dê a média real do canal."""
    r = cfg["referencia"]; tr = [{"ini": 0, "fim": r["duracao_s"]}]
    def mede(a, c):
        rng = random.Random(1); w = []
        for _ in range(12):
            w += [assistir(v, tr, [NEUTRO], a, c, rng)[0] for v in plateia(cfg, rng)]
        return st.mean(w), sum(x >= 3 for x in w) / len(w)
    a, c = .2, .04
    for _ in range(6):
        lo, hi = 0, 2
        for _ in range(11):
            a = (lo + hi) / 2; lo, hi = (a, hi) if mede(a, c)[1] > r["fica_3s"] else (lo, a)
        lo, hi = .001, .5
        for _ in range(11):
            c = (lo + hi) / 2; lo, hi = (c, hi) if mede(a, c)[0] > r["media_s"] else (lo, c)
    return a, c


def checar(trechos, notas):
    if len(trechos) != len(notas):
        raise SystemExit(f"notas.json tem {len(notas)} trechos, trechos.json tem {len(trechos)}")
    for i, n in enumerate(notas):
        for d in DIM + ["sem_som"]:
            if not isinstance(n.get(d), (int, float)) or not 0 <= n[d] <= 10:
                raise SystemExit(f"trecho {i}: falta '{d}' de 0 a 10")
        for r, f in n.get("riscos", {}).items():
            if not (isinstance(f, dict) and 0 <= f.get("forca", -1) <= 3 and f.get("texto")):
                raise SystemExit(f"trecho {i}, risco {r}: use {{\"forca\": 0-3, \"texto\": \"...\"}}")


def simular(a):
    cfg = ler(a.perfis); T = ler(os.path.join(a.pasta, "trechos.json")); N = ler(os.path.join(a.pasta, "notas.json"))
    tr, notas, dur = T["trechos"], N["trechos"], T["duracao"]
    checar(tr, notas)
    A, C = calibrar(cfg, dur)
    medias, hist = [], [0] * (int(dur) + 2)
    saidas = collections.Counter(); mot = collections.defaultdict(collections.Counter); porperfil = collections.defaultdict(list)
    R = 200  # 200 plateias de 100, para o resultado não depender do sorteio
    exemplo, dist = None, None
    grupos = []
    for s in range(R):
        rng = random.Random(1000 + s); g = []
        for v in plateia(cfg, rng):
            t, x, n = assistir(v, tr, notas, A, C, rng)
            m = motivo(v, n, rng) if x else None
            i = tr.index(x) if x else None
            g.append({"nome": v["nome"], "idade": v["idade"], "perfil": v["p"]["nome"], "som": v["som"],
                      "t": round(t, 1), "trecho": i, "motivo": m[2] if m else None})
            porperfil[v["p"]["nome"]].append(t)
            for k in range(int(t) + 1): hist[k] += 1
            if x:
                saidas[i] += 1; mot[i][m[2]] += 1
        medias.append(st.mean(q["t"] for q in g)); grupos.append(g)
    m = st.mean(medias); q = sorted(medias)
    exemplo = min(grupos, key=lambda g: abs(st.mean(x["t"] for x in g) - m))  # a plateia mais típica
    tot = R * 100
    faixa = next(f for f in cfg["referencia"]["faixas"] if m < f["ate"])
    # pior trecho = mais gente saindo por segundo do que um vídeo médio perderia ali
    base_tr = tr; rng = random.Random(5); nb = collections.Counter(); vivos_b = collections.Counter(); vivos = collections.Counter()
    for _ in range(R):
        for v in plateia(cfg, rng):
            t, x, _n = assistir(v, tr, [NEUTRO] * len(tr), A, C, rng)
            if x: nb[tr.index(x)] += 1
            for i, y in enumerate(tr): vivos_b[i] += t > y["ini"]
    for g in grupos:
        for p in g:
            for i, y in enumerate(tr): vivos[i] += p["t"] > y["ini"]
    pontos = []
    for i, y in enumerate(tr):
        perde = saidas[i] / max(1, vivos[i]); normal = nb[i] / max(1, vivos_b[i])
        pontos.append({"trecho": i, "ini": y["ini"], "fim": y["fim"], "fala": y["fala"], "saem": round(saidas[i] / R, 1),
                       "perde": round(perde, 3), "normal": round(normal, 3),
                       "excesso": round((perde - normal) * vivos[i] / R, 1),
                       "motivos": [[t, round(c / R, 1)] for t, c in mot[i].most_common(4)],
                       "conserto": notas[i].get("conserto", "")})
    res = {"titulo": a.titulo or T["video"], "duracao": dur, "media_s": round(m, 1),
           "faixa_s": [round(q[int(.05 * R)], 1), round(q[int(.95 * R)], 1)], "pct_medio": round(m / dur, 3),
           "fica_3s": round(hist[3] / tot, 3), "fim": round(sum(p["trecho"] is None for g in grupos for p in g) / tot, 3),
           "veredito": faixa["nome"], "historico": faixa["historico"], "curva": [round(h / tot, 3) for h in hist[:int(dur) + 1]],
           "pontos": pontos, "perfis": {k: round(st.mean(v), 1) for k, v in porperfil.items()},
           "resumo": N.get("resumo", ""), "plateia": sorted(exemplo, key=lambda x: x["t"]), "referencia_s": cfg["referencia"]["media_s"]}
    gravar(os.path.join(a.pasta, "resultado.json"), res)
    open(os.path.join(a.pasta, "relatorio.html"), "w", encoding="utf-8").write(pagina(res))
    print(f"{res['titulo']}: média {m:.1f} s (plateias entre {res['faixa_s'][0]} e {res['faixa_s'][1]}), "
          f"passam de 3 s {res['fica_3s']:.0%}, até o fim {res['fim']:.0%} -> {faixa['nome']}")
    for p in sorted(pontos, key=lambda p: -p["excesso"])[:4]:
        print(f"  {p['ini']:.0f}-{p['fim']:.0f}s saem {p['saem']} (excesso {p['excesso']:+}): {p['motivos'][0][0]} | {p['fala'][:70]}")


num = lambda x: f"{x:.1f}".replace(".", ",")


def pagina(r):
    e = html.escape; W, H = 720, 230; X = lambda t: 40 + (W - 50) * t / r["duracao"]; Y = lambda v: 10 + (H - 40) * (1 - v)
    linha = " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(r["curva"]))
    pior = [p for p in sorted(r["pontos"], key=lambda p: -p["excesso"]) if p["excesso"] > .3][:3]
    faixas = "".join(f'<rect x="{X(p["ini"]):.1f}" y="10" width="{X(p["fim"]) - X(p["ini"]):.1f}" height="{H - 40}" class="q"/>' for p in pior)
    grade = "".join(f'<line x1="40" x2="{W - 10}" y1="{Y(v)}" y2="{Y(v)}"/><text x="34" y="{Y(v) + 4}" text-anchor="end">{int(v * 100)}</text>' for v in (0, .5, 1))
    eixo = "".join(f'<text x="{X(t):.1f}" y="{H - 8}" text-anchor="middle">{t}s</text>' for t in range(0, int(r["duracao"]), 10))
    cards = "".join(f'<section><h3>{p["ini"]:.0f} a {p["fim"]:.0f} s: saem {p["saem"]:.0f} pessoas</h3><p class="f">“{e(p["fala"])}”</p><p>{e("; ".join(m[0] for m in p["motivos"][:3]))}.</p>'
                    + (f'<p><b>Conserto:</b> {e(p["conserto"])}</p>' if p["conserto"] else "") + "</section>" for p in pior) or "<p>Nenhum trecho perde mais gente que o normal do canal.</p>"
    gente = "".join(f'<tr><td>{e(p["nome"])}, {p["idade"]}</td><td>{e(p["perfil"])}{"" if p["som"] else " (sem som)"}</td><td>{num(p["t"])} s</td><td>{e(p["motivo"] or "viu até o fim")}</td></tr>' for p in r["plateia"])
    perf = "".join(f"<tr><td>{e(k)}</td><td>{num(v)} s</td></tr>" for k, v in sorted(r["perfis"].items(), key=lambda x: -x[1]))
    return f"""<!DOCTYPE html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(r['titulo'])}</title>
<style>:root{{--f:#fff;--t:#1c2024;--s:#5d6670;--l:#dfe3e7;--a:#1769aa;--q:#d9480f}}@media(prefers-color-scheme:dark){{:root{{--f:#15181b;--t:#eceff1;--s:#a3adb7;--l:#343a40;--a:#6db5ee;--q:#ff8b5c}}}}
body{{background:var(--f);color:var(--t);font:16px/1.5 system-ui,sans-serif;max-width:760px;margin:auto;padding:24px 16px}}h1{{font-size:24px;margin:0}}h2{{font-size:19px;margin:32px 0 8px}}h3{{font-size:16px;margin:0}}
.n{{font-size:20px;margin:12px 0}}.s,.f{{color:var(--s)}}svg{{width:100%;height:auto}}svg line{{stroke:var(--l)}}svg text{{fill:var(--s);font-size:12px}}polyline{{fill:none;stroke:var(--a);stroke-width:3}}.q{{fill:var(--q);opacity:.2}}
section{{border-top:1px solid var(--l);padding:12px 0}}p{{margin:4px 0}}table{{width:100%;border-collapse:collapse;font-size:14px}}td{{border-top:1px solid var(--l);padding:6px 8px 6px 0;vertical-align:top}}</style>
<h1>{e(r['titulo'])}</h1><p class="n"><b>{num(r['media_s'])} s</b> de tempo médio, de {num(r['duracao'])} s: {e(r['veredito'])}</p>
<p class="s">De uma plateia de 100 para outra, a média varia entre {num(r['faixa_s'][0])} e {num(r['faixa_s'][1])} s. Diferença menor que isso entre dois vídeos é empate.</p>
<p class="s">No seu histórico do Instagram, {e(r['historico'])}. A média do canal é {num(r['referencia_s'])} s.</p><p>{e(r['resumo'])}</p>
<h2>Quantos ainda estão assistindo</h2><svg viewBox="0 0 {W} {H}" role="img" aria-label="Curva de retenção de 100 espectadores simulados">{faixas}{grade}{eixo}<polyline points="{linha}"/></svg>
<p class="s">De cada 100: {r['fica_3s'] * 100:.0f} passam dos 3 s e {r['fim'] * 100:.0f} chegam ao fim. Em laranja, onde o vídeo perde mais gente que o normal.</p>
<h2>Onde consertar</h2>{cards}<h2>Tempo médio por tipo de pessoa</h2><table>{perf}</table>
<h2>As 100 pessoas</h2><details><summary>Ver quem saiu, quando e por quê</summary><table>{gente}</table></details>
<p class="s">É uma simulação: as notas são de IA e a plateia é inventada. Serve para achar trechos fracos e comparar versões, não para prever views.</p></html>"""


def prever(a):
    L = ler(a.livro) if os.path.exists(a.livro) else {}
    if L.get(a.id, {}).get("real_s") is not None:
        raise SystemExit("esse vídeo já tem resultado real; previsão travada")
    r = ler(os.path.join(a.pasta, "resultado.json"))
    L[a.id] = {"titulo": r["titulo"], "previsto_s": r["media_s"], "veredito": r["veredito"], "real_s": None}
    gravar(a.livro, L); print("previsão guardada:", a.id, r["media_s"])


def conferir(a):
    L = ler(a.livro)
    for x in a.real or []:
        k, v = x.rsplit("=", 1)
        if k not in L: raise SystemExit(f"{k} não tem previsão guardada antes do post")
        L[k]["real_s"] = float(v.replace(",", "."))
    gravar(a.livro, L)
    P = [(k, v["previsto_s"], v["real_s"]) for k, v in L.items() if v["real_s"] is not None]
    for k, p, r in P: print(f"{k}: previsto {p} s, real {r} s ({r - p:+.1f})")
    print(f"{len(P)} vídeos com resultado")
    if len(P) < 10: return print("Com menos de 10 não dá para dizer se a simulação acerta.")
    pares = [(x, y) for i, x in enumerate(P) for y in P[i + 1:] if x[1] != y[1] and x[2] != y[2]]
    ac = sum((x[1] - y[1]) * (x[2] - y[2]) > 0 for x, y in pares) / max(1, len(pares))
    print(f"Ordem certa em {ac:.0%} dos pares (50% = chute). Erro médio {st.mean(abs(r - p) for _, p, r in P):.1f} s; "
          f"chutar sempre a média erraria {st.mean(abs(r - st.mean(x[2] for x in P)) for _, _, r in P):.1f} s.")


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); sp = ap.add_subparsers(required=True)
s = sp.add_parser("preparar"); s.add_argument("video"); s.add_argument("pasta"); s.add_argument("--roteiro"); s.set_defaults(f=preparar)
s = sp.add_parser("roteiro"); s.add_argument("roteiro"); s.add_argument("pasta"); s.add_argument("--duracao", type=float, default=63); s.set_defaults(f=so_roteiro)
s = sp.add_parser("simular"); s.add_argument("pasta"); s.add_argument("--titulo"); s.add_argument("--perfis", default=PERFIS); s.set_defaults(f=simular)
s = sp.add_parser("prever"); s.add_argument("pasta"); s.add_argument("--id", required=True); s.add_argument("--livro", required=True); s.set_defaults(f=prever)
s = sp.add_parser("conferir"); s.add_argument("--livro", required=True); s.add_argument("--real", nargs="*"); s.set_defaults(f=conferir)
if __name__ == "__main__":
    a = ap.parse_args(); a.f(a)
