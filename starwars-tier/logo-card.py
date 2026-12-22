"""Convierte los logos horizontales de p/ en tarjetas verticales 2:3 con el título abajo. Uso: python3 logo-card.py"""
import pathlib, re
from PIL import Image, ImageDraw, ImageFont
D = pathlib.Path(__file__).parent
def posterize(im, title):
    """Los logos horizontales se centran en un lienzo 2:3 del color de su borde."""
    if im.width < im.height: im.thumbnail((300,460)); return im
    im = im.resize((300, round(im.height*300/im.width)))
    px = [im.getpixel((x, y)) for x in range(0,300,5) for y in (0, im.height-1)]
    c = Image.new('RGB', (300,450), tuple(sum(p[i] for p in px)//len(px) for i in range(3)))
    c.paste(im, (0, (300-im.height)//2)); return caption(c, title)
def caption(c, title):
    d = ImageDraw.Draw(c); f = ImageFont.load_default(38); ln = ['']
    for w in title.split():
        t = (ln[-1] + ' ' + w).strip()
        if ln[-1] and d.textlength(t, f) > 280: ln.append(w)
        else: ln[-1] = t
    d.rectangle((0, 300, 300, 450), fill='#d9161f')
    d.multiline_text((150, 375), '\n'.join(ln), font=f, fill='white', anchor='mm', align='center'); return c
for l in re.search(r'`(.*?)`', (D/'catalog.js').read_text(), re.S)[1].split('\n'):
    id, title = l.split('|')[:2]; f = D/f'p/{id}.jpg'
    if not f.exists(): print('falta', id); continue
    im = Image.open(f).convert('RGB')
    if im.width >= im.height: posterize(im, title).save(f, quality=85); print('logo', id)
