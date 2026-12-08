"""Refina tempos dentro de cada chunk usando núcleos silábicos detectados no áudio real."""
import json, re, numpy as np, librosa, scipy.signal as ss
import align2 as A2  # reaproveita syl()

y, sr = librosa.load("audio/voice.wav", sr=16000)
b, a = ss.butter(4, [300 / (sr / 2), 2500 / (sr / 2)], btype="band")
yf = ss.filtfilt(b, a, y)
hop = 160
env = np.sqrt(np.convolve(yf ** 2, np.ones(hop) / hop, mode="same"))[::hop]
env = np.convolve(env, np.hanning(7) / np.hanning(7).sum(), mode="same")
words = json.load(open("audio/words.json"))
chunks = json.load(open("audio/chunks.json"))
out = []
moved = []
for c in chunks:
    ws = [w for w in words if c["start"] - 0.005 <= w["s"] < c["end"] - 0.005]
    if not ws: continue
    sylls = [A2.syl(w["w"]) for w in ws]
    S = sum(sylls)
    i0, i1 = int(c["start"] * 100), int(c["end"] * 100)
    seg = env[i0:i1]
    if len(seg) < 5 or len(ws) == 1:
        out += ws; continue
    pk, _ = ss.find_peaks(seg, distance=8, prominence=seg.max() * 0.08)
    if len(pk) < 2 or not (0.6 <= len(pk) / S <= 1.5):
        out += ws; continue
    # onset de cada núcleo = vale anterior
    ons = []
    for j, p in enumerate(pk):
        lo = pk[j - 1] if j else 0
        v = lo + int(np.argmin(seg[lo:p + 1])) if p > lo else p
        ons.append(v)
    ons[0] = 0
    acc = 0
    for w, n in zip(ws, sylls):
        frac = acc / S
        idx = frac * len(pk)
        j = min(int(round(idx)), len(pk) - 1)
        t = c["start"] + ons[j] / 100.0
        if acc == 0: t = c["start"]
        if abs(t - w["s"]) > 0.25: moved.append((round(w["s"], 2), w["w"], round(t - w["s"], 2)))
        out.append(dict(w=w["w"], s=round(t, 3), e=w["e"]))
        acc += n
# recomputa fins
out.sort(key=lambda w: w["s"])
for k in range(len(out) - 1):
    out[k]["e"] = round(min(max(out[k + 1]["s"], out[k]["s"] + 0.06), out[k]["e"] if out[k]["e"] > out[k + 1]["s"] else out[k + 1]["s"]), 3)
json.dump(out, open("audio/words.json", "w"), ensure_ascii=False, indent=0)
for m in moved: print(m)
print(len(out), "ok")
