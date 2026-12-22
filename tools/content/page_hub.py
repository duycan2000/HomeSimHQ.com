import os
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
import csv, json, math
from helpers import *
from data import LIVE

URL = '/launch-monitors/'
TM = {r['url']: r for r in csv.DictReader(open(os.path.join(DATA, 'golf-topical-map.csv')))}
LINKS = json.load(open(os.path.join(DATA, 'links.json')))

TECH_COL = {'radar': ('#E8590C', 'Radar'), 'mix': ('#2F80ED', 'Radar + camera'), 'cam': ('#3E7B4F', 'Camera'), 'over': ('#0E2A47', 'Overhead')}
TECH_OF = {'r10': 'radar', 'lm1': 'radar', 'kit': 'mix', 'mevo2': 'mix', 'mlm2pro': 'mix', 'stmax': 'mix', 'square': 'cam', 'blp': 'cam', 'gc3': 'cam', 'r50': 'cam', 'xo2': 'over', 'io': 'over'}

def card(url, title, desc, price=''):
    inner = f'<b>{title}</b><span>{desc}</span>' + (f'<span class="num">{price}</span>' if price else '')
    return f'<a class="card rv" href="{url}">{inner}</a>'

def build():
    # price ladder (log scale)
    TITLE = {}
    order = sorted(P, key=lambda k: (P[k]['list'] or P[k]['seen']))
    lo, hi = math.log10(150), math.log10(16000)
    rows = ''
    for k in order:
        p = P[k]
        v = p['list'] or p['seen']
        w = (math.log10(v) - lo) / (hi - lo) * 100
        col = TECH_COL[TECH_OF[k]][0]
        rows += (f'<div class="ladder-row"><span>{L(p["review"], p["name"]) if p["review"] else p["name"]}</span><span class="ladder-track"><span class="ladder-bar" style="width:{w:.1f}%;background:{col}"></span></span>'
                 f'<span class="num">{money(v)}</span></div>')
    key = ''.join(f'<span><i style="background:{c}"></i>{n}</span>' for c, n in TECH_COL.values())

    # reviews grid
    by_review = {p['review']: p for p in P.values() if p['review']}
    TITLE = {'/launch-monitors/skytrak-st-max-review/': 'SkyTrak ST MAX Review', '/launch-monitors/uneekor-eye-xo2-review/': 'Uneekor EYE XO2 Review'}
    out = LINKS['/launch-monitors/']['out']
    reviews = [u for u in out if u.endswith('-review/')]
    lists = [u for u in out if '/best-' in u]
    versus = [u for u in out if '-vs-' in u]
    setup = [u for u in out if 'setup-guide' in u] + ['/launch-monitors/foresight-sports-launch-monitors/', '/launch-monitors/skytrak-launch-monitors/', '/launch-monitors/uneekor-launch-monitors/']
    def title(u): return TITLE.get(u) if u in TITLE else (TM[u]['h1'] if u in TM else u)
    rev_cards = ''
    for u in reviews:
        p = by_review.get(u)
        d = f'{p["tech"]}. {p["inout"]}.' if p else 'Review in progress'
        price = money(p['seen'] or p['list']) if p else ''
        rev_cards += card(u, title(u), d, price)
    list_desc = {
        '/launch-monitors/best-golf-launch-monitors/': 'Twelve picks ranked by job',
        '/launch-monitors/best-portable-launch-monitors/': 'Units you can take to the range',
        '/launch-monitors/best-budget-launch-monitors/': 'Real data for less',
        '/launch-monitors/best-launch-monitors-under-1000/': 'Four picks, room math, 3-year cost',
        '/launch-monitors/best-launch-monitors-under-500/': 'The cheapest useful options',
        '/launch-monitors/best-outdoor-launch-monitors/': 'Driving range and backyard',
        '/launch-monitors/best-overhead-launch-monitors/': 'Ceiling-mounted units for sim rooms',
    }
    list_cards = ''.join(card(u, title(u), list_desc.get(u, '')) for u in lists)
    vs_cards = ''.join(card(u, title(u), 'Head-to-head') for u in versus)
    setup_cards = ''.join(card(u, title(u), 'Brand lineup' if u.endswith('-launch-monitors/') else 'Step-by-step setup') for u in setup)
    learn = [('/guides/what-is-a-launch-monitor/', 'What is a launch monitor?', 'How they measure, in plain terms'),
             ('/guides/radar-vs-camera-launch-monitors/', 'Radar vs camera', 'Which tracking suits your room'),
             ('/guides/launch-monitor-accuracy/', 'Launch monitor accuracy', 'Why setup changes your numbers'),
             ('/guides/launch-monitor-subscription-costs/', 'Subscription costs', 'Every plan, year by year'),
             ('/guides/trackman-numbers-explained/', 'Launch monitor numbers explained', 'Spin, launch, smash and more'),
             ('/guides/golf-simulator-ceiling-height/', 'Ceiling height', 'How much headroom you need')]
    learn_cards = ''.join(card(u, t, d) for u, t, d in learn)

    hero_side = """<div class="quick rv"><h2>Start here</h2><ul>
<li><span class="tag">Not sure</span><span><a href="/launch-monitors/best-golf-launch-monitors/"><b>Best golf launch monitors</b></a>: twelve picks by job</span></li>
<li><span class="tag">Under $1,000</span><span><a href="/launch-monitors/best-launch-monitors-under-1000/"><b>Four budget picks</b></a> with room math</span></li>
<li><span class="tag">Short room</span><span><a href="#rooms"><b>Pick by room</b></a>: radar, camera or overhead</span></li></ul></div>"""
    body = f"""
{disclosure()}
<p>A launch monitor is the sensor at the heart of any home golf simulator. It reads club and ball at impact and works out the shot. Below you will find every launch monitor we cover, sorted by price and by how it fits your room, plus the guides that explain the numbers.</p>

<h2 id="prices">From $200 to $14,000</h2>
<div class="ladder rv">{rows}<div class="ladder-key">{key}<span>Bar length on a log scale. List price, or lowest price seen where no list price is published.</span></div></div>

<h2 id="rooms">Pick by room</h2>
<div class="cards">
<div class="card rv" style="background:var(--flight-soft);box-shadow:none"><b>Short room (under ≈ 14 ft)</b><span>Choose a camera that sits beside the ball or an overhead unit. Radar behind you needs flight distance.</span><span>Try: Square Golf, SkyTrak ST MAX, Foresight GC3</span></div>
<div class="card rv" style="background:var(--radar-soft);box-shadow:none"><b>Range and backyard</b><span>Radar and radar-plus-camera units read full ball flight outdoors and are easy to carry.</span><span>Try: Garmin R10, Rapsodo MLM2PRO, Full Swing KIT</span></div>
<div class="card rv" style="background:var(--turf-soft);box-shadow:none"><b>Dedicated sim room</b><span>Ceiling units keep the floor clear and suit left- and right-handed players.</span><span>Try: Uneekor EYE XO2, Trackman iO</span></div>
</div>
<p>Check headroom before anything else with our {L('/guides/golf-simulator-ceiling-height/', 'ceiling height guide')}.</p>

<h2 id="guides">Buying guides</h2>
<div class="cards">{list_cards}</div>

<h2 id="reviews">Reviews</h2>
<p>Each review covers specs, space, software fees and what owners report. Prices are the lowest we saw when last checked.</p>
<div class="cards">{rev_cards}</div>

<h2 id="versus">Head-to-heads</h2>
<div class="cards">{vs_cards}</div>

<h2 id="setup">Brand and setup guides</h2>
<div class="cards">{setup_cards}</div>

<h2 id="learn">Learn the numbers</h2>
<div class="cards">{learn_cards}</div>

<h2 id="method">How we cover launch monitors</h2>
{how_block('We build each page from maker specs and manuals, independent reviews, US retailer prices and owner reports on forums and retail sites. We do not run hands-on tests, and we say so on every page. Prices are re-checked when a page is updated. Read more about <a href="/how-we-research/">how we research</a>.')}
"""
    faq = [
        ('What does a golf launch monitor do?', 'It measures the club and ball around impact, such as ball speed, launch angle and spin, and calculates carry, total distance and direction. Paired with software, it becomes a golf simulator.'),
        ('How much does a good launch monitor cost?', 'Useful models start around $200 for basic numbers. Simulator-ready units start near $600, camera units that fit short rooms start at $699.99, and premium overhead units pass $10,000.'),
        ('Do I need a launch monitor for a golf simulator?', 'Yes. The launch monitor supplies the shot data; the screen, projector and software show it. See what a golf simulator includes in our guide.'),
    ]
    tail = sources(src_items(['stmax_sig', 'mlm_pb', 'sq_sig', 'r10_target', 'lm1_golfcom', 'mevo_pb', 'blp_mgs', 'gc3_bb', 'r50_gm', 'kit_troon', 'xo2_uneekor', 'io_gg']))
    desc = 'Golf launch monitors compared: every review and buying guide, sorted by price and room size, from $200 radar units to $14,000 ceiling-mounted systems.'
    return 'launch-monitors.html', page(
        url=URL, title='Golf Launch Monitors: Reviews and Buying Guides', description=desc,
        h1='Golf Launch Monitors', lede='Every launch monitor we cover, sorted by price and by the room it needs, with reviews, head-to-heads and the guides that explain the numbers.',
        crumbs=[('Home', '/'), ('Launch monitors', URL)], hero_side=hero_side, body=body, tail=tail, faq=faq, author=False,
        schema_extra=[{"@type": "CollectionPage", "name": "Golf Launch Monitors", "url": "https://www.homesimhq.com" + URL, "description": desc}],
        toc=[('prices', 'By price'), ('rooms', 'By room'), ('guides', 'Buying guides'), ('reviews', 'Reviews'), ('versus', 'Head-to-heads'), ('setup', 'Setup guides'), ('learn', 'Learn'), ('faq', 'Questions')],
        extra_css='.soon,.soon-tag{color:var(--ink-muted)}.soon-tag{font-size:12px;font-weight:600;margin-top:auto}.prose .card b{font-size:20px}',
        related='')
