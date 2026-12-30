import os
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
import json, os, csv, html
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
FOCUS = json.load(open(os.path.join(DATA, 'focus.json'))) if os.path.exists(os.path.join(DATA, 'focus.json')) else {}
TAKE = json.load(open(os.path.join(DATA, 'takeaways.json'))) if os.path.exists(os.path.join(DATA, 'takeaways.json')) else {}
def place_takeaways(d):
    items = TAKE.get(d['url'])
    if not items:
        return
    box = ('<aside class="keypoints rv" aria-label="Key takeaways"><b>Key takeaways</b><ul>'
           + ''.join(f'<li>{html.escape(x)}</li>' for x in items) + '</ul></aside>')
    # after the answer paragraph: skip the disclosure paragraph if the page opens with one
    b = d['body']; pos = 0
    for _ in range(2 if 'class="disclose"' in b[:400] else 1):
        i = b.find('</p>', pos)
        if i == -1: return
        pos = i + 4
    d['body'] = b[:pos] + '\n' + box + '\n' + b[pos:]
    d['takeaways'] = items
BASE = 'https://www.homesimhq.com'
UPDATED = '2026-12-30'
PUBLISHED = '2026-12-22'
def enrich_schema(d):
    import re as _re
    sch = d['schema']
    prod = next((x for x in sch if x.get('@type') == 'Product'), None)
    for x in sch:
        if x.get('@type') == 'Article':
            x['datePublished'] = PUBLISHED
            x['dateModified'] = UPDATED
            x['inLanguage'] = 'en-US'
            x['isPartOf'] = {'@id': BASE + '/#site'}
            x['mainEntityOfPage'] = {'@id': BASE + d['url']}
            x['author'] = {'@type': 'Organization', 'name': 'HomeSimHQ editors', 'url': BASE + '/about/', 'publishingPrinciples': BASE + '/editorial-policy/'}
            if d.get('image'): x['image'] = BASE + d['image']
            kw = FOCUS.get(d['url']) or d.get('primary_keyword')
            if kw: x['keywords'] = kw
            if prod: x['about'] = {'@type': 'Product', 'name': prod['name']}
            x['citation'] = list(dict.fromkeys(_re.findall(r'<li><a href="(https?://[^"]+)"', d['tail'])))[:25]
            if not x['citation']: del x['citation']
    if d['page_type'] in ('pillar', 'best-list') and not any(x.get('@type') == 'ItemList' for x in sch):
        picks = _re.findall(r'<section class="pk rv" id="([^"]+)"[^>]*>.*?<h3 id="[^"]+">(.*?)</h3>', d['body'], _re.S)
        if picks:
            sch.append({'@type': 'ItemList', 'name': d['h1'], 'itemListOrder': 'https://schema.org/ItemListOrderAscending', 'numberOfItems': len(picks),
                        'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': _re.sub('<[^>]+>', '', n), 'url': f"{BASE}{d['url']}#{pid}"} for i, (pid, n) in enumerate(picks)]})
BOTTOM = json.load(open(os.path.join(DATA, 'bottomline.json'))) if os.path.exists(os.path.join(DATA, 'bottomline.json')) else {}
def place_bottomline(d):
    bl = BOTTOM.get(d['url'])
    if not bl:
        return
    sec = f'<h2 id="bottom-line">{html.escape(bl[0])}</h2><p>{html.escape(bl[1])}</p>'
    i = d['body'].find('<h2 id="method">')
    d['body'] = (d['body'][:i] + sec + d['body'][i:]) if i != -1 else d['body'] + sec
    ids = [t['id'] for t in d['toc']]
    at = ids.index('method') if 'method' in ids else (ids.index('faq') if 'faq' in ids else len(ids))
    d['toc'].insert(at, {'id': 'bottom-line', 'label': 'Bottom line'})
def frame_fig(im):
    from helpers import figure
    cap = im.get('caption', '') + (f' Photo: <a href="{im["credit_url"]}" rel="noopener" target="_blank">{im["credit"]}</a>.' if im.get('credit') else '')
    return figure(im['src'], im['alt'], im['w'], im['h'], cap.strip())
for d in frame.CAPTURE:
    if d['url'] in seen: continue
    seen.add(d['url'])
    place_images(d)
    place_takeaways(d)
    place_bottomline(d)
    r = TM.get(d['url'], {})
    d['page_type'] = r.get('page_type') or ('trust' if d['url'].count('/') == 2 and d['url'] not in TM else 'page')
    d['primary_keyword'] = r.get('primary_keyword', '')
    d['published'] = PUBLISHED
    d['updated'] = UPDATED
    enrich_schema(d)
    d['draft'] = False
    fid = d['url'].strip('/').replace('/', '--')
    json.dump(d, open(os.path.join(DEST, fid + '.json'), 'w'), ensure_ascii=False, indent=1)
print(len(seen), sorted(seen))
