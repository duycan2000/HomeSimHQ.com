import os, html
from frame import page, disclosure, how_block, sources, related, buy, art
from data import L, V, SRC
from products import P, money

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'preview')
os.makedirs(OUT, exist_ok=True)

def src_items(keys):
    seen, out = set(), []
    for k in keys:
        if k in seen:
            continue
        seen.add(k)
        out.append((SRC[k][0], SRC[k][1], ''))
    return out

def pick_card(rank, key, label, why, good, bad, extra_note=''):
    p = P[key]
    a = art(*p['art']).replace('RANK', f'<span class="rank">{rank}</span>')
    price = money(p['seen'] if p['seen'] else p['list'])
    was = f'<span class="was">List {money(p["list"])}</span>' if p['list'] and p['seen'] and p['seen'] != p['list'] else ''
    where = f'<span class="was">Seen at {html.escape(p["seen_at"])}</span>' if p['seen_at'] else ''
    rev = L(p['review'], f'Read our {p["name"]} review') if p['review'] else ''
    return f"""<li><section class="pk rv" id="{key}" aria-labelledby="{key}-h">
  <div class="pk-top">{a}
    <div class="pk-body">
      <span class="pk-label">{label}</span>
      <h3 id="{key}-h">{p['name']}</h3>
      <ul class="pk-specs"><li>{p['tech']}</li><li>{p['place']}</li><li>{p['inout']}</li></ul>
      <p>{why}</p>
      <div class="pk-buy"><span class="price">{price}</span>{was}{where}{buy(p['slug'])}</div>
    </div>
  </div>
  <div class="pk-why"><div class="good"><b>Good fit if</b><ul>{''.join(f'<li>{g}</li>' for g in good)}</ul></div>
  <div class="bad"><b>Think twice if</b><ul>{''.join(f'<li>{b}</li>' for b in bad)}</ul></div></div>
  <p class="pk-more">Simulator cost after purchase: {p['sim']}. {extra_note} {rev}.</p>
</section></li>"""

def compare_table(keys, caption):
    rows = ''
    for k in keys:
        p = P[k]
        price = money(p['seen'] if p['seen'] else p['list'])
        rows += (f'<tr><th scope="row"><a href="#{k}">{p["name"]}</a></th><td class="num">{price}</td><td>{p["tech"]}</td>'
                 f'<td>{p["place"]}</td><td>{p["inout"]}</td><td>{p["sim_short"]}</td></tr>')
    return (f'<div class="tbl-wrap rv"><table><caption>{caption}</caption><thead><tr><th scope="col">Model</th><th scope="col">Price seen</th>'
            '<th scope="col">How it tracks</th><th scope="col">Where it sits</th><th scope="col">Use</th><th scope="col">Yearly fee for sim play</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>')

def item_list(keys, url):
    return {"@type": "ItemList", "name": "Picks", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": P[k]['name'], "url": f"https://www.homesimhq.com{url}#{k}"} for i, k in enumerate(keys)]}

def article_schema(url, headline, desc):
    return {"@type": "Article", "headline": headline, "description": desc, "datePublished": "2026-12-11", "dateModified": "2026-12-10",
            "mainEntityOfPage": f"https://www.homesimhq.com{url}", "author": {"@type": "Organization", "name": "HomeSimHQ editors", "url": "https://www.homesimhq.com/about/"},
            "publisher": {"@id": "https://www.homesimhq.com/#org"}}

def write(name, content):
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f:
        f.write(content)
    print(name, len(content))


def gcard(rank, pid, label, name, price, specs, why, good, bad, more='', buy_slug=None, art_kind='overhead', tint='blue', was='', where='', review=None):
    """Generic ranked pick card (packages, nets, mats, projectors)."""
    a = art(art_kind, tint).replace('RANK', f'<span class="rank">{rank}</span>')
    w = f'<span class="was">{was}</span>' if was else ''
    wh = f'<span class="was">{where}</span>' if where else ''
    b = buy(buy_slug) if buy_slug else ''
    rv = (' ' + L(review, f'Read our {name} review') + '.') if review else ''
    return f"""<li><section class="pk rv" id="{pid}" aria-labelledby="{pid}-h">
  <div class="pk-top">{a}
    <div class="pk-body">
      <span class="pk-label">{label}</span>
      <h3 id="{pid}-h">{name}</h3>
      <ul class="pk-specs">{''.join(f'<li>{s}</li>' for s in specs)}</ul>
      <p>{why}</p>
      <div class="pk-buy"><span class="price">{price}</span>{w}{wh}{b}</div>
    </div>
  </div>
  <div class="pk-why"><div class="good"><b>Good fit if</b><ul>{''.join(f'<li>{g}</li>' for g in good)}</ul></div>
  <div class="bad"><b>Think twice if</b><ul>{''.join(f'<li>{x}</li>' for x in bad)}</ul></div></div>
  {f'<p class="pk-more">{more}{rv}</p>' if (more or rv) else ''}
</section></li>"""

def table(head, rows, caption=''):
    cap = f'<caption>{caption}</caption>' if caption else ''
    th = ''.join(f'<th scope="col">{h}</th>' for h in head)
    body = ''.join('<tr>' + ''.join((f'<th scope="row">{c}</th>' if i == 0 else f'<td>{c}</td>') for i, c in enumerate(r)) + '</tr>' for r in rows)
    return f'<div class="tbl-wrap rv"><table>{cap}<thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'

def figure(src, alt, w, h, caption=''):
    """Real photo placed in /public/images (webp). Credit goes in the caption."""
    cap = f'<figcaption>{caption}</figcaption>' if caption else ''
    return f'<figure class="rv"><img src="{src}" alt="{alt}" width="{w}" height="{h}" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:22px">{cap}</figure>'

def ext(url, text):
    return f'<a href="{url}" rel="noopener" target="_blank">{text}</a>'
