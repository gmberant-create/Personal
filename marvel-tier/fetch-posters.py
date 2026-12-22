"""Baja a p/<id>.jpg el poster de cada título de catalog.js con la API de Wikipedia. Uso: python3 fetch-posters.py [id ...]"""
import io, json, re, subprocess, sys, time, urllib.parse, pathlib
from PIL import Image, ImageDraw, ImageFont
D = pathlib.Path(__file__).parent
W = {  # id -> artículo, cuando no coincide con el título
'hulk-2008':'The Incredible Hulk (film)','iron-man':'Iron Man (2008 film)','thor':'Thor (film)','avengers':'The Avengers (2012 film)','gotg':'Guardians of the Galaxy (film)','ant-man':'Ant-Man (film)','strange':'Doctor Strange (2016 film)','black-panther':'Black Panther (film)','captain-marvel':'Captain Marvel (film)','black-widow':'Black Widow (2021 film)','eternals':'Eternals (film)',
'loki':'Loki (TV series)','what-if':'What If...? (TV series)','hawkeye':'Hawkeye (miniseries)','moon-knight':'Moon Knight (miniseries)','ms-marvel':'Ms. Marvel (miniseries)','i-am-groot':'I Am Groot (TV series)','werewolf':'Werewolf by Night (TV special)','secret-invasion':'Secret Invasion (miniseries)','echo':'Echo (miniseries)','agatha':'Agatha All Along (miniseries)','ironheart':'Ironheart (miniseries)','zombies':'Marvel Zombies (miniseries)','wonder-man':'Wonder Man (TV series)','falcon':'The Falcon and the Winter Soldier',
'x-men':'X-Men (film)','x2':'X2 (film)','the-wolverine':'The Wolverine (film)','deadpool':'Deadpool (film)','logan':'Logan (film)','dark-phoenix':'Dark Phoenix (film)','new-mutants':'The New Mutants (film)','f4-2005':'Fantastic Four (2005 film)','f4-2015':'Fantastic Four (2015 film)',
'spider-man':'Spider-Man (2002 film)','tasm':'The Amazing Spider-Man (film)','venom':'Venom (2018 film)','morbius':'Morbius (film)','madame-web':'Madame Web (film)','kraven':'Kraven the Hunter (film)','howard':'Howard the Duck (film)','blade':'Blade (1998 film)','daredevil-2003':'Daredevil (film)','elektra':'Elektra (2005 film)','hulk-2003':'Hulk (film)','punisher-2004':'The Punisher (2004 film)','ghost-rider':'Ghost Rider (2007 film)',
'agent-carter':'Agent Carter (TV series)','daredevil':'Daredevil (TV series)','jessica-jones':'Jessica Jones (TV series)','luke-cage':'Luke Cage (TV series)','iron-fist':'Iron Fist (TV series)','defenders':'The Defenders (miniseries)','punisher':'The Punisher (TV series)','inhumans':'Inhumans (TV series)','runaways':'Runaways (TV series)','cloak-dagger':'Cloak & Dagger (TV series)','legion':'Legion (TV series)','the-gifted':'The Gifted (TV series)','helstrom':'Helstrom (TV series)','modok':'M.O.D.O.K. (TV series)','hit-monkey':'Hit-Monkey (TV series)','spider-man-tas':'Spider-Man: The Animated Series','spectacular':'The Spectacular Spider-Man (TV series)','spider-noir':'Spider-Noir (TV series)'}
SEASON = {'loki','what-if','born-again','friendly-spidey','x-men-97','shield','agent-carter','daredevil','jessica-jones','luke-cage','iron-fist','punisher','runaways','cloak-dagger','legion','the-gifted','hit-monkey','moon-girl','zombies','wonder-man'}
EXTRA = {'i-am-groot':['I Am Groot'],'wonder-man':['Wonder Man (miniseries)'],'spider-noir':['Spider-Noir'],'spider-man-tas':['Spider-Man (1994 TV series)'],'hit-monkey':['Hit-Monkey']}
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
        r = subprocess.run(['curl','-sSL','-m','40','-A','marvel-tier-list/1.0','-D','/dev/stderr','-w','%{stderr}\nCODE %{http_code}',u], capture_output=True)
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
