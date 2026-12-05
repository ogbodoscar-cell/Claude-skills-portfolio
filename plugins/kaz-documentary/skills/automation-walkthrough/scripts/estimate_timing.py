#!/usr/bin/env python3
"""Estimate when each script line is spoken, from the pauses in the voiceover.

  estimate_timing.py script.txt voiceover.mp3 [--out timing.json]

script.txt holds one sentence per line. The output is a list of {start, end, text}
that can be pasted into a storyboard as "captions". These are estimates: check them.
"""
import argparse, json, re, subprocess


def syllables(word):
    return max(1, len(re.findall(r"[aeiouy]+", word.lower()))) + (3 if re.search(r"\d", word) else 0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script"); ap.add_argument("audio"); ap.add_argument("--out", default="timing.json")
    a = ap.parse_args()
    lines = [l.strip() for l in open(a.script, encoding="utf-8") if l.strip()]
    if not lines: raise SystemExit("the script file is empty")
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.audio],
                               capture_output=True, text=True, check=True).stdout)
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", a.audio, "-af", "silencedetect=n=-35dB:d=0.2", "-f", "null", "-"],
                         capture_output=True, text=True, check=True).stderr
    starts = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", log)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    if len(ends) < len(starts): ends.append(dur)
    speech, t = [], 0.0
    for s, e in zip(starts, ends):
        if s > t + .02: speech.append((t, s))
        t = e
    if dur > t + .02: speech.append((t, dur))
    if not speech: raise SystemExit("no speech found in the audio")
    total = sum(b - x for x, b in speech)

    def moment(frac):
        left = frac * total
        for x, b in speech:
            if left <= b - x: return x + left
            left -= b - x
        return dur

    weights = [sum(syllables(w) for w in l.split()) for l in lines]
    onsets = [speech[0][0]] + ends
    begin, done, prev = [], 0, -1.0
    for w in weights:
        t = moment(done / sum(weights))
        near = min(onsets, key=lambda e: abs(e - t))
        if abs(near - t) < 1.2 and near > prev: t = near
        t = max(t, prev + .3); begin.append(round(t, 2)); prev = t; done += w
    out = [{"start": s, "end": begin[i+1] if i + 1 < len(begin) else round(dur, 2), "text": lines[i]}
           for i, s in enumerate(begin)]
    json.dump(out, open(a.out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    for o in out: print(f"{o['start']:7.2f} - {o['end']:7.2f}  {o['text']}")
    print(f"\nEstimated timing written to {a.out}. Pauses found: {len(starts)}.")


if __name__ == "__main__":
    main()
