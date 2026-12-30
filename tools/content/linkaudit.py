"""Internal-link / topical-authority audit on the built site (dist/).
Counts only links inside <main> (header/footer nav excluded), ignores /go/ and pending (<span class="soon">) links.
Rules:
  R1 every required_internal_link in the topical map that is LIVE must be linked from the page
  R2 every hub links to all its live children
  R3 every live child links up to its hub
  R4 every non-trust page gets >= 3 contextual inbound links from other pages
  R5 every leaf links to >= 1 live sibling in its hub
  R6 no anchor text reused for two different targets on one page; no generic anchors ("click here", "here", "read more")
Usage: python3 tools/content/linkaudit.py   (exit 1 when any rule fails)"""
import csv, os, re, sys, html as H
from collections import defaultdict

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
DIST = os.path.join(ROOT, 'dist')
TM = {r['url']: r for r in csv.DictReader(open(os.path.join(ROOT, 'tools', 'content', 'data', 'golf-topical-map.csv')))}
TRUST = {'/about/', '/affiliate-disclosure/', '/contact/', '/corrections-policy/', '/editorial-policy/', '/how-we-research/', '/privacy-policy/', '/404/'}
GENERIC = {'click here', 'here', 'read more', 'this page', 'this', 'link', 'more'}

pages = {}
for dp, _, fs in os.walk(DIST):
    for f in fs:
        if f == 'index.html':
            url = '/' + os.path.relpath(dp, DIST).replace('\\', '/') + '/'
            url = '/' if url == '/./' else url
            pages[url] = open(os.path.join(dp, f), encoding='utf-8').read()
live = set(pages)

out = {}
anchors = {}
for url, h in pages.items():
    m = re.search(r'<main[^>]*>(.*)</main>', h, re.S)
    main = m.group(1) if m else ''
    links = re.findall(r'<a\b[^>]*href="(/[^"#?]*)[^"]*"[^>]*>(.*?)</a>', main, re.S)
    out[url] = set()
    anchors[url] = []
    for href, inner in links:
        if href.startswith('/go/') or re.search(r'\.[a-z0-9]+$', href):
            continue
        href = href if href.endswith('/') else href + '/'
        if href == url:
            continue
        out[url].add(href)
        anchors[url].append((H.unescape(re.sub(r'<[^>]+>', '', inner)).strip().lower(), href))

inb = defaultdict(set)
for u, ts in out.items():
    for t in ts:
        inb[t].add(u)

fails = []
def fail(rule, url, msg):
    fails.append((rule, url, msg))

hub_children = defaultdict(list)
for u in live:
    r = TM.get(u)
    if r and r['page_type'] not in ('hub', 'home') and r['hub'] in live:
        hub_children[r['hub']].append(u)

for u in sorted(live):
    if u in TRUST:
        continue
    r = TM.get(u)
    if r:
        req = [x.strip() for x in r['required_internal_links'].split('|') if x.strip()]
        miss = [x for x in req if x in live and x not in out[u]]
        if miss: fail('R1', u, 'missing required: ' + ', '.join(miss))
        if r['page_type'] == 'hub':
            miss = [c for c in hub_children[u] if c not in out[u]]
            if miss: fail('R2', u, 'hub missing children: ' + ', '.join(miss))
        elif r['page_type'] != 'home':
            if r['hub'] in live and r['hub'] not in out[u]: fail('R3', u, 'no link up to hub ' + r['hub'])
            sibs = [c for c in hub_children[r['hub']] if c != u]
            if sibs and not any(s in out[u] for s in sibs): fail('R5', u, 'no sibling link')
    if u != '/' and len(inb[u] - {u}) < 3:
        fail('R4', u, f'only {len(inb[u])} inbound: ' + ', '.join(sorted(inb[u])))
    seen = {}
    for a, t in anchors[u]:
        if a in GENERIC: fail('R6', u, f'generic anchor "{a}" -> {t}')
        if a and a in seen and seen[a] != t: fail('R6', u, f'anchor "{a}" used for {seen[a]} and {t}')
        seen.setdefault(a, t)

print(f'{len(live)} live pages audited')
for u in sorted(live):
    if u in TRUST: continue
    print(f'  {u:58s} out {len(out[u]):3d}  in {len(inb[u]):3d}')
for rule, u, msg in fails:
    print(f'FAIL {rule} {u}: {msg}')
print('OK' if not fails else f'{len(fails)} failures')
sys.exit(1 if fails else 0)
