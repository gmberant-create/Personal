"""Baja a p/<id>.jpg el poster de cada título desde su ficha de TMDB y muestra título y fecha para confirmar. Uso: python3 fetch-posters.py [id ...]"""
import html, io, pathlib, re, subprocess, sys, time
from PIL import Image
D = pathlib.Path(__file__).parent
F = {'ep1':'movie/1893','ep2':'movie/1894','ep3':'movie/1895','ep4':'movie/11','ep5':'movie/1891','ep6':'movie/1892','ep7':'movie/140607','ep8':'movie/181808','ep9':'movie/181812',
'rogue-one':'movie/330459','solo':'movie/348350','mando-grogu':'movie/1228710','mandalorian':'tv/82856','boba-fett':'tv/115036','obi-wan':'tv/92830','andor':'tv/83867','ahsoka':'tv/114461','acolyte':'tv/114479','skeleton-crew':'tv/202879',
'holiday-special':'movie/74849','ewoks-1':'movie/1884','ewoks-2':'movie/18840'}
def get(u):
    r = subprocess.run(['curl','-sSL','-m','30','-A','Mozilla/5.0','-w','%{stderr}%{http_code}',u], capture_output=True)
    if r.stderr.decode()[-3:] != '200': raise RuntimeError('HTTP ' + r.stderr.decode()[-60:])
    return r.stdout
(D/'p').mkdir(exist_ok=True)
for id, path in F.items():
    if id not in sys.argv[1:] if sys.argv[1:] else (D/f'p/{id}.jpg').exists(): continue
    try:
        t = get('https://www.themoviedb.org/' + path).decode()
        name = html.unescape(re.search(r'<title>([^<]*)', t)[1]).strip(); img = re.search(r'property="og:image" content="[^"]*/(\w+\.jpg)"', t)[1]
        rel = re.search(r'class="release">\s*([^<]*)', t)
        im = Image.open(io.BytesIO(get('https://image.tmdb.org/t/p/w342/' + img))).convert('RGB'); im.thumbnail((300, 460))
        im.save(D/f'p/{id}.jpg', quality=82, optimize=True); print(id, '|', name, '|', rel and rel[1].strip(), '|', im.size, flush=True)
    except Exception as e: print('ERROR', id, e, flush=True)
    time.sleep(4)
