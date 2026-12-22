"""Respaldo de fetch-posters.py: baja de la API de Wikipedia los posters que faltan en p/. Respeta Retry-After. Uso: python3 fetch-wiki.py [id ...]"""
import io, json, pathlib, re, subprocess, sys, time, urllib.parse
from PIL import Image
D = pathlib.Path(__file__).parent
W = {'ep9':['Star Wars: The Rise of Skywalker'],'solo':['Solo: A Star Wars Story'],'mando-grogu':['The Mandalorian and Grogu'],
'mandalorian':['The Mandalorian season 1','The Mandalorian'],'boba-fett':['The Book of Boba Fett season 1','The Book of Boba Fett'],'obi-wan':['Obi-Wan Kenobi season 1','Obi-Wan Kenobi (TV series)'],
'ahsoka':['Ahsoka season 1','Ahsoka (TV series)','Star Wars: Ahsoka'],'holiday-special':['Star Wars Holiday Special'],'ewoks-2':['Ewoks: The Battle for Endor'],
'clone-wars-film': ['Star Wars: The Clone Wars (film)'], 'droids': ['Star Wars: Droids'], 'ewoks-tv': ['Ewoks (TV series)', 'Star Wars: Ewoks'], 'clone-wars-2003': ['Star Wars: Clone Wars (2003 TV series)', 'Star Wars: Clone Wars'], 'clone-wars': ['Star Wars: The Clone Wars season 1', 'Star Wars: The Clone Wars (2008 TV series)', 'Star Wars: The Clone Wars'], 'rebels': ['Star Wars Rebels season 1', 'Star Wars Rebels'], 'forces-destiny': ['Star Wars Forces of Destiny'], 'resistance': ['Star Wars Resistance season 1', 'Star Wars Resistance'], 'bad-batch': ['Star Wars: The Bad Batch season 1', 'Star Wars: The Bad Batch'], 'visions': ['Star Wars: Visions'], 'tales-jedi': ['Star Wars: Tales of the Jedi', 'Tales of the Jedi (TV series)', 'Star Wars: Tales'], 'young-jedi': ['Star Wars: Young Jedi Adventures'], 'tales-empire': ['Star Wars: Tales of the Empire'], 'tales-underworld': ['Star Wars: Tales of the Underworld'], 'maul': ['Star Wars: Maul – Shadow Lord']}
def get(u):
    for k in range(3):
        r = subprocess.run(['curl','-sSL','-m','30','-A','tier-list-posters/1.0','-D','/dev/stderr','-w','%{stderr}\nCODE %{http_code}',u], capture_output=True)
        h = r.stderr.decode(errors='replace'); code = h.rsplit('CODE ',1)[-1].strip()
        if code == '200': return r.stdout
        ra = re.findall(r'(?im)^retry-after: *(\d+)', h); w = int(ra[-1]) if ra else 15*2**k
        print('HTTP', code, 'espera', w, flush=True)
        if code not in ('429','503') or w > 120: break
        time.sleep(w)
    raise RuntimeError('HTTP ' + code)
todo = [i for i in W if (i in sys.argv[1:] if sys.argv[1:] else not (D/f'p/{i}.jpg').exists())]
q = urllib.parse.urlencode(dict(action='query',format='json',formatversion=2,redirects=1,prop='pageimages|description',piprop='original|name',pilicense='any',pilimit=50,titles='|'.join(n for i in todo for n in W[i])))
r = json.loads(get('https://en.wikipedia.org/w/api.php?'+q))['query']
al = {x['from']:x['to'] for k in ('normalized','redirects') for x in r.get(k,[])}; pg = {p['title']:p for p in r['pages']}
for i in todo:
    ps = []
    for n in W[i]:
        for _ in range(3): n = al.get(n, n)
        if 'original' in pg.get(n, {}): ps.append(pg[n])
    ps.sort(key=lambda p: p['original']['width'] >= p['original']['height'])
    if not ps: print('SIN IMAGEN', i); continue
    p = ps[0]; o = p['original']; time.sleep(2)
    try:
        im = Image.open(io.BytesIO(get(o['source']))).convert('RGB'); im.thumbnail((300, 460)); im.save(D/f'p/{i}.jpg', quality=82, optimize=True)
        print(i, '|', p['title'], '|', p.get('description'), '|', o['width'], o['height'], flush=True)
    except Exception as e: print('ERROR', i, e, flush=True)
