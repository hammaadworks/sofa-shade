# Builds index.html from app.html: embeds the three hall photos and the traced zones (zones.json, 1600x1200 coords).
# LARK_WEBHOOK_URL (env, optional): Lark bot webhook the waitlist posts to; GitHub Pages gets it from the repo secret.
# `python3 build.py test` makes _test.html with 800px photos, small enough for a quick preview.
import base64, json, os, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__))
test = 'test' in sys.argv
k = 0.5 if test else 1
def photo(n):
    p = os.path.join(here, f'hall-{n}.jpg')
    if test:
        q = os.path.join(tempfile.mkdtemp(), 'p.jpg')
        subprocess.run(['sips', '-Z', '800', '-s', 'formatOptions', '60', p, '--out', q], check=True, capture_output=True); p = q
    return 'data:image/jpeg;base64,' + base64.b64encode(open(p, 'rb').read()).decode()
def scale(v):
    if isinstance(v, list): return [scale(x) for x in v]
    if isinstance(v, dict): return {a: ([round(x * k) for x in b] if a == 'e' else scale(b)) for a, b in v.items()}
    return round(v * k)
zones = scale(json.load(open(os.path.join(here, 'zones.json'))))
html = (open(os.path.join(here, 'app.html')).read()
        .replace('__PHOTOS__', json.dumps({n: photo(n) for n in '123'}))
        .replace('__ZONES__', json.dumps(zones))
        .replace('__FABRIC__', json.dumps(scale([1220, 870])))
        .replace('__TOL__', '8')
        .replace('__LARK__', json.dumps(os.environ.get('LARK_WEBHOOK_URL', ''))))
out = '_test.html' if test else 'index.html'
open(os.path.join(here, out), 'w').write(html)
print(out, len(html) // 1024, 'KB')
