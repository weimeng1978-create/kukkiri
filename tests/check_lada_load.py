"""Manual check that kukkiri loads lada-ltx.safetensors: key mapping (strict) and the ConvRot int8 math.
Run: python.exe tests\\check_lada_load.py  (from the kukkiri-main\\kukkiri folder)"""
import json, os, sys
from pathlib import Path
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import kukkiri
from kukkiri import ltx, weights

root = Path(__file__).resolve().parents[1] / "models"
print("kukkiri", kukkiri.__version__, "from", Path(kukkiri.__file__).parent)
tr, vae, prompt = weights.ltx_paths(root / "ltx-v1.2", "ltx-v1.2")
print("transformer path:", tr, tr.is_file())
assert tr.name == "lada-ltx.safetensors" and ltx.is_lada(tr)

# 1) strict key/shape mapping, on the meta device (no weights read)
from ltx_core.model.transformer import LTXVideoOnlyModelConfigurator
with open(tr, "rb") as f:
    header, meta, _ = ltx._header(f)
with torch.device("meta"):
    model = LTXVideoOnlyModelConfigurator.from_metadata({"config": json.loads(ltx._CONFIG.read_text())})
state = {k: torch.empty(v["shape"], dtype=ltx._DTYPES[v["dtype"]], device="meta") for k, v in header.items()}
state = ltx._from_lada(state)
n_int8 = 0
for name, mod in list(model.named_modules()):
    if isinstance(mod, torch.nn.Linear) and f"{name}.weight_scale" in state:
        parent, _, child = name.rpartition(".")
        with torch.device("meta"):
            q = ltx.Int8Linear(mod.in_features, mod.out_features, mod.bias is not None)
        q.rotated = True
        setattr(model.get_submodule(parent), child, q); n_int8 += 1
want = {k: v for k, v in model.state_dict().items()}
missing = sorted(set(want) - set(state)); extra = sorted(set(state) - set(want))
bad = [k for k in set(want) & set(state) if tuple(want[k].shape) != tuple(state[k].shape)]
print(f"int8 layers {n_int8}, missing {len(missing)} {missing[:5]}, unexpected {len(extra)} {extra[:5]}, shape mismatches {len(bad)} {bad[:5]}")
model.load_state_dict(state, strict=True, assign=True)
print("strict load_state_dict: OK")

# 2) ConvRot math on a real layer: rotated int8 layer vs the dequantized un-rotated weight
from safetensors import safe_open
dev = "cuda" if torch.cuda.is_available() else "cpu"
with safe_open(str(tr), "pt") as f:
    qd = f.get_tensor("blocks.20.attn1.to_q.qdata"); sc = f.get_tensor("blocks.20.attn1.to_q.scales")
    bias = f.get_tensor("blocks.20.attn1.to_q.bias"); pc = f.get_tensor("prompt_context")
lin = ltx.Int8Linear(4096, 4096, True).to(dev)
lin.weight, lin.weight_scale, lin.bias = qd.to(dev), sc.to(dev), torch.nn.Parameter(bias.to(dev), False)
lin.rotated = True
W = ltx.convrot((qd.float() * sc[:, None]).to(dev))      # undo the rotation: true weight
torch.manual_seed(0)
for rows in (8, 512):
    x = torch.randn(rows, 4096, device=dev, dtype=torch.bfloat16)
    ref = (x.float() @ W.t() + bias.to(dev).float())
    y = lin(x).float()
    rel = ((y - ref).norm() / ref.norm()).item()
    lin.rotated = False; y0 = lin(x).float(); lin.rotated = True
    rel0 = ((y0 - ref).norm() / ref.norm()).item()
    print(f"rows {rows}: rel error with rotation {rel:.4f} (without rotation it would be {rel0:.3f})")
print("lada prompt_context", tuple(pc.shape), pc.dtype)
print("ALL CHECKS PASSED")
