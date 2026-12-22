"""Baja a p/<id>.jpg el poster de cada título de catalog.js con la API de Wikipedia. Uso: python3 fetch-posters.py [id ...]"""
import io, json, re, subprocess, sys, time, urllib.parse, pathlib
from PIL import Image, ImageDraw, ImageFont
D = pathlib.Path(__file__).parent
W = {  # id -> artículo, cuando no coincide con el título
'peacemaker':'Peacemaker (TV series)',
'superman-2025':'Superman (2025 film)',
'supergirl-2026':'Supergirl (2026 film)',
'lanterns':'Lanterns (TV series)',
'clayface':'Clayface (film)',
'man-of-steel':'Man of Steel (film)',
'suicide-squad':'Suicide Squad (2016 film)',
'wonder-woman':'Wonder Woman (2017 film)',
'justice-league':'Justice League (film)',
'aquaman':'Aquaman (film)',
'shazam':'Shazam! (film)',
'birds-of-prey':'Birds of Prey (2020 film)',
'the-suicide-squad':'The Suicide Squad (film)',
'black-adam':'Black Adam (film)',
'the-flash':'The Flash (film)',
'blue-beetle':'Blue Beetle (film)',
'batman-66':'Batman (1966 film)',
'superman-78':'Superman (1978 film)',
'batman-89':'Batman (1989 film)',
'batman-robin':'Batman & Robin (film)',
'joker':'Joker (2019 film)',
'the-batman':'The Batman (film)',
'swamp-thing-82':'Swamp Thing (1982 film)',
'supergirl-84':'Supergirl (1984 film)',
'steel':'Steel (1997 film)',
'catwoman':'Catwoman (film)',
'constantine':'Constantine (film)',
'v-vendetta':'V for Vendetta (film)',
'watchmen':'Watchmen (film)',
'the-losers':'The Losers (2010 film)',
'jonah-hex':'Jonah Hex (film)',
'green-lantern':'Green Lantern (film)',
'arrow':'Arrow (TV series)',
'flash-cw':'The Flash (2014 TV series)',
'constantine-tv':'Constantine (TV series)',
'supergirl-tv':'Supergirl (TV series)',
'black-lightning':'Black Lightning (TV series)',
'batwoman':'Batwoman (TV series)',
'adv-superman':'Adventures of Superman (TV series)',
'batman-tv':'Batman (TV series)',
'ww-tv':'Wonder Woman (TV series)',
'flash-90':'The Flash (1990 TV series)',
'lois-clark':'Lois & Clark: The New Adventures of Superman',
'bop-tv':'Birds of Prey (TV series)',
'gotham':'Gotham (TV series)',
'izombie':'IZombie (TV series)',
'lucifer':'Lucifer (TV series)',
'preacher':'Preacher (TV series)',
'krypton':'Krypton (TV series)',
'titans':'Titans (2018 TV series)',
'doom-patrol':'Doom Patrol (TV series)',
'swamp-thing-tv':'Swamp Thing (2019 TV series)',
'pennyworth':'Pennyworth (TV series)',
'watchmen-tv':'Watchmen (TV series)',
'stargirl':'Stargirl (TV series)',
'sweet-tooth':'Sweet Tooth (TV series)',
'y-last-man':'Y: The Last Man (TV series)',
'naomi':'Naomi (TV series)',
'sandman':'The Sandman (TV series)',
'gotham-knights':'Gotham Knights (TV series)',
'dead-boy':'Dead Boy Detectives (TV series)',
'penguin':'The Penguin (TV series)',}
SEASON = {'peacemaker','lanterns','arrow','flash-cw','supergirl-tv','legends','black-lightning','batwoman','superman-lois','adv-superman','lois-clark','smallville','gotham','izombie','lucifer','preacher','krypton','titans','doom-patrol','pennyworth','stargirl','sweet-tooth','y-last-man','naomi','sandman','gotham-knights','dead-boy','penguin'}
EXTRA = {}
def names_for(id, title):  # la temporada 1 suele tener poster vertical; la serie, solo un logo
    return ([title + ' season 1'] if id in SEASON else []) + [W.get(id, title)] + EXTRA.get(id, [])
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
def rgb(im):
    im = im.convert('RGBA'); b = Image.new('RGBA', im.size, 'white'); b.alpha_composite(im); return b.convert('RGB')
def get(u):
    """Respeta Retry-After: Wikimedia responde 429 si se va muy rápido."""
    for k in range(6):
        r = subprocess.run(['curl','-sSL','-m','40','-A','dc-tier-list/1.0','-D','/dev/stderr','-w','%{stderr}\nCODE %{http_code}',u], capture_output=True)
        h = r.stderr.decode(errors='replace'); code = h.rsplit('CODE ',1)[-1].strip()
        if code == '200': return r.stdout
        if code not in ('429','503'): break
        ra = re.findall(r'(?i)^retry-after: *(\d+)', h, re.M)
        w = max(int(ra[-1]) if ra else 0, 10*2**k); print('  espera', w, 's', flush=True); time.sleep(min(w, 300))
    raise RuntimeError('HTTP ' + code)
cat = [l.split('|') for l in re.search(r'`(.*?)`', (D/'catalog.js').read_text(), re.S)[1].split('\n')]
(D/'p').mkdir(exist_ok=True)
todo = [c for c in cat if (c[0] in sys.argv[1:] if sys.argv[1:] else not (D/f'p/{c[0]}.jpg').exists())]
found = {}
allnames = list(dict.fromkeys(n for c in todo for n in names_for(c[0], c[1])))
for i in range(0, len(allnames), 50):
    names = allnames[i:i+50]
    q = urllib.parse.urlencode(dict(action='query',format='json',formatversion=2,redirects=1,prop='pageimages|description',piprop='original|name',pilicense='any',pilimit=50,titles='|'.join(names)))
    r = json.loads(get('https://en.wikipedia.org/w/api.php?'+q))['query']
    alias = {x['from']: x['to'] for k in ('normalized','redirects') for x in r.get(k, [])}
    pages = {p['title']: p for p in r['pages']}
    for n in names:
        t = n
        for _ in range(3): t = alias.get(t, t)
        found[n] = pages.get(t, {'title': t})
    time.sleep(2)
for id, title, year, g in todo:
    ps = [found[n] for n in names_for(id, title) if 'original' in found[n]]
    ps.sort(key=lambda p: p['original']['width'] >= p['original']['height'])  # verticales primero
    if not ps: print('SIN IMAGEN', id, [found[n]['title'] for n in names_for(id, title)], flush=True); continue
    p = ps[0]; o = p['original']; f = D/f'p/{id}.jpg'
    if o['width'] >= o['height'] and f.exists(): posterize(Image.open(f).convert('RGB'), title).save(f, quality=85); print('logo', id, flush=True); continue
    try:
        posterize(rgb(Image.open(io.BytesIO(get(o['source'])))), title).save(f, quality=82, optimize=True)
        print(id, o['width'], o['height'], p['title'], '|', p.get('description'), '|', p.get('pageimage'), flush=True)
    except Exception as e: print('ERROR', id, e, flush=True)
    time.sleep(3)
