"""Thumbnail Video 11: mașina de poliție devine siluetă cu „?” (GrabCut, fără modele AI); cu și fără „WHO SAID VROOM VROOM?”."""
import os, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage as nd
HERE = os.path.dirname(os.path.abspath(__file__)); T = os.path.join(HERE, "..", "canal", "video-11", "thumbnail")
FONT = os.path.join(HERE, "fonturi", "fredoka-latin-700-normal.woff"); BROWN = (59, 42, 32, 255)
src = Image.open(f"{T}/sursa.jpg").convert("RGB"); a = np.array(src)[..., ::-1].copy(); h, w = a.shape[:2]
rect = (1050, 395, 1930 - 1050, 1020 - 395)
gm = np.full((h, w), cv2.GC_BGD, np.uint8); bg, fg = np.zeros((1, 65)), np.zeros((1, 65))
gm[520:1010, 1060:1925] = cv2.GC_PR_FGD            # caroseria
gm[420:525, 1340:1700] = cv2.GC_PR_FGD             # girofarul
gm[620:900, 1250:1800] = cv2.GC_FGD                # sigur mașina (parbriz, capotă, uși)
gm[440:500, 1380:1660] = cv2.GC_FGD                # sigur girofarul
gm[520:640, 1060:1220] = cv2.GC_PR_BGD; gm[520:640, 1800:1925] = cv2.GC_PR_BGD   # colțurile de sus (cer/unde)
cv2.grabCut(a, gm, None, bg, fg, 8, cv2.GC_INIT_WITH_MASK)
m = (gm == cv2.GC_FGD) | (gm == cv2.GC_PR_FGD)
m = nd.binary_fill_holes(nd.binary_opening(m, np.ones((5, 5))))
lab, k = nd.label(m); m = lab == (np.argmax(nd.sum(m, lab, range(1, k + 1))) + 1)
m = nd.binary_fill_holes(nd.binary_closing(m, np.ones((7, 7))))
q = Image.open(os.path.join(HERE, "..", "canal", "imagini", "suprapuneri", "semn-intrebare.png")); q = q.crop(q.getbbox())
cx, cy = 1490, 760
def make(text, name):
    g = np.array(src).astype(float)
    gl = nd.gaussian_filter(nd.binary_dilation(m, iterations=22).astype(float), 16)[..., None]
    g = g * (1 - 0.85 * gl) + np.array([255, 236, 120.]) * 0.85 * gl
    g[m] = [22, 20, 24]
    im = Image.fromarray(g.clip(0, 255).astype("uint8")).convert("RGBA")
    qh = 380; qq = q.resize((int(q.width * qh / q.height), qh), Image.LANCZOS); im.alpha_composite(qq, (cx - qq.width // 2, cy - qq.height // 2))
    im = im.resize((1280, 720), Image.LANCZOS); d = ImageDraw.Draw(im)
    if text:
        f = ImageFont.truetype(FONT, 84); s = "WHO SAID VROOM VROOM?"
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((46, 30), s, font=f, fill=(0, 0, 0, 130), stroke_width=11, stroke_fill=(0, 0, 0, 130))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6))); d = ImageDraw.Draw(im)
        d.text((40, 22), s, font=f, fill=(255, 255, 255, 255), stroke_width=11, stroke_fill=BROWN)
    r = 62; bx, by = 1280 - r - 22, (r + 150) if text else (r + 22)
    d.ellipse((bx - r - 6, by - r - 6, bx + r + 6, by + r + 6), fill=(255, 255, 255, 255)); d.ellipse((bx - r, by - r, bx + r, by + r), fill=(229, 45, 39, 255))
    d.text((bx, by), "20", font=ImageFont.truetype(FONT, 72), fill="white", anchor="mm", stroke_width=6, stroke_fill=BROWN)
    im.convert("RGB").save(f"{T}/{name}", quality=92)
make(True, "vroom-text.jpg"); make(False, "vroom.jpg"); print("gata")
