import sys, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1200, 630
F = "/usr/share/fonts/opentype/inter/"
def font(n, s): return ImageFont.truetype(F + n, s)
NAVY = (14, 27, 51); GOLD = (212, 175, 55); WHITE = (255, 255, 255); SOFT = (205, 214, 230)
# textured navy: soft radial gradient, darker edges, fine noise
img = Image.new("RGB", (W, H), NAVY)
grad = Image.radial_gradient("L").resize((W * 2, H * 2)).crop((W // 2 - 300, H // 2 - 100, W // 2 - 300 + W, H // 2 - 100 + H))
dark = Image.new("RGB", (W, H), (6, 13, 28)); light = Image.new("RGB", (W, H), (24, 42, 74))
img = Image.composite(dark, light, grad)
random.seed(7)
noise = Image.effect_noise((W, H), 14).filter(ImageFilter.GaussianBlur(0.6))
img = Image.blend(img, Image.merge("RGB", [noise] * 3), 0.035)
# video still on the right
fr = Image.open(sys.argv[1]).convert("RGB")
fw = round(fr.width * H / fr.height)
fr = fr.resize((fw, H), Image.LANCZOS)
x0 = W - fw
img.paste(fr, (x0, 0))
d = ImageDraw.Draw(img)
d.rectangle([x0 - 4, 0, x0 - 1, H], fill=GOLD)
L = 64
d.text((L, 70), "B I L L S   P R O P O S E D".replace("   ", "  "), font=font("Inter-SemiBold.otf", 20), fill=GOLD)
d.text((L, 104), "West Virginia", font=font("Inter-Bold.otf", 62), fill=WHITE)
d.text((L, 172), "legislation", font=font("Inter-Bold.otf", 62), fill=WHITE)
d.rectangle([L, 262, L + 72, 266], fill=GOLD)
sub = font("Inter-Medium.otf", 25)
d.text((L, 290), "Each bill with the Greenbrier Street", font=sub, fill=SOFT)
d.text((L, 324), "Brief article that makes the case", font=sub, fill=SOFT)
rows = [("Passed", "Right to Refuse Law, 2018"), ("Proposed", "2027 Regular Session"), ("Inspired", "National drug quota reform")]
y = 392; rf_b = font("Inter-Bold.otf", 23); rf = font("Inter-Regular.otf", 23)
for i, (a, b) in enumerate(rows):
    if i: d.line([L, y - 13, x0 - 60, y - 13], fill=(60, 78, 110), width=1)
    d.text((L, y), "→", font=rf_b, fill=GOLD)
    d.text((L + 36, y), a + ":", font=rf_b, fill=WHITE)
    aw = d.textlength(a + ": ", font=rf_b)
    d.text((L + 36 + aw, y), b, font=rf, fill=SOFT)
    y += 50
d.text((L, H - 58), "bobbycheren.com/bills", font=font("Inter-SemiBold.otf", 20), fill=GOLD)
img.save(sys.argv[2], quality=90)
print(x0, fw)
