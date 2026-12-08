"""Alinhamento palavra-a-palavra: DP sobre fronteiras de palavra x chunks de fala, peso por sílabas faladas."""
import json, re, math

TEXT = open("roteiro.txt", encoding="utf-8").read()
chunks = json.load(open("audio/chunks.json"))
words_txt = TEXT.replace("\n", " ").split()

U = "zero um dois três quatro cinco seis sete oito nove dez onze doze treze quatorze quinze dezesseis dezessete dezoito dezenove".split()
D = "_ _ vinte trinta quarenta cinquenta sessenta setenta oitenta noventa".split()
C = "_ cento duzentos trezentos quatrocentos quinhentos seiscentos setecentos oitocentos novecentos".split()


def num(n):
    if n < 20: return U[n]
    if n < 100: return D[n // 10] + ("" if n % 10 == 0 else " e " + U[n % 10])
    if n == 100: return "cem"
    if n < 1000: return C[n // 100] + ("" if n % 100 == 0 else " e " + num(n % 100))
    m, r = divmod(n, 1000)
    s = ("mil" if m == 1 else num(m) + " mil")
    return s + ("" if r == 0 else (" e " if r < 100 or r % 100 == 0 else " ") + num(r))


def spoken(w):
    return re.sub(r"\d+", lambda m: " " + num(int(m.group())) + " ", w.lower())


def syl(w):
    s = spoken(w)
    n = len(re.findall(r"[aeiouáéíóúâêôãõày]+", s))
    return max(n, 1)


def wt(w):
    return syl(w) + (0.6 if w[-1] in ".?!:" else 0.3 if w[-1] in ",…" else 0) + (0.4 if "…" in w or "..." in w else 0)


ww = [wt(w) for w in words_txt]
pref = [0.0]
for x in ww: pref.append(pref[-1] + x)
cd = [c["end"] - c["start"] for c in chunks]
rate = sum(cd) / pref[-1]
N, M = len(words_txt), len(chunks)
INF = 1e18
f = [[INF] * (N + 1) for _ in range(M + 1)]
bk = [[None] * (N + 1) for _ in range(M + 1)]
f[0][0] = 0
for j in range(1, M + 1):
    got = cd[j - 1]
    for i in range(0, N + 1):
        best, arg = INF, None
        # chunk vazio (respiração/ruído)
        if f[j - 1][i] + 4.0 < best:
            best, arg = f[j - 1][i] + 4.0, i
        for i0 in range(max(0, i - 30), i):
            if f[j - 1][i0] >= INF: continue
            exp = (pref[i] - pref[i0]) * rate
            c = (math.log(got / exp)) ** 2 * (got + exp) * 3
            last = words_txt[i - 1]
            if last[-1] not in ".,:?!…":
                c += 1.2
            v = f[j - 1][i0] + c
            if v < best:
                best, arg = v, i0
        f[j][i], bk[j][i] = best, arg
i = N
assign = []
for j in range(M, 0, -1):
    i0 = bk[j][i]
    assign.append((j - 1, i0, i))
    i = i0
assign.reverse()
out = []
for cj, i0, i1 in assign:
    if i1 == i0: continue
    s, e = chunks[cj]["start"], chunks[cj]["end"]
    tot = pref[i1] - pref[i0]
    acc = 0
    for k in range(i0, i1):
        a = s + (e - s) * acc / tot
        acc += ww[k] - (0.6 if words_txt[k][-1] in ".?!:" else 0.3 if words_txt[k][-1] in ",…" else 0) * 0.0
        b = s + (e - s) * acc / tot
        out.append({"w": words_txt[k], "s": round(a, 3), "e": round(b, 3)})
json.dump(out, open("audio/words.json", "w"), ensure_ascii=False, indent=0)
bad = [(cj, round(cd[cj], 2), round((pref[i1] - pref[i0]) * rate, 2), " ".join(words_txt[i0:i1])) for cj, i0, i1 in assign if i1 == i0 or abs(math.log(cd[cj] / max((pref[i1] - pref[i0]) * rate, .01))) > 0.35]
for b in bad: print(b)
print(len(out), "palavras", round(rate, 3), "s/sílaba")
