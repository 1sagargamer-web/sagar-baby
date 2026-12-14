"""Cut characters out of frames with the anime-seg ONNX model (models/anime-seg/isnetis.onnx, weights only).
Usage: python3 scripts/matte.py in1.png [in2.png ...]   ->  in1.cut.png (RGBA)"""
import sys
from pathlib import Path
import numpy as np
import onnxruntime as ort
from PIL import Image

HERE = Path(__file__).resolve().parent.parent
sess = ort.InferenceSession(str(HERE / "models" / "anime-seg" / "isnetis.onnx"), providers=["CPUExecutionProvider"])
SZ = 1024
for p in sys.argv[1:]:
    im = Image.open(p).convert("RGB")
    w, h = im.size
    s = SZ / max(w, h)
    nw, nh = int(round(w * s)), int(round(h * s))
    x = np.zeros((SZ, SZ, 3), dtype=np.float32)
    x[(SZ - nh) // 2:(SZ - nh) // 2 + nh, (SZ - nw) // 2:(SZ - nw) // 2 + nw] = np.asarray(im.resize((nw, nh), Image.BILINEAR)) / 255.0
    x = x.transpose(2, 0, 1)[None]
    m = sess.run(None, {sess.get_inputs()[0].name: x})[0][0, 0]
    m = m[(SZ - nh) // 2:(SZ - nh) // 2 + nh, (SZ - nw) // 2:(SZ - nw) // 2 + nw]
    a = Image.fromarray((np.clip(m, 0, 1) * 255).astype("uint8")).resize((w, h), Image.LANCZOS)
    out = im.copy(); out.putalpha(a)
    out.save(Path(p).with_suffix(".cut.png"))
    print("ok", p)
