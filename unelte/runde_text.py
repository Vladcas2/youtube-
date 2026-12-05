"""Cartonașele transparente „ROUND N” (la fel ca round-01..20), pentru rundele în plus (ex. 21–40 la Video 12).
Folosire: python3 runde_text.py 21 40 [director]"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "fonturi", "fredoka-latin-700-normal.woff")
OUTD = sys.argv[3] if len(sys.argv) > 3 else os.path.join(HERE, "..", "canal", "imagini", "suprapuneri", "runde")
SIZE, ST, Y = int(os.environ.get("SIZE", 201)), int(os.environ.get("ST", 16)), int(os.environ.get("Y", 192))
for n in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
    s = f"ROUND {n}"; f = ImageFont.truetype(FONT, SIZE)
    im = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((960, Y + 10), s, font=f, fill=(0, 0, 0, 110), anchor="mm", stroke_width=ST, stroke_fill=(0, 0, 0, 110))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    ImageDraw.Draw(im).text((960, Y), s, font=f, fill=(255, 255, 255, 255), anchor="mm", stroke_width=ST, stroke_fill=(59, 42, 32, 255))
    im.save(os.path.join(OUTD, f"round-{n:02d}.png"))
