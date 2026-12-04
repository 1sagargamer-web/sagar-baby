"""Split ONE continuous recording into the lines of a day, cutting in the silence between lines.
Usage: python3 split_lines.py <full.wav> <whisper.json> <out_dir> <cut_after_word_text_end_times comma separated seconds>
(the times are the segment ends where one line finishes); writes line-NN.wav and prints each cut point."""
import json, subprocess, sys
full, wj, out, cuts = sys.argv[1], json.load(open(sys.argv[2])), sys.argv[3], [float(x) for x in sys.argv[4].split(",")]
words = wj["words"]; dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", full], capture_output=True, text=True).stdout)
pts = [0.0]
for c in cuts:
    prev = min((w for w in words if w["end"] <= c + 0.05), key=lambda w: abs(w["end"] - c))
    nxt = next((w for w in words if w["start"] >= prev["end"] - 0.001 and w is not prev), None)
    pts.append(round((prev["end"] + (nxt["start"] if nxt else prev["end"] + 0.2)) / 2, 3))
pts.append(dur)
for i in range(len(pts) - 1):
    a, b = pts[i], pts[i + 1]
    af = f"afade=t=in:d=0.02,afade=t=out:st={max(0, b - a - 0.04):.3f}:d=0.04,silenceremove=start_periods=1:start_threshold=-48dB:start_duration=0.02,areverse,silenceremove=start_periods=1:start_threshold=-48dB:start_duration=0.02,areverse,alimiter=limit=0.9"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-to", str(b), "-i", full, "-af", af, "-ar", "24000", f"{out}/line-{i + 1:02d}.wav"], check=True)
    print(f"line {i + 1}: {a:.2f}s - {b:.2f}s")
