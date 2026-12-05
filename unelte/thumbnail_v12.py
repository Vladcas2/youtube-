"""Thumbnail Video 12 („Guess 40 Animals”): animale decupate din imaginile desenate (masca din silueta rundei),
câteva în culori, câteva ca siluete cu „?”, Pip în colț și „40” mare. Cu și fără text."""
import os, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage as nd
HERE = os.path.dirname(os.path.abspath(__file__)); C = os.path.join(HERE, "..", "canal")
R = f"{C}/video-12/imagini"; T = f"{C}/video-12/thumbnail"
FONT = os.path.join(HERE, "fonturi", "fredoka-latin-700-normal.woff"); BROWN = (59, 42, 32, 255)
W, H = 1280, 720
import sys; sys.path.insert(0, HERE); from plan_video12 import ORDER

def cut(name, silhouette=False):
    n = ORDER.index(name) + 1; d = f"{R}/runda-{n:02d}"
    c0 = Image.open(f"{d}/cadru-0.png").convert("RGB"); s = Image.open(f"{d}/silueta-fara-semn.png").convert("RGB")
    m = np.abs(np.array(s).astype(int) - np.array(c0).astype(int)).sum(2) > 30
    m = nd.binary_fill_holes(nd.binary_closing(m, np.ones((5, 5))))
    ys, xs = np.nonzero(m); box = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    rgb = np.array(s if silhouette else c0); a = (m * 255).astype("uint8")
    im = Image.fromarray(np.dstack([rgb, a])).crop(box)
    # contur alb tip abțibild
    al = np.array(im)[..., 3] > 0; pad = 14
    big = np.pad(al, pad); ring = nd.binary_dilation(big, iterations=9)
    out = Image.new("RGBA", (big.shape[1], big.shape[0]), (0, 0, 0, 0))
    out.alpha_composite(Image.fromarray(np.dstack([np.full(big.shape + (3,), 255, "uint8"), (ring * 255).astype("uint8")])))
    out.alpha_composite(im, (pad, pad))
    if silhouette:
        q = Image.open(f"{C}/imagini/suprapuneri/semn-intrebare.png"); q = q.crop(q.getbbox())
        qh = int(min(out.size) * 0.55); q = q.resize((int(q.width * qh / q.height), qh), Image.LANCZOS)
        cy, cx = nd.center_of_mass(big); out.alpha_composite(q, (int(cx - q.width / 2), int(cy - q.height / 2)))
    return out

def place(im, el, cx, cy, h):
    el = el.resize((int(el.width * h / el.height), h), Image.LANCZOS)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); a = el.split()[3].point(lambda v: v * 0.45)
    sh.paste(Image.new("RGBA", el.size, (0, 0, 0, 255)), (int(cx - el.width / 2) + 8, int(cy - h / 2) + 10), a)
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8))); im.alpha_composite(el, (int(cx - el.width / 2), int(cy - h / 2)))

def bg():
    y, x = np.mgrid[0:H, 0:W]; r = np.hypot(x - 860, y - 330) / 900
    c = np.array([255, 226, 92.]) * (1 - r[..., None]) + np.array([255, 150, 60.]) * r[..., None]
    ang = np.arctan2(y - 330, x - 860); rays = (np.sin(ang * 14) > 0.55)[..., None]
    c = c * (1 - 0.10 * rays) + 255 * 0.10 * rays
    return Image.fromarray(c.clip(0, 255).astype("uint8")).convert("RGBA")

def text(im, xy, s, size, fill, anchor="mm"):
    f = ImageFont.truetype(FONT, size); st = max(6, size // 9)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((xy[0] + 4, xy[1] + 8), s, font=f, fill=(0, 0, 0, 130), anchor=anchor, stroke_width=st, stroke_fill=(0, 0, 0, 130))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)))
    ImageDraw.Draw(im).text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=st, stroke_fill=BROWN)

def make(with_text, name):
    im = bg()
    place(im, cut("elephant", True), 700, 250, 300)
    place(im, cut("gorilla", True), 1130, 230, 290)
    place(im, cut("peacock", True), 1150, 560, 270)
    place(im, cut("lion"), 880, 440, 420)
    place(im, cut("cow"), 620, 560, 250)
    pip = Image.open(f"{C}/imagini/pip/pip-decupat.png").convert("RGBA")
    place(im, pip, 150, 590, 250)
    if with_text:
        text(im, (240, 90), "GUESS", 110, (255, 255, 255, 255))
        text(im, (240, 265), "40", 250, (255, 210, 63, 255))
        text(im, (240, 425), "ANIMALS", 92, (255, 255, 255, 255))
    else:
        text(im, (230, 230), "40", 300, (255, 210, 63, 255))
    im.convert("RGB").save(f"{T}/{name}", quality=92)
make(True, "guess-40-text.jpg"); make(False, "guess-40.jpg"); print("gata")
