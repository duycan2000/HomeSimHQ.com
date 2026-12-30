import os
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
"""Generic hubs (except /launch-monitors/, which has its own page) and trust pages."""
import csv, json
from helpers import *
from hub_intros import *

TM = {r['url']: r for r in csv.DictReader(open(os.path.join(DATA, 'golf-topical-map.csv')))}
LINKS = json.load(open(os.path.join(DATA, 'links.json')))
TYPE_LABEL = {'pillar': 'Main buying guide', 'best-list': 'Buying guide', 'review': 'Review', 'comparison': 'Head-to-head', 'guide': 'Guide'}

def card(u):
    r = TM[u]
    h1 = r['h1']
    title, _, sub = h1.partition(': ')
    desc = sub or TYPE_LABEL.get(r['page_type'], '')
    return f'<a class="card rv" href="{u}"><b>{title}</b><span>{desc}</span></a>'

def group(title, gid, urls, intro=''):
    urls = [u for u in urls if u in TM]
    if not urls:
        return ''
    p = f'<p>{intro}</p>' if intro else ''
    return f'<h2 id="{gid}">{title}</h2>{p}<div class="cards">{"".join(card(u) for u in urls)}</div>'

def hub(url, title, desc, h1, lede, groups, quick, faq, intro='', intro_toc=None):
    body = disclosure() + intro + ''.join(group(*g) for g in groups) + '<h2 id="method">How we research</h2>' + how_block(
        'Every page is built from maker specs and manuals, independent reviews, US retailer prices and owner reports. We do not run hands-on tests, and each page says what its sources are. Read more about <a href="/how-we-research/">how we research</a>.')
    toc = (intro_toc or []) + [(g[1], g[0]) for g in groups if any(u in TM for u in g[2])] + ([('faq', 'Questions')] if faq else [])
    hero_side = '<div class="quick rv"><h2>Start here</h2><ul>' + ''.join(
        f'<li><span class="tag">{t}</span><span><a href="{u}"><b>{n}</b></a></span></li>' for t, n, u in quick) + '</ul></div>'
    return page(url=url, title=title, description=desc, h1=h1, lede=lede, crumbs=[('Home', '/'), (h1, url)], hero_side=hero_side,
                body=body, faq=faq, author=False, toc=toc,
                schema_extra=[{"@type": "CollectionPage", "name": h1, "url": "https://www.homesimhq.com" + url, "description": desc}])

def kids(hub_url, ptype=None, contains=None):
    out = []
    for u in LINKS[hub_url]['out']:
        if u not in TM or u == hub_url:
            continue
        if ptype and TM[u]['page_type'] not in ptype:
            continue
        if contains and not any(c in u for c in contains):
            continue
        out.append(u)
    return out

def build_hubs():
    pages = []
    GS = '/golf-simulators/'
    pages.append(('golf-simulators.html', hub(
        GS, 'Golf Simulators: Home Setups, Reviews and Buying Guides',
        'Home golf simulators compared by room, budget and setup: buying guides, reviews and planning help for garages, basements, spare rooms and backyards.',
        'Golf Simulators', 'Complete home setups and the planning that goes with them: what fits your room, what it costs, and which packages are worth a look.',
        [('Buying guides', 'guides', kids(GS, ['pillar', 'best-list'])),
         ('Reviews', 'reviews', kids(GS, ['review'])),
         ('Plan your build', 'plan', ['/guides/what-is-a-golf-simulator/', '/guides/golf-simulator-cost/', '/guides/golf-simulator-room-size/', '/guides/golf-simulator-ceiling-height/',
                                      '/guides/garage-golf-simulator-setup/', '/guides/golf-simulator-shed/', '/guides/diy-golf-simulator/', '/guides/golf-simulator-room-ideas/'],
          'Check the room before you shop. Depth, width and ceiling height decide which setups work.'),
         ('The launch monitor at the heart of it', 'lm', ['/launch-monitors/best-golf-launch-monitors/', '/launch-monitors/best-launch-monitors-under-1000/'])],
        [('Not sure', 'Best home golf simulators', '/golf-simulators/best-home-golf-simulators/'),
         ('Budget', 'Budget golf simulators', '/golf-simulators/best-budget-golf-simulators/'),
         ('Room check', 'Ceiling height guide', '/guides/golf-simulator-ceiling-height/')],
        [*FAQ_GS_EXTRA, ('What makes up a home golf simulator?', 'A launch monitor to measure each shot, software to show it, a screen or net to hit into, a hitting mat and, for a full setup, a projector and enclosure.'),
         ('How high does the ceiling need to be?', 'Most makers and dealers put the workable minimum at 9 ft and recommend 10 ft for a full driver swing. Taller golfers need more.')], GS_INTRO, GS_TOC)))
    SR = '/simulator-room/'
    pages.append(('simulator-room.html', hub(
        SR, 'Golf Simulator Screens, Projectors, Mats and Software',
        'Golf simulator components compared: projectors, impact screens, hitting mats, enclosures and simulator software, with reviews and setup guides for home bays.',
        'Simulator Room Components', 'Everything around the launch monitor: the screen you hit into, the projector, the mat under your feet and the software you play.',
        [('Hardware buying guides', 'hardware', kids(SR, ['best-list'], ['mats', 'projectors', 'screens', 'enclosures'])),
         ('Projector reviews', 'projectors', kids(SR, ['review'], ['appotronics', 'benq'])),
         ('Software', 'software', kids(SR, ['best-list', 'review', 'comparison', 'guide'], ['software', 'gspro', 'awesome', 'e6'])),
         ('Setup guides', 'setup', ['/guides/golf-simulator-projector-placement/', '/guides/golf-simulator-pc-requirements/', '/guides/golf-simulator-lighting/', '/guides/diy-golf-simulator-screen/', '/guides/golf-simulator-with-tv/'])],
        [('Projector', 'Best golf simulator projectors', '/simulator-room/best-golf-simulator-projectors/'),
         ('Mat', 'Best golf hitting mats', '/simulator-room/best-golf-hitting-mats/'),
         ('Software', 'Best golf simulator software', '/simulator-room/best-golf-simulator-software/')], FAQ_SR, SR_INTRO, SR_TOC)))
    PR = '/practice/'
    pages.append(('practice.html', hub(
        PR, 'Home Golf Practice Gear: Nets and Putting Mats',
        'Practice golf at home without a full simulator: golf nets and putting mats compared, plus guides to setting up a backyard net and a simple home routine.',
        'Home Golf Practice Gear', 'You do not need a full simulator to practice at home. Start with a good net and a putting mat.',
        [('Buying guides', 'guides', kids(PR, ['best-list'])),
         ('Practice guides', 'how', ['/guides/how-to-practice-golf-at-home/', '/guides/diy-golf-net/', '/guides/putting-on-a-golf-simulator/']),
         ('Ready for more?', 'more', ['/simulator-room/best-golf-hitting-mats/', '/launch-monitors/best-budget-launch-monitors/'])],
        [('Net', 'Best golf nets', '/practice/best-golf-nets/'), ('Putting', 'Best putting mats', '/practice/best-putting-mats/')], FAQ_PR, PR_INTRO, PR_TOC)))
    GU = '/guides/'
    g = kids(GU)
    nums = [u for u in g if any(k in u for k in ['chart', 'smash', 'attack', 'club-path', 'numbers'])]
    room = [u for u in g if any(k in u for k in ['room', 'ceiling', 'garage', 'shed', 'diy', 'projector', 'lighting', 'tv'])]
    soft = [u for u in g if any(k in u for k in ['courses', 'pc-requirements', 'subscription'])]
    basics = [u for u in g if u not in nums + room + soft]
    pages.append(('guides.html', hub(
        GU, 'Golf Simulator and Launch Monitor Guides',
        'Plain-English guides to home golf simulators and launch monitors: room size, ceiling height, cost, setup, software and what every number on your screen means.',
        'Golf Simulator Guides', 'Plain answers on rooms, costs, software and the numbers your launch monitor shows, each built from maker data and published research.',
        [('Basics and buying', 'basics', basics), ('Room and setup', 'room', room), ('Software and fees', 'software', soft), ('Launch monitor numbers', 'numbers', nums)],
        [('Room', 'Ceiling height', '/guides/golf-simulator-ceiling-height/'), ('Cost', 'Golf simulator cost', '/guides/golf-simulator-cost/'),
         ('Basics', 'What is a launch monitor?', '/guides/what-is-a-launch-monitor/')], FAQ_GU, GU_INTRO, GU_TOC)))
    return pages

def trust(url, title, desc, h1, lede, body, toc=None):
    return page(url=url, title=title, description=desc, h1=h1, lede=lede, crumbs=[('Home', '/'), (h1, url)], body=body, author=False, toc=toc or [],
                schema_extra=[{"@type": "WebPage", "name": h1, "url": "https://www.homesimhq.com" + url}])

def build_trust():
    out = []
    out.append(('about.html', trust('/about/', 'About HomeSimHQ', 'HomeSimHQ helps US golfers choose a launch monitor or home golf simulator, using maker data, independent tests and owner reports. Here is who we are.',
        'About HomeSimHQ', 'We help golfers in the US choose a launch monitor or home simulator that fits their room, budget and goals.',
        f"""<h2 id="what">What we do</h2>
<p>Buying a launch monitor or building a simulator bay means weighing room size, fees, software and accuracy claims that rarely line up from one site to the next. HomeSimHQ puts that information side by side: how much space each unit needs, what you pay every year after buying, and what owners report once the box is open.</p>
<h2 id="how">How we work</h2>
<p>We research; we do not run a test lab. Each page is built from maker specs and manuals, independent reviews, US retailer prices and owner reports on forums and retail sites. We say this on every page, and we never describe a product as tested by us. The details are on <a href="/how-we-research/">how we research</a>.</p>
<h2 id="who">Who writes here</h2>
<p>Pages are written and checked by the HomeSimHQ editorial team. {V('add the named editor, background and photo before launch')}</p>
<h2 id="money">How we make money</h2>
<p>Some links on this site are affiliate links. If you buy through them, we may earn a commission at no extra cost to you. It never decides which products we include or how we rank them. See our <a href="/affiliate-disclosure/">affiliate disclosure</a>.</p>
<h2 id="contact">Get in touch</h2>
<p>Spotted an error or an out-of-date price? <a href="/contact/">Contact us</a> and we will check it.</p>""",
        [('what', 'What we do'), ('how', 'How we work'), ('who', 'Who writes here'), ('money', 'How we make money'), ('contact', 'Get in touch')])))
    out.append(('how-we-research.html', trust('/how-we-research/', 'How We Research Launch Monitors and Simulators',
        'How HomeSimHQ researches golf launch monitors and simulators: the sources we trust, how we check prices and specs, and what we never claim on our pages.',
        'How We Research', 'We do not test hardware ourselves. Here is exactly where our information comes from and how we check it.',
        """<h2 id="sources">Where our information comes from</h2>
<p>We rank sources by how close they are to the product and how independent they are.</p>
<div class="tbl-wrap rv"><table><thead><tr><th scope="col">Source</th><th scope="col">What we use it for</th><th scope="col">Examples</th></tr></thead><tbody>
<tr><th scope="row">Makers</th><td>Specs, space requirements, what is in the box, subscription plans</td><td>Owner's manuals, product pages, support articles</td></tr>
<tr><th scope="row">Independent reviewers</th><td>Hands-on findings, accuracy comparisons</td><td>Golf publications and review sites that test equipment</td></tr>
<tr><th scope="row">Owners</th><td>Long-term problems, setup quirks, support experiences</td><td>Forums, Reddit, verified retailer reviews</td></tr>
<tr><th scope="row">Retailers</th><td>Current prices, bundles, availability</td><td>US golf and simulator retailers</td></tr>
</tbody></table></div>
<h2 id="checks">How we check</h2>
<ul>
<li><strong>Accuracy claims need two sources.</strong> We do not repeat a maker's accuracy claim on its own; we look for an independent check.</li>
<li><strong>Prices carry a date.</strong> Every price on a page was checked on the date shown, at the retailer named.</li>
<li><strong>Owner reports are summarised, not invented.</strong> We describe patterns we can link to, and we do not quote made-up customers.</li>
<li><strong>Unclear facts are flagged.</strong> If sources disagree, such as two different subscription prices, we say so rather than picking one.</li>
</ul>
<h2 id="never">What we never do</h2>
<ul>
<li>Claim we tested a product we have not used.</li>
<li>Let a commission rate decide a ranking.</li>
<li>Copy another site's text, or use product photos we do not have the right to use.</li>
</ul>
<h2 id="updates">Updates and corrections</h2>
<p>We re-check prices and plans when a page is updated, and every page shows its last update date. If you find an error, <a href="/contact/">tell us</a> and we will correct it.</p>""",
        [('sources', 'Our sources'), ('checks', 'How we check'), ('never', 'What we never do'), ('updates', 'Updates')])))
    out.append(('affiliate-disclosure.html', trust('/affiliate-disclosure/', 'Affiliate Disclosure | HomeSimHQ',
        'HomeSimHQ is reader-supported. Learn how affiliate links on our pages work, how we earn commissions, and why they never decide which products we recommend.',
        'Affiliate Disclosure', 'HomeSimHQ is reader-supported. Here is how affiliate links work on this site.',
        """<h2 id="links">How affiliate links work</h2>
<p>Some links on HomeSimHQ go to retailers or brands through affiliate programs. If you click one and buy something, we may earn a commission. The price you pay does not change.</p>
<p>Buy buttons and product links that can earn us money carry <code>rel="sponsored"</code>, and every page with them shows a short disclosure near the top.</p>
<h2 id="rankings">What commissions do not change</h2>
<p>Commissions do not decide which products we include, how we rank them or what we say about them. We include products we would not earn from when they are the right answer for a reader, and we say when a popular product falls short.</p>
<h2 id="amazon">Amazon</h2>
<p>If we join the Amazon Associates program, this section will carry Amazon's required statement. As an Amazon Associate, a site earns from qualifying purchases.</p>
<h2 id="questions">Questions</h2>
<p><a href="/contact/">Contact us</a> with any question about how we make money.</p>""",
        [('links', 'How links work'), ('rankings', 'What does not change'), ('questions', 'Questions')])))
    out.append(('privacy-policy.html', trust('/privacy-policy/', 'Privacy Policy | HomeSimHQ',
        'The HomeSimHQ privacy policy: what data our static website handles, how hosting, fonts and affiliate links work, and how to contact us about your privacy.',
        'Privacy Policy', 'HomeSimHQ is a static website. We do not run user accounts and we do not sell personal data.',
        f"""<p class="small">Last updated December 22, 2026. {V('review with your own legal advice before launch; update when analytics or a newsletter is added')}</p>
<h2 id="collect">What we collect</h2>
<p>We do not ask you to create an account or fill in forms. Our hosting provider, Cloudflare, processes technical data such as IP addresses to deliver and protect the site.</p>
<h2 id="third">Third parties</h2>
<ul>
<li><strong>Fonts:</strong> pages load fonts from Google Fonts, which receives your IP address when the font files are requested.</li>
<li><strong>Affiliate links:</strong> when you click a link to a retailer, that retailer may set cookies to credit the referral. Their privacy policies apply on their sites.</li>
<li><strong>Analytics:</strong> we do not run analytics at the moment. If we add them, this page will say which service and what it collects.</li>
</ul>
<h2 id="rights">Your choices</h2>
<p>You can block cookies in your browser. To ask about your data, <a href="/contact/">contact us</a>.</p>""",
        [('collect', 'What we collect'), ('third', 'Third parties'), ('rights', 'Your choices')])))
    out.append(('contact.html', trust('/contact/', 'Contact HomeSimHQ',
        'Contact HomeSimHQ to report an error, an out-of-date price or a question about a launch monitor or golf simulator page. We read every message we receive.',
        'Contact', 'Found an error, an old price or a question we have not answered? Send us a note.',
        f"""<h2 id="email">Email</h2>
<p><a href="mailto:hello@homesimhq.com">hello@homesimhq.com</a> {V('create this mailbox or replace the address')}</p>
<p>Please include the page address and what you think needs fixing. We check corrections against our sources and update the page when they hold up.</p>
<h2 id="note">Please note</h2>
<p>We are a research site, not a retailer. For orders, returns or warranty claims, contact the store or maker you bought from.</p>""")))
    out.append(('editorial-policy.html', trust('/editorial-policy/', 'Editorial Policy | HomeSimHQ',
        'How HomeSimHQ picks products, checks facts, keeps prices current, handles affiliate money and separates editorial choices from commercial ones.',
        'Editorial Policy', 'The rules every HomeSimHQ page follows, from how products get picked to how we fix mistakes.',
        """<h2 id="independence">Independence</h2>
<p>Editors choose every product on our own. Brands cannot pay to be included, ranked higher or reviewed more kindly. We earn commissions when readers buy through some links, but commission rates never decide a pick, and we recommend products we earn nothing from when they are the better choice.</p>
<h2 id="research">How a page gets made</h2>
<ul>
<li>We start from the maker's specs, manuals and published tolerances.</li>
<li>We read independent tests from outlets that compare products against tour-grade launch monitors, and note who ran the test.</li>
<li>We read owner reports on retailer sites and golf forums, and quote patterns rather than single angry or glowing reviews.</li>
<li>We check US prices at retailers on the day we update a page, and say where and when we saw them.</li>
</ul>
<p>We do not run a test lab. We never write that we tested a product unless we did, and every review says how it was researched.</p>
<h2 id="sources">Sources</h2>
<p>Every buying guide and review links at least three outside sources, including at least one that is not the maker. Numbers we could not confirm are left out or marked as unconfirmed rather than guessed.</p>
<h2 id="updates">Updates</h2>
<p>Prices, plans and software change often in this category. Each page shows the date it was last updated. We recheck prices and subscription terms on buying guides and reviews at least every three months, and sooner when a product or plan changes.</p>
<h2 id="ai">Use of AI tools</h2>
<p>We use software, including AI tools, to help gather sources, check figures and draft text. A human editor decides what is published and is responsible for its accuracy.</p>
<h2 id="corrections">Corrections</h2>
<p>If we get something wrong, we fix it and note the change at the bottom of the page with the date. Spot an error? Tell us through our <a href="/contact/">contact page</a>. More on <a href="/corrections-policy/">how we handle corrections</a>.</p>""",
        toc=[('independence', 'Independence'), ('research', 'How a page gets made'), ('sources', 'Sources'), ('updates', 'Updates'), ('ai', 'Use of AI tools'), ('corrections', 'Corrections')])))
    out.append(('corrections-policy.html', trust('/corrections-policy/', 'Corrections Policy | HomeSimHQ',
        'How HomeSimHQ handles errors: how to report one, how fast we respond, how corrections are labeled on the page, and what counts as a correction.',
        'Corrections Policy', 'When we get something wrong, we fix it in the open.',
        """<h2 id="report">How to report an error</h2>
<p>Use our <a href="/contact/">contact page</a> and include the page address, what is wrong and, if you can, a source. Makers and retailers can use the same route to flag outdated specs or prices.</p>
<h2 id="process">What happens next</h2>
<ul>
<li>We aim to review every report within three business days.</li>
<li>If the report is right, we correct the page and update its date.</li>
<li>Factual corrections, such as a wrong price, spec or plan term, get a short note at the end of the page saying what changed and when.</li>
<li>Routine updates, such as a new sale price, are covered by the updated date and do not get a separate note.</li>
</ul>
<h2 id="not">What we will not change</h2>
<p>We do not change a recommendation because a brand asks us to. We will change it when new evidence, such as a fresh independent test or a plan change, alters the picture.</p>
<p>See also our <a href="/editorial-policy/">editorial policy</a> and <a href="/how-we-research/">how we research</a>.</p>""",
        toc=[('report', 'Report an error'), ('process', 'What happens next'), ('not', 'What we will not change')])))
    return out
