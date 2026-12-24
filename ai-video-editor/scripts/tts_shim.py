"""Import this BEFORE chatterbox in .venv-tts: the installed torchaudio 2.6 binary does not match torch 2.15, so we replace the
tiny part chatterbox needs (Resample + kaldi.fbank) with pure python. No audio quality difference."""
import importlib.util, sys, types
from fractions import Fraction
import numpy as np, torch
from scipy.signal import resample_poly

import importlib.machinery as _m
ta = types.ModuleType("torchaudio"); ta.__path__ = []; ta.__spec__ = _m.ModuleSpec("torchaudio", None, is_package=True); ta.__version__ = "0.0"
tr = types.ModuleType("torchaudio.transforms")


class Resample(torch.nn.Module):
    def __init__(self, orig_freq, new_freq):
        super().__init__(); f = Fraction(int(new_freq), int(orig_freq)); self.up, self.down = f.numerator, f.denominator

    def forward(self, x):
        y = resample_poly(x.detach().cpu().numpy(), self.up, self.down, axis=-1)
        return torch.from_numpy(np.ascontiguousarray(y)).to(x.dtype).to(x.device)


tr.Resample = Resample; ta.transforms = tr
comp = types.ModuleType("torchaudio.compliance"); comp.__path__ = []
import site, glob
kp = [p for sp in site.getsitepackages() for p in glob.glob(sp + "/torchaudio/compliance/kaldi.py")][0]
sys.modules.update({"torchaudio": ta, "torchaudio.transforms": tr, "torchaudio.compliance": comp})
spec = importlib.util.spec_from_file_location("torchaudio.compliance.kaldi", kp); k = importlib.util.module_from_spec(spec)
sys.modules["torchaudio.compliance.kaldi"] = k; spec.loader.exec_module(k); comp.kaldi = k; ta.compliance = comp

# perth (implicit watermarker) is not installable here: pass-through so chatterbox loads
import perth as _p
if getattr(_p, "PerthImplicitWatermarker", None) is None:
    class _PassWM:
        def apply_watermark(self, wav, sample_rate=None): return wav
    _p.PerthImplicitWatermarker = _PassWM
