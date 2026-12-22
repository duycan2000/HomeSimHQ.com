"""Shared article frame for HomeSimHQ template pages (same header/footer/tokens as the homepage)."""
import json, re, html

import os
_HOME = os.environ.get('HOMEPAGE_HTML', '')
SRC = open(_HOME, encoding='utf-8').read() if _HOME and os.path.exists(_HOME) else ''
if SRC:  # standalone HTML previews need the homepage HTML (set HOMEPAGE_HTML); the Astro export does not
    CSS_ALL = SRC.split('<style>')[1].split('</style>')[0]

    def _block(start, end=None):
        i = CSS_ALL.index(start)
        j = CSS_ALL.index(end, i + 1) if end else len(CSS_ALL)
        return CSS_ALL[i:j]

    # base tokens + buttons + header (everything before the hero block)
    BASE_CSS = CSS_ALL[:CSS_ALL.index('/* hero */')]
    FOOTER_CSS = _block('/* footer */', '@media (max-width:1040px)')
    REVEAL_CSS = _block('/* reveal */', '/* hero intro */')
    PHOTO_CREDIT_CSS = '.photo-credit{font-size:12px;line-height:18px;color:var(--panel-muted);margin-top:6px}.photo-credit a{color:var(--panel-muted);text-decoration:underline}\n'

    HEADER = SRC[SRC.index('<a class="skip"'):SRC.index('<main id="main">')]
    FOOTER = SRC[SRC.index('<footer class="ftr">'):SRC.index('</footer>') + len('</footer>')]
    # footer photo credits belong to the homepage only
    FOOTER = re.sub(r'<p class="photo-credit">.*?</p>', '', FOOTER, flags=re.S)
    HEADER = HEADER.replace('href="#finder"', 'href="/#finder"')
else:
    BASE_CSS = FOOTER_CSS = REVEAL_CSS = HEADER = FOOTER = ''

ARTICLE_CSS = r"""
/* ---------- article frame ---------- */
.crumbs{font-size:14px;line-height:20px;color:var(--ink-muted);padding:8px 0 0}
.crumbs ol{display:flex;flex-wrap:wrap;gap:6px;list-style:none;margin:0;padding:0}
.crumbs li+li::before{content:"/";margin-right:6px;color:#9AB0C6}
.crumbs a{color:var(--ink-muted);text-decoration:none}
.crumbs a:hover{color:var(--flight-strong)}

.a-hero{margin:14px 16px 0;border-radius:36px;position:relative;overflow:hidden;background:linear-gradient(160deg,#DCEBF7 0%,#EEF4FA 55%,#FDF1E8 100%);isolation:isolate}
.a-hero .wrap{padding-top:44px;padding-bottom:48px;display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:40px;align-items:center}
.a-hero h1{font-size:58px;line-height:60px;letter-spacing:-.8px}
.a-hero .lede{font-size:19px;line-height:31px;color:#29476A;margin-top:18px;max-width:640px}
.a-hero .arc-deco{position:absolute;right:-30px;top:-20px;z-index:-1;opacity:.55;pointer-events:none}
.meta{display:flex;flex-wrap:wrap;align-items:center;gap:10px 18px;margin-top:22px;font-size:14px;line-height:20px;color:var(--ink-muted)}
.meta .who{display:flex;align-items:center;gap:10px;color:var(--ink)}
.meta .avatar{width:38px;height:38px;border-radius:50%;background:var(--panel);color:#fff;display:flex;align-items:center;justify-content:center;font-family:var(--display);font-weight:600}
.meta a{color:var(--ink-muted)}
.hero-side{display:flex;flex-direction:column;gap:12px}

.verify{display:inline-flex;align-items:center;gap:6px;background:#FFF4C2;color:#6B4E00;border-radius:8px;padding:1px 8px;font-size:13px;line-height:20px;font-weight:600;font-family:var(--sans);vertical-align:1px;white-space:normal;max-width:100%}
.verify::before{content:"!";width:15px;height:15px;border-radius:50%;background:#E0A800;color:#fff;font-size:11px;line-height:15px;text-align:center}

.disclose{font-size:14px;line-height:21px;color:var(--ink-muted);background:var(--sheet);border-radius:16px;padding:12px 16px;box-shadow:var(--shadow)}
.disclose a{color:var(--ink-muted)}

.quick{background:var(--panel);color:#fff;border-radius:var(--r-card);padding:24px 26px;box-shadow:var(--shadow-hi);position:relative;overflow:hidden}
.quick::after{content:"";position:absolute;width:260px;height:260px;right:-90px;top:-110px;border-radius:50%;background:radial-gradient(circle,rgba(47,128,237,.45),transparent 65%);pointer-events:none}
.quick h2{font-size:24px;line-height:30px;margin-bottom:10px;position:relative}
.quick p,.quick li{color:#DCE6F2;position:relative}
.quick ul{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:10px;position:relative}
.quick li{display:grid;grid-template-columns:auto minmax(0,1fr);gap:12px;align-items:baseline;font-size:16px;line-height:24px}
.quick li b{color:#fff}
.quick li a{color:#fff}
.quick .tag{font-size:12px;line-height:18px;font-weight:600;background:rgba(255,255,255,.12);color:#FFD2B5;border-radius:var(--r-pill);padding:2px 10px;white-space:nowrap}

.layout{display:grid;grid-template-columns:240px minmax(0,1fr);gap:56px;padding-top:56px;align-items:start}
.toc{position:sticky;top:96px;font-size:15px;line-height:22px}
.toc b{display:block;font-family:var(--display);font-weight:600;font-size:17px;margin-bottom:10px}
.toc ol{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:2px;border-left:2px solid var(--line)}
.toc a{display:block;padding:6px 14px;margin-left:-2px;border-left:2px solid transparent;color:var(--ink-muted);text-decoration:none;transition:color .2s,border-color .2s}
.toc a:hover{color:var(--ink)}
.toc a.on{color:var(--ink);border-left-color:var(--flight);font-weight:600}

.prose{max-width:760px;min-width:0}
.prose > *+*{margin-top:20px}
.prose h2{font-size:36px;line-height:40px;margin-top:64px;scroll-margin-top:100px}
.prose h2:first-child{margin-top:0}
.prose h3{font-size:24px;line-height:30px;margin-top:36px;scroll-margin-top:100px}
.prose ul,.prose ol{padding-left:22px;margin-bottom:0}
.prose li+li{margin-top:8px}
.prose li::marker{color:var(--flight)}
.prose strong{color:var(--ink)}
.prose .small{font-size:14px;line-height:21px;color:var(--ink-muted)}
.prose figure{margin:28px 0 0}
.prose figcaption{font-size:14px;line-height:21px;color:var(--ink-muted);margin-top:10px}
.callout{border-radius:20px;padding:18px 20px;background:var(--radar-soft)}
.callout.warm{background:var(--flight-soft)}
.callout.green{background:var(--turf-soft)}
.callout b:first-child{display:block;font-family:var(--display);font-size:19px;line-height:24px;margin-bottom:4px}
.hand-note{font-family:var(--hand);font-weight:600;font-size:24px;line-height:26px;color:var(--flight);display:block;transform:rotate(-2deg);margin-top:28px}

/* tables */
.tbl-wrap{overflow-x:auto;border-radius:20px;background:var(--sheet);box-shadow:var(--shadow);-webkit-overflow-scrolling:touch}
table{border-collapse:collapse;width:100%;font-size:15px;line-height:22px;min-width:640px}
caption{text-align:left;padding:16px 18px 0;font-size:14px;color:var(--ink-muted);caption-side:top}
th,td{text-align:left;padding:12px 16px;border-bottom:1px solid var(--line);vertical-align:top}
thead th{font-family:var(--display);font-weight:600;font-size:16px;color:var(--ink);background:var(--paper);position:sticky;top:0}
tbody tr:last-child td,tbody tr:last-child th{border-bottom:0}
tbody th{font-weight:600}
tbody th a{color:var(--ink)}
td.num,.num{font-family:var(--mono);font-weight:500;white-space:nowrap}
tbody tr{transition:background .2s}
tbody tr:hover{background:#F8FAFD}
.yes{color:var(--turf);font-weight:600}.no{color:var(--flight-strong);font-weight:600}

/* ranked picks */
.picklist{list-style:none;padding:0!important;margin:28px 0 0;display:flex;flex-direction:column;gap:28px;counter-reset:pk}
.picklist > li{margin:0!important}
.pk{background:var(--sheet);border-radius:var(--r-card);box-shadow:var(--shadow);overflow:hidden;scroll-margin-top:100px}
.pk-top{display:grid;grid-template-columns:220px minmax(0,1fr);gap:0}
.pk-art{position:relative;display:flex;align-items:center;justify-content:center;min-height:220px}
.pk-art .rank{position:absolute;left:14px;top:14px;width:36px;height:36px;border-radius:50%;background:var(--sheet);font-family:var(--display);font-weight:600;font-size:18px;display:flex;align-items:center;justify-content:center;box-shadow:0 2px 8px rgba(14,42,71,.1)}
.pk-art svg{transition:transform .7s var(--ease)}
.pk:hover .pk-art svg{transform:scale(1.06) rotate(-2deg)}
.pk-body{padding:22px 24px 22px;display:flex;flex-direction:column;gap:10px}
.pk-label{align-self:flex-start;font-size:13px;line-height:18px;font-weight:600;background:var(--flight-soft);color:var(--flight-strong);padding:4px 12px;border-radius:var(--r-pill)}
.pk h3{margin:0!important;font-size:28px;line-height:32px}
.pk-buy{display:flex;flex-wrap:wrap;align-items:center;gap:12px 18px;margin-top:6px}
.pk-buy .price{font-family:var(--mono);font-size:20px}
.pk-buy .was{font-size:14px;color:var(--ink-muted)}
.pk .btn{min-height:46px;padding:0 20px;font-size:15px}
.pk-why{padding:0 24px 22px;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:16px}
.pk-why div{border-radius:16px;padding:14px 16px}
.pk-why .good{background:var(--turf-soft)}
.pk-why .bad{background:var(--flight-soft)}
.pk-why b{font-family:var(--display);font-size:17px;display:block;margin-bottom:4px}
.pk-why ul{margin:0;padding-left:18px;font-size:15px;line-height:22px}
.pk-why li+li{margin-top:4px}
.pk-specs{display:flex;flex-wrap:wrap;gap:6px;list-style:none;margin:0;padding:0!important}
.pk-specs li{margin:0!important;font-size:13px;line-height:18px;background:var(--paper);padding:4px 10px;border-radius:var(--r-pill);color:var(--ink-muted)}
.pk-more{padding:0 24px 22px;font-size:15px;line-height:24px;color:var(--ink-muted)}

/* verdict / score */
.verdict{display:grid;grid-template-columns:minmax(0,1fr) 260px;gap:0;background:var(--sheet);border-radius:var(--r-card);box-shadow:var(--shadow-hi);overflow:hidden}
.verdict .v-txt{padding:24px 26px;display:flex;flex-direction:column;gap:12px}
.verdict .v-side{background:var(--panel);color:#fff;padding:24px;display:flex;flex-direction:column;gap:12px;justify-content:center}
.verdict .v-side .price{font-family:var(--mono);font-size:28px;line-height:32px}
.verdict .v-side small{color:var(--panel-muted);font-size:13px;line-height:19px}
.fit{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:14px}
.fit div{border-radius:16px;padding:14px 16px}
.fit .good{background:var(--turf-soft)}.fit .bad{background:var(--flight-soft)}
.fit b{font-family:var(--display);font-size:17px;display:block;margin-bottom:4px}
.fit ul{margin:0;padding-left:18px;font-size:15px;line-height:22px}

/* cards grid (hub) */
.cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.card{background:var(--sheet);border-radius:20px;box-shadow:var(--shadow);padding:20px;text-decoration:none;color:var(--ink);display:flex;flex-direction:column;gap:8px;transition:transform .4s var(--ease),box-shadow .4s var(--ease)}
.card:hover{transform:translateY(-4px);box-shadow:var(--shadow-hi);color:var(--ink)}
.card b{font-family:var(--display);font-weight:600;font-size:21px;line-height:26px}
.card span{font-size:14px;line-height:20px;color:var(--ink-muted)}
.card .num{font-size:15px;color:var(--ink);margin-top:auto}
.chiprow{display:flex;flex-wrap:wrap;gap:8px;list-style:none;margin:0;padding:0!important}
.chiprow li{margin:0!important}
.chiprow a{display:inline-block;padding:8px 16px;border-radius:var(--r-pill);background:var(--sheet);box-shadow:var(--shadow);text-decoration:none;color:var(--ink);font-weight:500;font-size:15px;transition:transform .25s var(--ease),background .25s}
.chiprow a:hover{transform:translateY(-2px);background:var(--ink);color:#fff}

/* ladder chart */
.ladder{background:var(--sheet);border-radius:var(--r-card);box-shadow:var(--shadow);padding:22px 24px}
.ladder-row{display:grid;grid-template-columns:170px minmax(0,1fr) 96px;gap:14px;align-items:center;padding:7px 0;font-size:15px;line-height:20px}
.ladder-row a{color:var(--ink);text-decoration:none;font-weight:600}
.ladder-row a:hover{color:var(--flight-strong)}
.ladder-track{height:14px;border-radius:999px;background:var(--paper);position:relative;overflow:hidden}
.ladder-bar{position:absolute;left:0;top:0;bottom:0;border-radius:999px;transform-origin:left;transform:scaleX(0);transition:transform 1.1s var(--ease)}
.in .ladder-bar{transform:scaleX(1)}
.ladder-row .num{text-align:right;font-size:14px}
.ladder-key{display:flex;flex-wrap:wrap;gap:14px;font-size:13px;color:var(--ink-muted);margin-top:12px}
.ladder-key i{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:6px;vertical-align:0}

/* diagrams + tools */
.diagram{background:var(--sheet);border-radius:var(--r-card);box-shadow:var(--shadow);padding:18px}
.diagram svg{width:100%;height:auto}
.dimline{stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset 1.2s var(--ease)}
.in .dimline{stroke-dashoffset:0}
.tool{background:var(--panel);color:#fff;border-radius:var(--r-card);padding:24px;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:24px;align-items:center}
.tool h3{margin:0 0 8px!important;color:#fff}
.tool p{color:var(--panel-muted);font-size:15px;line-height:23px}
.tool fieldset{border:0;margin:0 0 14px;padding:0}
.tool legend{font-size:14px;color:var(--panel-muted);margin-bottom:8px;padding:0}
.seg{display:flex;flex-wrap:wrap;gap:6px}
.seg label{position:relative}
.seg input{position:absolute;inset:0;opacity:0;margin:0;cursor:pointer;z-index:2}
.seg span{display:inline-block;padding:8px 14px;border-radius:var(--r-pill);background:rgba(255,255,255,.1);font-size:14px;line-height:20px;transition:background .25s,color .25s}
.seg input:checked + span{background:#fff;color:var(--ink)}
.seg input:focus-visible + span{outline:2px solid #fff;outline-offset:2px}
.readout{background:rgba(255,255,255,.08);border-radius:18px;padding:20px;display:flex;flex-direction:column;gap:6px}
.readout .big{font-family:var(--mono);font-size:40px;line-height:44px;color:#fff}
.readout .row{display:flex;justify-content:space-between;gap:10px;font-size:15px;color:var(--panel-muted)}
.readout .row b{color:#fff;font-family:var(--mono);font-weight:500}
.readout .risk{align-self:flex-start;font-size:13px;font-weight:600;border-radius:var(--r-pill);padding:3px 12px;background:#FFD2B5;color:#7A2E06}

/* faq */
.faq{display:flex;flex-direction:column;gap:10px}
.faq details{background:var(--sheet);border-radius:18px;box-shadow:var(--shadow);overflow:hidden}
.faq summary{cursor:pointer;list-style:none;padding:16px 20px;font-family:var(--display);font-weight:600;font-size:19px;line-height:25px;display:flex;justify-content:space-between;gap:16px;align-items:center}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"";flex:none;width:12px;height:12px;border-right:2px solid var(--flight);border-bottom:2px solid var(--flight);transform:rotate(45deg) translateY(-3px);transition:transform .35s var(--ease)}
.faq details[open] summary::after{transform:rotate(225deg) translateY(-3px)}
.faq .ans{padding:0 20px 18px;color:var(--ink-muted)}

/* method + sources */
.how{display:grid;grid-template-columns:auto minmax(0,1fr);gap:16px;background:var(--sheet);border-radius:var(--r-card);box-shadow:var(--shadow);padding:22px}
.how .ico{width:52px;height:52px;border-radius:16px;background:var(--radar-soft);display:flex;align-items:center;justify-content:center}
.how p{font-size:15px;line-height:24px;color:var(--ink-muted)}
.how b{font-family:var(--display);font-size:20px;color:var(--ink);display:block;margin-bottom:4px}
.sources-list{font-size:14px;line-height:21px;color:var(--ink-muted);padding-left:20px}
.sources-list li+li{margin-top:6px}
.sources-list a{color:var(--ink-muted)}

.related{padding-top:72px}
.related h2{font-size:32px;line-height:36px;margin-bottom:20px}
.related .cards{grid-template-columns:repeat(4,minmax(0,1fr))}

@media (max-width:1040px){
  .nav{display:none}
  .layout{grid-template-columns:minmax(0,1fr);gap:0;padding-top:36px}
  .toc{display:none}
  .a-hero .wrap{grid-template-columns:minmax(0,1fr)}
  .cards,.related .cards{grid-template-columns:repeat(2,minmax(0,1fr))}
  .verdict{grid-template-columns:minmax(0,1fr)}
  .tool{grid-template-columns:minmax(0,1fr)}
  .ftr .wrap{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media (max-width:640px){
  h2{font-size:30px;line-height:34px}
  .a-hero{margin:10px 8px 0;border-radius:26px}
  .a-hero h1{font-size:38px;line-height:41px}
  .a-hero .wrap{padding-top:30px;padding-bottom:32px}
  .hdr-right .btn{display:none}
  .hdr{position:relative}
  .prose h2{font-size:30px;line-height:34px;margin-top:48px}
  .pk-top{grid-template-columns:minmax(0,1fr)}
  .pk-art{min-height:170px}
  .pk-why,.fit{grid-template-columns:minmax(0,1fr)}
  .cards,.related .cards{grid-template-columns:minmax(0,1fr)}
  .ladder-row{grid-template-columns:110px minmax(0,1fr) 80px;font-size:14px}
  .ftr .wrap{grid-template-columns:minmax(0,1fr)}
  .how{grid-template-columns:minmax(0,1fr)}
}
@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}
  .rv{opacity:1;transform:none}
  .ladder-bar{transform:none}
  .dimline{stroke-dashoffset:0}
}
"""

SCRIPT = r"""<script>
(function(){
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hdr=document.getElementById('hdr');
  addEventListener('scroll',function(){hdr.classList.toggle('scrolled',scrollY>20)},{passive:true});
  if('IntersectionObserver' in window && !reduce){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});
    document.querySelectorAll('.rv').forEach(function(el){io.observe(el)});
  } else document.querySelectorAll('.rv').forEach(function(el){el.classList.add('in')});
  var links=[].slice.call(document.querySelectorAll('.toc a'));
  if(links.length && 'IntersectionObserver' in window){
    var map={};links.forEach(function(a){map[a.getAttribute('href').slice(1)]=a});
    var so=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){links.forEach(function(a){a.classList.remove('on')});var a=map[e.target.id];if(a)a.classList.add('on')}})},{rootMargin:'-20% 0px -70% 0px'});
    Object.keys(map).forEach(function(id){var s=document.getElementById(id);if(s)so.observe(s)});
  }
  EXTRA
})();
</script>"""

BASE = 'https://www.homesimhq.com'
CAPTURE = []

def page(*, url, title, description, h1, lede, crumbs, body, faq=None, schema_extra=None,
         updated='2026-12-10', hero_side='', toc=None, extra_js='', extra_css='', author=True, related='', tail=''):
    CAPTURE.append(dict(url=url, title=title, description=description, h1=h1, lede=lede, crumbs=[{'name': n, 'href': u} for n, u in crumbs],
                        body=body, tail=tail, faq=[{'q': q, 'a': a} for q, a in (faq or [])], schema=schema_extra or [], updated=updated,
                        hero_side=hero_side, toc=[{'id': i, 'label': t} for i, t in (toc or [])], extra_js=extra_js, extra_css=extra_css,
                        author=author, related=related))
    canonical = BASE + url
    graph = [
        {"@type": "Organization", "@id": BASE + "/#org", "name": "HomeSimHQ", "url": BASE + "/"},
        {"@type": "WebSite", "@id": BASE + "/#site", "url": BASE + "/", "name": "HomeSimHQ", "publisher": {"@id": BASE + "/#org"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate(crumbs)]},
    ]
    if schema_extra:
        graph.extend(schema_extra)
    if faq:
        graph.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}} for q, a in faq]})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=None)

    crumb_html = '<nav class="crumbs wrap" aria-label="Breadcrumb"><ol>' + ''.join(
        (f'<li><a href="{u}">{html.escape(n)}</a></li>' if i < len(crumbs) - 1 else f'<li aria-current="page">{html.escape(n)}</li>')
        for i, (n, u) in enumerate(crumbs)) + '</ol></nav>'

    meta = ''
    if author:
        meta = ('<div class="meta"><span class="who"><span class="avatar" aria-hidden="true">HS</span>'
                '<span>By <a href="/about/">HomeSimHQ editors</a> <span class="verify">CẦN XÁC NHẬN: author name and bio</span></span></span>'
                f'<span>Updated <time datetime="{updated}">December 10, 2026</time></span>'
                '<span><a href="/how-we-research/">How we research</a></span></div>')

    toc_html = ''
    if toc:
        toc_html = '<nav class="toc" aria-label="On this page"><b>On this page</b><ol>' + ''.join(
            f'<li><a href="#{i}">{html.escape(t)}</a></li>' for i, t in toc) + '</ol></nav>'

    faq_html = ''
    if faq:
        faq_html = ('<h2 id="faq">Questions people ask</h2><div class="faq">' + ''.join(
            f'<details><summary>{html.escape(q)}</summary><div class="ans"><p>{a}</p></div></details>' for q, a in faq) + '</div>')

    arc = ('<svg class="arc-deco" width="520" height="300" viewBox="0 0 520 300" aria-hidden="true">'
           '<path d="M10 290 Q 260 -80 510 230" fill="none" stroke="#E8590C" stroke-width="3" stroke-dasharray="2 12" stroke-linecap="round"/>'
           '<circle cx="510" cy="230" r="7" fill="#fff" stroke="#E8590C" stroke-width="3"/></svg>')

    layout_open = '<div class="wrap layout">' + toc_html + '<article class="prose">' if toc else '<div class="wrap"><article class="prose" style="max-width:none;padding-top:48px">'

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:type" content="article">
<meta property="og:url" content="{canonical}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Condensed:wght@500;600&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@500&family=Caveat:wght@600&display=swap" rel="stylesheet">
<script type="application/ld+json">{ld}</script>
<style>
{BASE_CSS}{FOOTER_CSS}{REVEAL_CSS}{ARTICLE_CSS}{extra_css}
</style>
</head>
<body>
{HEADER}<main id="main">
{crumb_html}
<header class="a-hero">
  {arc}
  <div class="wrap">
    <div>
      <h1>{h1}</h1>
      <p class="lede">{lede}</p>
      {meta}
    </div>
    <div class="hero-side">{hero_side}</div>
  </div>
</header>
{layout_open}
{body}
{faq_html}
{tail}
</article>
</div>
{related}
</main>
{FOOTER}
{SCRIPT.replace('EXTRA', extra_js)}
</body>
</html>
"""

def disclosure():
    return ('<p class="disclose">We may earn a commission when you buy through links on this page. '
            'It does not change which products we list or how we rank them. <a href="/affiliate-disclosure/">How that works</a>.</p>')

def how_block(text):
    return ('<div class="how rv"><span class="ico" aria-hidden="true"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#1D5FBF" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4M8 11h6M11 8v6"/></svg></span>'
            f'<div><b>How we put this page together</b><p>{text}</p></div></div>')

def sources(items):
    return '<h2 id="sources">Sources</h2><ol class="sources-list">' + ''.join(
        f'<li><a href="{u}" rel="nofollow noopener" target="_blank">{html.escape(t)}</a>{(" " + note) if note else ""}</li>' for t, u, note in items) + '</ol>'

def related(cards):
    return ('<section class="wrap related" aria-labelledby="rel-t"><h2 id="rel-t">Keep reading</h2><div class="cards">' + ''.join(
        f'<a class="card rv" href="{u}"><b>{html.escape(t)}</b><span>{html.escape(d)}</span></a>' for t, d, u in cards) + '</div></section>')

def buy(url_slug, label='Check price'):
    return (f'<a class="btn btn-primary" href="/go/{url_slug}/" rel="sponsored nofollow">{label} <span class="ball" aria-hidden="true"></span></a>')

# ---------- device illustrations (no product photos: no licence for maker images) ----------
def art(kind, tint):
    bg = {'orange': 'var(--flight-soft)', 'blue': 'var(--radar-soft)', 'green': 'var(--turf-soft)', 'mist': 'var(--mist)'}[tint]
    shapes = {
        'radar-small': '<rect x="52" y="44" width="56" height="74" rx="12" fill="#0E2A47"/><rect x="60" y="54" width="40" height="30" rx="6" fill="#16385D"/><circle cx="80" cy="102" r="6" fill="#E8590C"/><path d="M80 118v20M66 150l14-12 14 12" stroke="#0E2A47" stroke-width="4" stroke-linecap="round" fill="none"/>',
        'radar-cam': '<rect x="36" y="50" width="88" height="62" rx="14" fill="#0E2A47"/><circle cx="62" cy="81" r="12" fill="#2F80ED"/><circle cx="62" cy="81" r="5" fill="#E3EEFD"/><circle cx="98" cy="81" r="12" fill="#2F80ED"/><circle cx="98" cy="81" r="5" fill="#E3EEFD"/><path d="M80 112v24M64 150l16-14 16 14" stroke="#0E2A47" stroke-width="4" stroke-linecap="round" fill="none"/>',
        'side-cam': '<path d="M44 124 L60 58 Q62 50 70 50 H112 Q120 50 118 58 L104 124Z" fill="#0E2A47"/><circle cx="82" cy="76" r="11" fill="#2F80ED"/><circle cx="82" cy="76" r="4" fill="#E3EEFD"/><rect x="64" y="96" width="40" height="8" rx="4" fill="#E8590C"/><ellipse cx="80" cy="132" rx="52" ry="6" fill="rgba(14,42,71,.14)"/>',
        'tower': '<rect x="54" y="36" width="52" height="96" rx="12" fill="#0E2A47"/><rect x="62" y="46" width="36" height="28" rx="6" fill="#2F80ED"/><circle cx="80" cy="96" r="9" fill="#16385D"/><circle cx="80" cy="96" r="4" fill="#B4C5DA"/><ellipse cx="80" cy="138" rx="44" ry="6" fill="rgba(14,42,71,.14)"/>',
        'overhead': '<rect x="20" y="40" width="120" height="22" rx="11" fill="#0E2A47"/><circle cx="52" cy="51" r="6" fill="#2F80ED"/><circle cx="80" cy="51" r="6" fill="#2F80ED"/><circle cx="108" cy="51" r="6" fill="#2F80ED"/><path d="M52 62 L36 130 M108 62 L124 130" stroke="#2F80ED" stroke-width="2" stroke-dasharray="3 6" fill="none"/><rect x="40" y="126" width="80" height="10" rx="5" fill="#3E7B4F"/><circle cx="80" cy="122" r="5" fill="#fff" stroke="#0E2A47" stroke-width="1.5"/>',
        'puck': '<ellipse cx="80" cy="108" rx="40" ry="14" fill="#0E2A47"/><rect x="40" y="84" width="80" height="24" fill="#0E2A47"/><ellipse cx="80" cy="84" rx="40" ry="14" fill="#16385D"/><circle cx="80" cy="84" r="6" fill="#E8590C"/><ellipse cx="80" cy="132" rx="46" ry="6" fill="rgba(14,42,71,.14)"/>',
    }
    return (f'<div class="pk-art" style="background:{bg}"><svg width="160" height="160" viewBox="0 0 160 160" aria-hidden="true">'
            f'{shapes[kind]}</svg>RANK</div>')
