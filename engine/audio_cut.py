"""Comprime silêncios e gera chunks de fala com tempos no áudio final."""
import json, re, subprocess

RAW = "audio/raw.mp3"
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", RAW]))
vals = re.findall(r"silence_(start|end): ([0-9.]+)", open("audio/sil.txt").read())
sil = []
cur = None
for k, v in vals:
    v = float(v)
    if k == "start":
        cur = v
    else:
        sil.append((cur, v))
        cur = None
if cur is not None:
    sil.append((cur, dur))

PAD = 0.035
speech = []
t = 0.0
for s, e in sil:
    if s - t > 0.05:
        speech.append([max(0, t - (PAD if t > 0 else 0)), min(dur, s + PAD), e - s])
    t = e
if dur - t > 0.05:
    speech.append([t - PAD, dur, 0])

# monta filtro: cada chunk de fala + pausa curta
filt, labels, chunks = [], [], []
out_t = 0.0
for i, (a, b, gap_after) in enumerate(speech):
    filt.append(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[s{i}]")
    labels.append(f"[s{i}]")
    chunks.append({"i": i, "start": round(out_t, 3), "end": round(out_t + (b - a), 3), "gap": gap_after})
    out_t += b - a
    if i < len(speech) - 1:
        pause = 0.04 if gap_after < 0.5 else 0.14
        filt.append(f"anullsrc=r=44100:cl=mono,atrim=0:{pause}[p{i}]")
        labels.append(f"[p{i}]")
        out_t += pause
filt.append("".join(labels) + f"concat=n={len(labels)}:v=0:a=1,aformat=sample_rates=44100:channel_layouts=mono[out]")
open("audio/filter.txt", "w").write(";\n".join(filt))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", RAW, "-filter_complex_script", "audio/filter.txt",
                "-map", "[out]", "-ac", "1", "-ar", "44100", "audio/voice.wav"], check=True)
json.dump(chunks, open("audio/chunks.json", "w"), indent=1)
print(f"original {dur:.1f}s -> {out_t:.1f}s, chunks={len(chunks)}")
