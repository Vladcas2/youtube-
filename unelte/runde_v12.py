"""Face canal/video-12/imagini/runda-01..40 din siluetele gata făcute (Video 10 + animalele noi), cu cartonașul „ROUND N” nou.
Folosire: python3 runde_v12.py
Siluetele animalelor noi sunt în canal/video-12/imagini/siluete-noi/NN-nume (făcute cu runda_imagini.py / runda_sam.py).
Rundele generate (runda-01..40) nu se urcă pe GitHub: se refac oricând cu scriptul ăsta."""
import os, sys, shutil
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from plan_video12 import ORDER, src, BONUS, B12
C = os.path.join(HERE, "..", "canal"); OVL = os.path.join(C, "imagini", "suprapuneri")
W, H = 1920, 1080
for n, name in enumerate(ORDER, 1):
    v, k = src(name)
    s_dir = f"{C}/video-10/imagini/runda-{k:02d}" if v == "video-10" else f"{C}/video-12/imagini/siluete-noi/{k:02d}-{B12[k - 1]}"
    out = f"{C}/video-12/imagini/runda-{n:02d}"; os.makedirs(out, exist_ok=True)
    for f in ("cadru-0.png", "silueta-fara-semn.png"): shutil.copy(f"{s_dir}/{f}", f"{out}/{f}")
    sil = Image.open(f"{out}/silueta-fara-semn.png").convert("RGB"); c0 = Image.open(f"{out}/cadru-0.png").convert("RGB")
    m = np.abs(np.array(sil).astype(int) - np.array(c0).astype(int)).sum(2) > 30
    ys, xs = np.nonzero(m); cy, cx = ys.mean(), xs.mean(); w, h = sil.size
    base = sil.convert("RGBA").resize((W, H), Image.LANCZOS)
    qq = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    qq.alpha_composite(Image.open(f"{OVL}/semn-intrebare.png"), (int(cx * W / w) - W // 2, int(cy * H / h) - H // 2))
    def save(extra, fn):
        b = base.copy(); b.alpha_composite(qq)
        if extra: b.alpha_composite(Image.open(extra))
        b.convert("RGB").save(f"{out}/{fn}")
    rnd = f"{C}/video-08/imagini/suprapuneri/bonus-round.png" if n == BONUS else f"{OVL}/runde/round-{n:02d}.png"
    save(rnd, "1-round.png"); save(None, "2-silueta.png")
    for j in range(5, 0, -1): save(f"{OVL}/numaratoare/{j}.png", f"3-numaratoare-{j}.png")
    print(n, name, v, k)
