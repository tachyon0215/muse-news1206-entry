#!/usr/bin/env python3
"""Draw three candidate layouts for 6 December 2026 world news.

Original drawing code written for this entry. Uses only Pillow.
Stories (all dated / reported 6 Dec 2026, cross-checked):
 1 China tunnel fire kills 26 (AFP / Xinhua / CCTV via multiple outlets)
 2 US F-16 down over Hormuz, pilot rescued by drone boat (AP / WSJ / CNN)
 3 Saudi-led coalition downs missile bound for Riyadh (Manila Times / roundups)
 4 Gunmen attack Pakistan mine camp, hostages killed (Manila Times / Jiji / roundups)
 5 US executes Fort Hood shooter by firing squad, first in 81 years (Jiji / roundups)
 6 Gaza floods raise health risks for families in tents (AP via Manila Times / Ahram)
"""
from PIL import Image, ImageDraw, ImageFont
import os

W = 1024
OUT = os.path.dirname(os.path.abspath(__file__))
FD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

STORIES = [
    ("CHINA", "Tunnel fire kills 26",
     "Truck blaze traps vehicles in a Fujian expressway tunnel",
     (196, 48, 32)),
    ("HORMUZ", "F-16 goes down",
     "Pilot ejects near Oman; a drone boat helps rescue him",
     (32, 84, 150)),
    ("RIYADH", "Missile downed",
     "Saudi-led coalition stops a missile bound for Riyadh",
     (28, 120, 84)),
    ("PAKISTAN", "Mine camp attacked",
     "Gunmen hit a gold-mine camp; hostages are killed",
     (150, 104, 24)),
    ("TEXAS", "Firing-squad execution",
     "US executes the Fort Hood shooter, first in 81 years",
     (96, 64, 140)),
    ("GAZA", "Floods threaten tents",
     "Winter flooding raises health risks for tent families",
     (24, 116, 132)),
]

def wrap(d, text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

def header(d, title_lines, sub):
    d.rectangle([0, 0, W, 150], fill=(16, 22, 38))
    d.text((48, 26), "THE WORLD IN ONE IMAGE", font=font(FD, 44), fill=(255, 255, 255))
    d.text((48, 88), "Sunday 6 December 2026", font=font(FD, 34), fill=(255, 196, 64))
    d.text((W - 48, 96), sub, font=font(FR, 22), fill=(190, 200, 215), anchor="ra")

def icon(d, cx, cy, idx, col):
    d.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], fill=col)
    glyphs = ["26", "F16", "S", "PK", "81", "H2O"]
    g = glyphs[idx]
    f = font(FD, 22 if len(g) <= 3 else 18)
    d.text((cx, cy), g, font=f, fill=(255, 255, 255), anchor="mm")

def panel(d, x, y, w, h, idx, story, big=False):
    tag, head, det, col = story
    d.rounded_rectangle([x, y, x + w, y + h], radius=14, fill=(255, 255, 255),
                        outline=(205, 212, 222), width=2)
    d.rectangle([x, y, x + 10, y + h], fill=col)
    icon(d, x + 62, y + h // 2, idx, col)
    tx = x + 116
    d.text((tx, y + 16), tag, font=font(FD, 19), fill=col)
    hf = font(FD, 30 if big else 27)
    yy = y + 44
    for ln in wrap(d, head, hf, w - 132):
        d.text((tx, yy), ln, font=hf, fill=(18, 24, 36)); yy += 34
    df = font(FR, 21)
    for ln in wrap(d, det, df, w - 132)[:3]:
        d.text((tx, yy + 4), ln, font=df, fill=(70, 80, 96)); yy += 27

def base(sub):
    img = Image.new("RGB", (W, W), (238, 241, 246))
    d = ImageDraw.Draw(img)
    header(d, None, sub)
    return img, d

def cand_a():
    img, d = base("six stories, one day")
    cw, ch, gap, x0, y0 = 452, 262, 24, 48, 182
    for i, s in enumerate(STORIES):
        panel(d, x0 + (i % 2) * (cw + gap), y0 + (i // 2) * (ch + gap), cw, ch, i, s)
    d.text((W // 2, 986), "Sources: AP - AFP - Reuters - Xinhua - Jiji - 6 Dec 2026",
           font=font(FR, 19), fill=(90, 100, 115), anchor="ma")
    return img

def cand_b():
    img, d = base("hero + five")
    panel(d, 48, 182, 928, 300, 0, STORIES[0], big=True)
    y = 514
    for i, s in enumerate(STORIES[1:], start=1):
        panel(d, 48, y, 928, 84, i, s)
        y += 96
    return img

def cand_c():
    img, d = base("one column")
    y = 182
    for i, s in enumerate(STORIES):
        panel(d, 48, y, 928, 124, i, s)
        y += 136
    return img

def final():
    """Selected layout C, refined: source line added in the foot space."""
    img, d = base("six stories, one day")
    y = 182
    for i, s in enumerate(STORIES):
        panel(d, 48, y, 928, 124, i, s)
        y += 136
    d.text((W // 2, 1000), "Sources: AP - AFP - Reuters - Xinhua - Jiji - reported 6 Dec 2026",
           font=font(FR, 19), fill=(90, 100, 115), anchor="ma")
    return img

if __name__ == "__main__":
    cand_a().save(os.path.join(OUT, "cand-a.png"))
    cand_b().save(os.path.join(OUT, "cand-b.png"))
    cand_c().save(os.path.join(OUT, "cand-c.png"))
    final().save(os.path.join(OUT, "entry.png"))
    print("candidates + entry written")
