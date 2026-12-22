import os
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
import json, os, csv
import frame
from helpers import write
import sys
import page_review, page_ceiling, page_u1000, page_pillar, page_hub, page_daddy, page_extra
for mod in (page_review, page_ceiling, page_u1000, page_pillar, page_hub, page_daddy):
    write(*mod.build())
for n, c in page_extra.build_hubs() + page_extra.build_trust():
    write(n, c)
TM = {r['url']: r for r in csv.DictReader(open(os.path.join(DATA, 'golf-topical-map.csv')))}
DEST = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'src', 'content', 'pages')
os.makedirs(DEST, exist_ok=True)
for f in os.listdir(DEST):
    if f.endswith('.json'): os.remove(os.path.join(DEST, f))
seen = set()
for d in frame.CAPTURE:
    if d['url'] in seen: continue
    seen.add(d['url'])
    r = TM.get(d['url'], {})
    d['page_type'] = r.get('page_type') or ('trust' if d['url'].count('/') == 2 and d['url'] not in TM else 'page')
    d['primary_keyword'] = r.get('primary_keyword', '')
    d['published'] = '2026-12-22'
    d['draft'] = False
    fid = d['url'].strip('/').replace('/', '--')
    json.dump(d, open(os.path.join(DEST, fid + '.json'), 'w'), ensure_ascii=False, indent=1)
print(len(seen), sorted(seen))
