"""Gold offer band PNG 1080x96 (transparent outside).  python3 band.py out.png"""
import sys
from PIL import Image, ImageDraw, ImageFont
FD = '/home/user/respival/brand/fonts/'
NAVY = (9, 20, 40); GOLD = (222, 184, 92)
W, H = 1080, 96
im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
d.rectangle((0, 0, W, H), fill=GOLD + (255,)); d.line([(0, 3), (W, 3)], fill=(255, 236, 180), width=3); d.line([(0, H - 4), (W, H - 4)], fill=(150, 112, 40), width=3)
f1 = ImageFont.truetype(FD + 'Montserrat-900.ttf', 40); f2 = ImageFont.truetype(FD + 'Montserrat-800.ttf', 26)
t1 = '3 PRODUSE LA 139 LEI'; t2 = 'ORICARE · TRANSPORT GRATUIT'
w = d.textlength(t1, font=f1) + 26 + d.textlength(t2, font=f2); x = (W - w) / 2
d.text((x, 22), t1, font=f1, fill=NAVY); x += d.textlength(t1, font=f1) + 26
d.text((x, 32), t2, font=f2, fill=NAVY)
im.save(sys.argv[1])
