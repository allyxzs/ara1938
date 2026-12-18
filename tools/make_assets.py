#!/usr/bin/env python3
"""Generate print.png, demo.gif and logo.svg for ARA 1938 (PIL, offline)."""
import math, os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACCENT = "#22d3ee"; NAME = "Food Waste Rescue Planner"; NUM = "1938"; MOTIF = "basket"
ROWS = [['Old fish', 200, 'discard'], ['Wilting spinach', 180, 'urgent'], ['Roast chicken', 450, 'urgent'], ['Yogurt', 250, 'urgent'], ['Cooked rice', 600, 'ok']]
KPIS = [['Rescued grams', '1840'], ['Urgent', '3'], ['Discard', '1']]
def rgb(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
A = rgb(ACCENT)
def font(size, bold=True):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if bold else "")
    try: return ImageFont.truetype(p, size)
    except Exception: return ImageFont.load_default()
def base():
    img = Image.new("RGB", (1200, 750), (7, 9, 13)); d = ImageDraw.Draw(img, "RGBA")
    for i in range(750):
        t = i / 750
        d.line([(0, i), (1200, i)], fill=(int(7+18*t), int(9+14*t), int(13+22*t)))
    d.ellipse([-220, -260, 520, 300], fill=A + (46,))
    d.ellipse([820, 430, 1400, 920], fill=A + (34,))
    d.rounded_rectangle([48, 40, 300, 92], 26, fill=(255, 255, 255, 22), outline=(255, 255, 255, 60))
    d.text((74, 54), "ARA " + NUM, font=font(28), fill=(248, 250, 252))
    d.text((48, 118), NAME, font=font(52), fill=(248, 250, 252))
    d.text((50, 184), "Leftovers in the basket, dinner on the table.", font=font(24, False), fill=(203, 213, 225))
    for i, (label, value) in enumerate(KPIS):
        x = 48 + i * 372
        d.rounded_rectangle([x, 238, x + 340, 372], 24, fill=(255, 255, 255, 18), outline=(255, 255, 255, 48))
        d.text((x + 26, 260), label.upper(), font=font(19), fill=(168, 179, 194))
        d.text((x + 26, 292), str(value), font=font(58), fill=A)
    return img, d
def motif(d, upto=99):
    rows = ROWS[:upto]; y = 412
    if MOTIF == "drawers":
        for gi in range(3):
            yy = y + gi * 102
            d.rounded_rectangle([48, yy, 1152, yy + 88], 20, fill=(255,255,255,16), outline=(255,255,255,70), width=2)
            d.rounded_rectangle([520, yy + 66, 680, yy + 76], 5, fill=(255,255,255,110))
            for j, r in enumerate(rows[gi*2:gi*2+2]):
                x = 72 + j * 548
                d.rounded_rectangle([x, yy + 14, x + 500, yy + 58], 14, fill=A + (52,), outline=A + (200,))
                d.text((x + 20, yy + 24), "%s   %s" % (r[0], r[1]), font=font(24), fill=(248,250,252))
    elif MOTIF == "containers":
        for i, r in enumerate(rows[:7]):
            x = 48 + i * 160
            d.rounded_rectangle([x, y, x + 142, y + 300], 20, fill=A + (44,), outline=A + (190,), width=2)
            d.rounded_rectangle([x + 14, y + 16, x + 128, y + 30], 7, fill=(255,255,255,110))
            d.text((x + 16, y + 52), r[0][:12], font=font(19), fill=(253,186,116))
            d.text((x + 16, y + 110), str(r[1]), font=font(46), fill=A)
            d.text((x + 16, y + 190), r[2][:14], font=font(17, False), fill=(226,232,240))
    elif MOTIF == "receipt":
        d.rounded_rectangle([370, y - 6, 830, y + 318], 8, fill=(248, 245, 236))
        d.text((500, y + 14), "ARA " + NUM, font=font(26), fill=(31, 41, 55))
        for i, r in enumerate(rows[:6]):
            yy = y + 66 + i * 40
            d.text((404, yy), r[0][:26], font=font(21, False), fill=(31, 41, 55))
            d.text((700, yy), str(r[1]), font=font(21), fill=(31, 41, 55))
            d.line([(404, yy + 32), (796, yy + 32)], fill=(182, 173, 151), width=1)
    elif MOTIF == "basket":
        for i, r in enumerate(rows[:5]):
            x = 48 + i * 228
            d.rounded_rectangle([x, y + 40, x + 190, y + 250], 22, fill=A + (44,), outline=A + (190,), width=2)
            d.text((x + 18, y + 66), r[0][:15], font=font(20), fill=(248,250,252))
            d.text((x + 18, y + 120), str(r[1]), font=font(44), fill=A)
            d.text((x + 18, y + 196), r[2][:16], font=font(17, False), fill=(203,213,225))
            if i < 4: d.text((x + 192, y + 128), ">", font=font(40), fill=A)
    else:  # layers
        cols = [(248,113,113),(252,165,165),(163,230,53),(101,163,13),(214,163,92),(146,64,14)]
        mx = max(float(r[1]) for r in rows) or 1
        for i, r in enumerate(rows[:6]):
            yy = y + i * 52; w = 420 + int(620 * float(r[1]) / mx)
            d.rounded_rectangle([80, yy, 80 + w, yy + 42], 14, fill=cols[i % len(cols)])
            d.text((104, yy + 8), "%s  %s" % (r[0], r[1]), font=font(21), fill=(17, 24, 39))
def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    img, d = base(); motif(d); img.save(os.path.join(ROOT, "assets", "print.png"))
    frames = []
    for f in range(12):
        img, d = base(); motif(d, upto=max(1, round(len(ROWS) * (f + 1) / 12)))
        d.rounded_rectangle([48, 724, 48 + int(1104 * (f + 1) / 12), 736], 6, fill=A)
        frames.append(img)
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=220, loop=0)
    logo = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120">'
            '<rect width="120" height="120" rx="28" fill="#07090d"/>'
            '<circle cx="60" cy="52" r="30" fill="none" stroke="%s" stroke-width="9"/>'
            '<rect x="34" y="88" width="52" height="10" rx="5" fill="%s"/>'
            '<text x="60" y="62" text-anchor="middle" font-family="sans-serif" font-size="24" '
            'font-weight="bold" fill="#f8fafc">%s</text></svg>\n') % (ACCENT, ACCENT, NUM[-2:])
    with open(os.path.join(ROOT, "assets", "logo.svg"), "w") as fh: fh.write(logo)
    print("assets written for ARA " + NUM)
if __name__ == "__main__": main()
