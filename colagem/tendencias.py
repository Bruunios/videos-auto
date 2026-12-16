"""O que o Brasil está procurando agora (para escolher o tema do dia).

    python3 tendencias.py            buscas em alta no Google Brasil + artigos mais lidos da Wikipédia em português (ontem)
    python3 tendencias.py 60         idem, mostrando 60 artigos da Wikipédia
"""
import datetime
import json
import re
import subprocess
import sys

UA = "videos-auto/1.0 (https://github.com/Bruunios/videos-auto)"
IGNORA = ("Especial:", "Wikipédia:", "Ficheiro:", "Categoria:", "Predefinição:", "Portal:", "Main_Page",
          "Página_principal")


def _get(url):
    r = subprocess.run(["curl", "-sS", "-L", "-m", "30", "-A", UA, url], capture_output=True, text=True)
    return r.stdout


def google_trends():
    xml = _get("https://trends.google.com/trending/rss?geo=BR")
    itens = re.findall(r"<item>(.*?)</item>", xml, re.S)
    print("== Google Trends Brasil (buscas em alta agora)")
    for it in itens:
        t = re.search(r"<title>(.*?)</title>", it, re.S)
        v = re.search(r"<ht:approx_traffic>(.*?)</ht:approx_traffic>", it, re.S)
        n = re.findall(r"<ht:news_item_title>(.*?)</ht:news_item_title>", it, re.S)
        noticia = re.sub(r"<!\[CDATA\[|\]\]>", "", n[0]).strip() if n else ""
        print(f"  {t.group(1).strip() if t else '?':40s} {v.group(1).strip() if v else '':>8s}  {noticia[:90]}")


def wikipedia(n=40):
    ontem = datetime.date.today() - datetime.timedelta(days=1)
    url = ("https://wikimedia.org/api/rest_v1/metrics/pageviews/top/pt.wikipedia/all-access/"
           f"{ontem:%Y/%m/%d}")
    try:
        arts = json.loads(_get(url))["items"][0]["articles"]
    except Exception:
        print("== Wikipédia: sem dados de", ontem)
        return
    print(f"== Wikipédia em português — mais lidos em {ontem:%d/%m}")
    k = 0
    for a in arts:
        if a["article"].startswith(IGNORA):
            continue
        print(f"  {a['views']:>8d}  {a['article'].replace('_', ' ')}")
        k += 1
        if k >= n:
            break


if __name__ == "__main__":
    google_trends()
    print()
    wikipedia(int(sys.argv[1]) if len(sys.argv) > 1 else 40)
