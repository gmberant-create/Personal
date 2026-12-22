"""Baja posters de series desde su ficha de TMDB. Solo guarda si el título coincide y se detiene al primer rechazo. Uso: python3 fetch-tv.py id=numero=palabras ...
Números usados: clone-wars 4194, boba-fett 115036, obi-wan 92830, bad-batch 105971, rebels 60554, resistance 79093, visions 114478, tales-jedi 203085,
maul 289219, tales-empire 251091, tales-underworld 288055, ewoks-tv 3478, droids 25, young-jedi 202998, forces-destiny 71412"""
import html, io, pathlib, re, subprocess, sys, time
from PIL import Image
D = pathlib.Path(__file__).parent
def get(u):
    r = subprocess.run(['curl','-sSL','-m','30','-A','Mozilla/5.0','-w','%{stderr}%{http_code}',u], capture_output=True)
    return r.stderr.decode()[-3:], r.stdout
for n, a in enumerate(sys.argv[1:]):
    if n: time.sleep(8)
    id, num, want = a.split('=')
    c, t = get('https://www.themoviedb.org/tv/' + num); t = t.decode(errors='replace')
    if c == '404': print('NO EXISTE', id, num, flush=True); continue
    if c != '200': print('ALTO', id, c, flush=True); break
    name = html.unescape(re.search(r'<title>([^<]*)', t)[1]).strip().split(' — ')[0]
    if want.lower() not in name.lower(): print('OTRA SERIE', id, num, name, flush=True); continue
    img = re.search(r'property="og:image" content="[^"]*/(\w+\.jpg)"', t)[1]
    c, b = get('https://image.tmdb.org/t/p/w342/' + img)
    if c != '200': print('ALTO imagen', id, c, flush=True); break
    im = Image.open(io.BytesIO(b)).convert('RGB'); im.thumbnail((300, 460)); im.save(D/f'p/{id}.jpg', quality=82, optimize=True)
    print('ok', id, name, im.size, flush=True)
