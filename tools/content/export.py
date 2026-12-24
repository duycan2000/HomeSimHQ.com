import os
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
import json, os, csv
import frame
from helpers import write
import sys
import importlib, glob
SKIP = {'page_extra'}
MODS = sorted(os.path.basename(f)[:-3] for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'page_*.py')))
import page_extra
for m in MODS:
    if m in SKIP: continue
    write(*importlib.import_module(m).build())
for n, c in page_extra.build_hubs() + page_extra.build_trust():
    write(n, c)
TM = {r['url']: r for r in csv.DictReader(open(os.path.join(DATA, 'golf-topical-map.csv')))}
DEST = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'src', 'content', 'pages')
os.makedirs(DEST, exist_ok=True)
for f in os.listdir(DEST):
    if f.endswith('.json'): os.remove(os.path.join(DEST, f))
seen = set()
IMAGES = json.load(open(os.path.join(DATA, 'images.json'))) if os.path.exists(os.path.join(DATA, 'images.json')) else {}
def place_images(d):
    ims = IMAGES.get(d['url'], [])
    if ims and '{IMG1}' not in d['body'] and '{IMG1}' not in d['hero_side']:
        i = d['body'].find('</p>')
        if i != -1:
            d['body'] = d['body'][:i+4] + '\n{IMG1}\n' + d['body'][i+4:]
    if ims:
        d['image'] = ims[0]['src']
    for k in ('body', 'hero_side'):
        for i in range(1, 6):
            tag = '{IMG%d}' % i
            if tag in d[k]:
                im = next((x for x in IMAGES.get(d['url'], []) if x['slot'] == i), None)
                d[k] = d[k].replace(tag, frame_fig(im) if im else '')
def frame_fig(im):
    from helpers import figure
    cap = im.get('caption', '') + (f' Photo: <a href="{im["credit_url"]}" rel="noopener" target="_blank">{im["credit"]}</a>.' if im.get('credit') else '')
    return figure(im['src'], im['alt'], im['w'], im['h'], cap.strip())
for d in frame.CAPTURE:
    if d['url'] in seen: continue
    seen.add(d['url'])
    place_images(d)
    r = TM.get(d['url'], {})
    d['page_type'] = r.get('page_type') or ('trust' if d['url'].count('/') == 2 and d['url'] not in TM else 'page')
    d['primary_keyword'] = r.get('primary_keyword', '')
    d['published'] = '2026-12-22'
    d['draft'] = False
    fid = d['url'].strip('/').replace('/', '--')
    json.dump(d, open(os.path.join(DEST, fid + '.json'), 'w'), ensure_ascii=False, indent=1)
print(len(seen), sorted(seen))
