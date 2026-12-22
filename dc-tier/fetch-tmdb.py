"""Respaldo de fetch-posters.py: baja de TMDB los posters que faltan en p/ (o los ids indicados). Exige que coincidan título, tipo y año. Uso: python3 fetch-tmdb.py [id ...]"""
import html, io, pathlib, re, subprocess, sys, time, urllib.parse
from PIL import Image
D = pathlib.Path(__file__).parent
def get(u):
    r = subprocess.run(['curl','-sSL','-m','25','--retry','2','-A','Mozilla/5.0','-w','%{stderr}%{http_code}',u], capture_output=True)
    if r.stderr.decode()[-3:] != '200': raise RuntimeError('HTTP ' + r.stderr.decode()[-60:])
    return r.stdout
norm = lambda s: re.sub(r'[^a-z0-9]', '', html.unescape(s).lower().replace('&amp;','and').replace('&','and'))
cat = [l.split('|') for l in re.search(r'`(.*?)`', (D/'catalog.js').read_text(), re.S)[1].split('\n')]
ALIAS = {'stargirl': "DC's Stargirl"}  # id -> título en TMDB, si difiere
TV = {'peacemaker','lanterns'}
def one(c):
    id, title, year, g = c; title = ALIAS.get(id, title); kind = 'tv' if g in 'vt' or id in TV else 'movie'
    try:
        t = get(f'https://www.themoviedb.org/search/{kind}?query={urllib.parse.quote(title)}').decode()
        seen = []
        for m in re.finditer(r'href="/(tv|movie)/(\d+)[^"]*"', t):
            seg = t[m.start():m.start()+3500]
            img = re.search(r'/t/p/[^/"]+/([\w]+\.jpg)', seg); alt = re.search(r'alt="([^"]*)"', seg); yr = re.search(r'release_date[^>]*>[^<]*?(\d{4})', seg)
            if not (img and alt and yr): continue
            seen.append((m[1], m[2], alt[1], yr[1]))
            if m[1] == kind and yr[1] == year and (norm(alt[1]) == norm(title) or norm(alt[1]).startswith(norm(title))):
                im = Image.open(io.BytesIO(get('https://image.tmdb.org/t/p/w342/'+img[1]))).convert('RGB'); im.thumbnail((300,460))
                im.save(D/f'p/{id}.jpg', quality=82, optimize=True); return f'ok {id} | {m[1]}/{m[2]} {alt[1]} {yr[1]}'
        return f'SIN {id} {year} {list(dict.fromkeys(seen))[:5]}'
    except Exception as e: return f'ERROR {id} {e}'
todo = [c for c in cat if (c[0] in sys.argv[1:] if sys.argv[1:] else not (D/f'p/{c[0]}.jpg').exists())]
for c in todo:  # de uno en uno: TMDB responde 403 si se va en paralelo
    print(one(c), flush=True); time.sleep(3)
