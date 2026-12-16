"""Generate per-line narration with Kokoro and write durations to timing.json."""
import json, sys, os, soundfile as sf, numpy as np
from kokoro_onnx import Kokoro
ep, voice, speed = sys.argv[1], sys.argv[2], float(sys.argv[3])
k = Kokoro("/home/user/tools/kokoro/kokoro-v1.0.onnx", "/home/user/tools/kokoro/voices-v1.0.bin")
lines = json.load(open(f"{ep}/vo.json"))
out = f"build/{os.path.basename(ep)}/vo"; os.makedirs(out, exist_ok=True)
timing = []
for l in lines:
    s, sr = k.create(l["text"], voice=voice, speed=speed, lang="en-us" if voice.startswith("a") else "en-gb")
    # trim leading/trailing silence
    idx = np.where(np.abs(s) > 0.01)[0]
    s = s[max(idx[0]-int(.03*sr),0): idx[-1]+int(.12*sr)]
    sf.write(f"{out}/{l['id']}.wav", s, sr)
    timing.append({"id": l["id"], "dur": round(len(s)/sr, 3), "sr": sr})
    print(l["id"], timing[-1]["dur"])
json.dump(timing, open(f"{out}/timing.json", "w"), indent=1)
