"""Rank Math style on-page check + thin-content floors for every page in src/content/pages.
Usage: python3 tools/content/qa.py [url-substring]
Focus keyword: data/focus.json override, else topical map primary_keyword."""
import json, os, re, sys, csv, html as H

HERE = os.path.dirname(os.path.abspath(__file__))
PAGES = os.path.join(HERE, '..', '..', 'src', 'content', 'pages')
TM = {r['url']: r for r in csv.DictReader(open(os.path.join(HERE, 'data', 'golf-topical-map.csv')))}
FOCUS = json.load(open(os.path.join(HERE, 'data', 'focus.json'))) if os.path.exists(os.path.join(HERE, 'data', 'focus.json')) else {}
BANNED = ['delve', 'dive into', 'game-changer', 'game changer', 'elevate your game', 'unlock', 'in the realm of', "it's worth noting", 'whether you\'re a beginner',
          'look no further', 'take your game to the next level', 'seamless', 'robust', 'cutting-edge', 'in conclusion', "in today's", 'when it comes to', 'practise', 'colour', 'licence']
FLOOR = {'pillar': 1500, 'best-list': 1200, 'review': 1500, 'comparison': 900, 'guide': 1200}

def text(s):
    return H.unescape(re.sub(r'<[^>]+>', ' ', s))

def words(s):
    return re.findall(r"[A-Za-z0-9$][A-Za-z0-9'$.,+-]*", s)

def check(d):
    url = d['url']; ptype = d['page_type']; issues = []; notes = []
    if ptype in ('trust', 'page', 'home'):
        return None
    if ptype == 'hub':
        t = text(d['lede'] + ' ' + d['body'] + ''.join(f['a'] for f in d['faq'])); n = len(words(t))
        if len(d['title']) > 60: issues.append(f'title {len(d["title"])} chars')
        if not (140 <= len(d['description']) <= 160): issues.append(f'desc {len(d["description"])} chars')
        if n < 500: issues.append(f'hub {n} words < 500')
        if len(set(re.findall(r'href="(/[^"#]*)"', d['body']))) < 5: issues.append('hub <5 internal links')
        if '<table' not in d['body']: notes.append('hub without table')
        if len(d['faq']) < 2: issues.append('hub <2 FAQ')
        return url, '(hub)', n, max(0, 100 - 8 * len(issues) - 2 * len(notes)), issues, notes
    kw = (FOCUS.get(url) or d.get('primary_keyword') or TM.get(url, {}).get('primary_keyword', '')).lower()
    body = d['body'] + ''.join(f['a'] for f in d['faq']) + d['tail']
    full = d['lede'] + ' ' + body
    t = text(full); w = words(t); n = len(w)
    tl = d['title'].lower()
    if len(d['title']) > 60: issues.append(f'title {len(d["title"])} chars')
    if kw not in tl: issues.append('focus kw not in title')
    elif not tl.startswith(kw) and tl.find(kw) > 25: notes.append('kw not near start of title')
    if not (140 <= len(d['description']) <= 160): issues.append(f'desc {len(d["description"])} chars')
    if kw not in d['description'].lower(): issues.append('kw not in description')
    if not set(re.findall(r'[a-z0-9]+', kw)) & set(re.findall(r'[a-z0-9]+', url)): issues.append('kw not in URL')
    first = ' '.join(w[:max(60, n // 10)]).lower()
    if kw not in first: issues.append('kw not in first 10%')
    heads = ' '.join(re.findall(r'<h[23][^>]*>(.*?)</h[23]>', body)).lower()
    kw_core = [x for x in re.findall(r'[a-z0-9$]+', kw) if x not in ('best', 'the', 'a', 'for', 'of')]
    if kw not in heads and not all(x in heads for x in kw_core): issues.append('kw not in any H2/H3')
    dens = t.lower().count(kw) / max(n, 1) * 100   # Rank Math: occurrences / words
    if dens < 0.45: issues.append(f'kw density {dens:.2f}% (< 0.5% Rank Math)')
    elif dens < 0.5: notes.append(f'kw density {dens:.2f}%')
    if dens > 2.5: issues.append(f'kw density {dens:.2f}% (stuffing)')
    if len('https://www.homesimhq.com' + url) > 75: notes.append('URL over 75 chars')
    if not re.search(r'\d', d['title']): notes.append('no number in title')
    if ptype in ('pillar', 'best-list', 'review', 'guide'):
        if not d.get('takeaways'): issues.append('no key takeaways block (AEO)')
        if len(d['faq']) < 3: issues.append('<3 FAQ (AEO)')
    imgs = re.findall(r'<img\b[^>]*>', body)
    if not imgs: issues.append('no image')
    elif not any(kw_core and all(x in (re.search(r'alt="([^"]*)"', i) or [None, ''])[1].lower() for x in kw_core) for i in imgs): issues.append('no image alt with kw')
    for i in imgs:
        if 'alt="' not in i or 'alt=""' in i: issues.append('image without alt')
        if 'width=' not in i: issues.append('image without width/height')
    ext = re.findall(r'<a\b[^>]*href="https?://[^"]+"[^>]*>', full)
    src_links = [a for a in ext if 'sponsored' not in a]
    if len(src_links) < 3: issues.append(f'{len(src_links)} external source links (<3)')
    intl = set(re.findall(r'href="(/[^"#]*)"', full)) - {'/'}
    if len([u for u in intl if not u.startswith('/go/')]) < 3: issues.append('<3 internal links')
    floor = FLOOR.get(ptype, 600)
    if n < floor: issues.append(f'{n} words < {floor}')
    if n > 1200 and not d['toc']: issues.append('no TOC')
    for p in re.findall(r'<p\b[^>]*>(.*?)</p>', body, re.S):
        if len(words(text(p))) > 120: issues.append('paragraph >120 words'); break
    low = t.lower()
    for b in BANNED:
        if b in low: issues.append(f'banned phrase "{b}"')
    if t.count('—') > 4: notes.append(f'{t.count("—")} em dashes')
    if 'CẦN XÁC NHẬN' in full: notes.append(f'{full.count("CẦN XÁC NHẬN")} verify flags')
    if ptype in ('pillar', 'best-list'):
        cols = max([len(re.findall(r'<th scope="col"', tb)) for tb in re.findall(r'<thead>.*?</thead>', body, re.S)] or [0])
        if cols < 5: issues.append(f'comparison table {cols} cols (<5)')
        picks = len(re.findall(r'class="pk rv"', body))
        if not (4 <= picks <= 12): issues.append(f'{picks} picks (want 4-10)')
        if not (4 <= len(d['faq']) <= 6): issues.append(f'{len(d["faq"])} FAQ (want 4-6)')
        if 'id="choose"' not in body and 'How to choose' not in body and 'how to choose' not in body.lower(): issues.append('no how-to-choose section')
    if ptype == 'review':
        for need, lab in [('<table', 'spec table'), ('skip', 'who should skip'), ('owner', 'owner reports')]:
            if need not in body.lower(): issues.append(f'missing {lab}')
    if ptype == 'guide' and '<table' not in body: issues.append('guide without table')
    if 'How we' not in body and ptype in ('pillar', 'best-list', 'review'): issues.append('no how-we-research block')
    score = max(0, 100 - 8 * len(issues) - 2 * len(notes))
    return url, kw, n, score, issues, notes

def main():
    flt = sys.argv[1] if len(sys.argv) > 1 else ''
    bad = 0
    for f in sorted(os.listdir(PAGES)):
        d = json.load(open(os.path.join(PAGES, f)))
        if flt and flt not in d['url']:
            continue
        r = check(d)
        if not r:
            continue
        url, kw, n, score, issues, notes = r
        flag = 'OK ' if not issues else 'FIX'
        bad += bool(issues)
        print(f'{flag} {score:3d}  {url}  [{kw}] {n}w')
        for i in issues: print('      - ' + i)
        for i in notes: print('      · ' + i)
    sys.exit(1 if bad else 0)

if __name__ == '__main__':
    main()
