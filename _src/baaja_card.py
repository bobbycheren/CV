"""Share card (1200x630) for BAAJA for West Virginians: house style, cover page on the right.
Usage: python3 _src/baaja_card.py <cover.png> assets/baaja/social.jpg"""
import sys, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1200, 630
F = "/usr/share/fonts/opentype/inter/"
def font(n, s): return ImageFont.truetype(F + n, s)
NAVY = (14, 27, 51); GOLD = (212, 175, 55); WHITE = (255, 255, 255); SOFT = (205, 214, 230)
img = Image.new("RGB", (W, H), NAVY)
grad = Image.radial_gradient("L").resize((W * 2, H * 2)).crop((W // 2 - 300, H // 2 - 100, W // 2 - 300 + W, H // 2 - 100 + H))
dark = Image.new("RGB", (W, H), (6, 13, 28)); light = Image.new("RGB", (W, H), (24, 42, 74))
img = Image.composite(dark, light, grad)
random.seed(7)
noise = Image.effect_noise((W, H), 14).filter(ImageFilter.GaussianBlur(0.6))
img = Image.blend(img, Image.merge("RGB", [noise] * 3), 0.035)
# cover page on the right, as a sheet with a soft shadow
cv = Image.open(sys.argv[1]).convert("RGB")
cv = cv.crop((60, 150, cv.width - 60, 452))  # title block only
cw = 400; ch = round(cv.height * cw / cv.width)
cv = cv.resize((cw, ch), Image.LANCZOS)
cx, cy = W - cw - 60, (H - ch) // 2
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rectangle([cx + 8, cy + 10, cx + cw + 8, cy + ch + 10], fill=150)
sh = sh.filter(ImageFilter.GaussianBlur(12))
img = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), img, sh)
img.paste(cv, (cx, cy))
d = ImageDraw.Draw(img)
L = 64; right = cx - 50
d.text((L, 70), "GREENBRIER STREET BRIEF  ·  GUIDE", font=font("Inter-SemiBold.otf", 20), fill=GOLD)
t = font("Inter-Bold.otf", 64)
d.text((L, 104), "BAAJA for", font=t, fill=WHITE)
d.text((L, 176), "West Virginians", font=t, fill=WHITE)
d.rectangle([L, 268, L + 72, 272], fill=GOLD)
sub = font("Inter-Medium.otf", 25)
d.text((L, 296), "A guide to Senator Capito’s", font=sub, fill=SOFT)
d.text((L, 330), "permitting reform bill", font=sub, fill=SOFT)
rows = [("Passed", "U.S. Senate, Nov. 19, 2026"), ("Format", "Section by section"), ("Shows", "What it means for West Virginia")]
y = 398; rf_b = font("Inter-Bold.otf", 22); rf = font("Inter-Regular.otf", 22)
for i, (a, b) in enumerate(rows):
    if i: d.line([L, y - 13, right, y - 13], fill=(60, 78, 110), width=1)
    d.text((L, y), "→", font=rf_b, fill=GOLD)
    d.text((L + 36, y), a + ":", font=rf_b, fill=WHITE)
    aw = d.textlength(a + ": ", font=rf_b)
    d.text((L + 36 + aw, y), b, font=rf, fill=SOFT)
    assert L + 36 + aw + d.textlength(b, font=rf) < right, b
    y += 48
d.text((L, H - 58), "Bobby Cheren  ·  bobbycheren.com", font=font("Inter-SemiBold.otf", 20), fill=GOLD)
img.save(sys.argv[2], quality=90)
print(cx, cw)
