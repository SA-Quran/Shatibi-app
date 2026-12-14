import sys, os
from PIL import Image
src, res = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGBA')
bg = im.getpixel((6, 6))[:3]
D = {'mdpi': 1, 'hdpi': 1.5, 'xhdpi': 2, 'xxhdpi': 3, 'xxxhdpi': 4}
for k, m in D.items():
    d = os.path.join(res, 'mipmap-' + k); os.makedirs(d, exist_ok=True)
    leg = int(48 * m); ic = im.resize((leg, leg), Image.LANCZOS)
    ic.save(os.path.join(d, 'ic_launcher.png')); ic.save(os.path.join(d, 'ic_launcher_round.png'))
    fs = int(108 * m); fg = Image.new('RGBA', (fs, fs), (0, 0, 0, 0)); a = int(fs * 0.70)
    fg.paste(im.resize((a, a), Image.LANCZOS), ((fs - a) // 2, (fs - a) // 2))
    fg.save(os.path.join(d, 'ic_launcher_foreground.png'))
v = os.path.join(res, 'values'); os.makedirs(v, exist_ok=True)
open(os.path.join(v, 'ic_launcher_background.xml'), 'w').write('<?xml version="1.0" encoding="utf-8"?><resources><color name="ic_launcher_background">#%02x%02x%02x</color></resources>' % bg)
