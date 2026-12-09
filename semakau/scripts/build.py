import sys, json, importlib
sys.path.insert(0, '/home/user/hyperframes/semakau/scripts')
from lib import F, q
parts = sys.argv[1].split(',') if len(sys.argv) > 1 else ['1']
META_ONLY = parts == ['meta']
if META_ONLY: parts = ['8']
BOUNDS = {}
start = 0.0
for p in ['1','2','3','4','5','6','7','8']:
    m = importlib.import_module(f'p{p}') if p in parts or True else None
    try:
        end = m.build()
    except Exception as e:
        if p in parts: raise
        break
    BOUNDS[p] = (q(start), q(end)); start = end
    if p == parts[-1]: break
for p in ([] if META_ONLY else parts):
    P0, P1 = BOUNDS[p]
    import os; os.makedirs(f'/home/user/hyperframes/semakau/film/parts/p{p}', exist_ok=True)
    import subprocess; subprocess.run(f'rm -rf /home/user/hyperframes/semakau/film/parts/p{p}/assets && cp -al /home/user/hyperframes/semakau/film/assets /home/user/hyperframes/semakau/film/parts/p{p}/assets', shell=True, check=True)
    d = F.emit_part(f'p{p}', P0, P1, f'/home/user/hyperframes/semakau/film/parts/p{p}/index.html')
    print(f'p{p}: {P0:.3f}-{P1:.3f} dur {d:.3f}  items so far {len(F.items)}')
json.dump({'bounds': BOUNDS, 'sfx': F.sfx, 'plan': F.plan}, open('/home/user/hyperframes/semakau/film/build_meta.json', 'w'), indent=0)
