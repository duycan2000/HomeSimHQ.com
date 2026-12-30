from helpers import *

URL = '/simulator-room/best-golf-hitting-mats/'
SRC.update({
    'm_softy47': ('Shop Indoor Golf: SIGPRO Softy 4 x 7 golf mat', 'https://shopindoorgolf.com/products/sigpro-4-x-7-golf-mat'),
    'm_sig_coll': ('Shop Indoor Golf: golf mats collection (Softy 4 x 10 price, best sellers)', 'https://shopindoorgolf.com/collections/golf-mats'),
    'm_softy_strip': ('Shop Indoor Golf: SIGPRO Softy hitting strip specs', 'https://shopindoorgolf.com/products/sigpro-softy-hitting-strip'),
    'm_softy_lite': ('Shop Indoor Golf: SIGPRO Softy LITE 4 x 7 specs', 'https://shopindoorgolf.com/products/sigpro-softy-lite-4-x-7-golf-mat'),
    'm_softy_lite_pga': ('PGA Tour Superstore: SIGPRO Softy LITE price', 'https://www.pgatoursuperstore.com/sigpro-softy-lite-golf-hitting-mat/2000000066669.html'),
    'm_mgs_softy': ('MyGolfSpy: SIGPRO Softy hitting mat review', 'https://mygolfspy.com/we-tried-it/sigpro-softy-golf-hitting-mat-review/'),
    'm_b80': ('Breaking Eighty: best golf hitting mats', 'https://breakingeighty.com/golf-hitting-mats'),
    'm_carl_sys': ("Carl's Place: HotShot golf mat systems and prices", 'https://shop.carlofet.com/golf-hitting-mats'),
    'm_carl_scheels': ("Scheels: Carl's Place HotShot golf mat system (5 x 8 gel price)", 'https://www.scheels.com/p/43400002094'),
    'm_igo': ('Indoor Golf Outlet: best golf hitting mats (HotShot sizes, real tee)', 'https://indoorgolfoutlet.com/blogs/main/best-golf-hitting-mats'),
    'm_carl_blog': ("Carl's Place: best golf hitting mats for simulators (ratings)", 'https://www.carlofet.com/blog/best-golf-hitting-mats'),
    'm_geeks': ('Golfer Geeks: best golf mats', 'https://golfergeeks.com/best-golf-mats/'),
    'm_ts': ('Shop Indoor Golf: TrueStrike Single golf mat', 'https://shopindoorgolf.com/products/truestrike-single-golf-mat'),
    'm_heavy': ('Heavy: best golf hitting mats (TrueStrike price)', 'https://heavy.com/?p=2675715'),
    'm_fb47': ('Shop Indoor Golf: Fiberbuilt Grass Series Studio 7 x 4', 'https://shopindoorgolf.com/products/fiberbuilt-4-x-7-single-sided-studio-golf-mat'),
    'm_fb_ros': ('Rain or Shine Golf: Fiberbuilt Launch Monitor Studio 4 x 7', 'https://rainorshinegolf.com/products/fiberbuilt-launch-monitor-studio-golf-mat-4-x-7-single-sided'),
    'm_fb_austad': ("Austad's: Fiberbuilt Studio 7 x 4 (finished dimensions)", 'https://austads.com/products/fiberbuilt-grass-series-studio-golf-mat-single-hitting-7x4'),
    'm_fb_owner': ('Shopper Approved: Fiberbuilt Studio 7 x 4 owner reviews', 'https://www.shopperapproved.com/reviews/fiberbuiltgolf.com/product/7%27+x+4%27+Studio+Golf+Mat+-+Single+Hitting/70779440'),
    'm_carl_carl': ("Carl's Place: Fiberbuilt Grass Series studio mat (300,000 shots)", 'https://shop.carlofet.com/fiberbuilt-grass-series-studio-golf-mat'),
    'm_hotshot_dims': ('Home and Heat: Carl\'s HotShot dimensions and thickness', 'https://www.homeandheat.com/products/carls-place-hotshot-golf-mat-systems'),
    'm_fd': ('Shop Indoor Golf: Fiberbuilt Flight Deck golf mat', 'https://shopindoorgolf.com/products/fiberbuilt-flight-deck-golf-mat'),
    'm_fb_guide': ('Shop Indoor Golf: Fiberbuilt buyers guide', 'https://shopindoorgolf.com/pages/fiberbuilt-buyers-guide'),
})

def build():
    picks = ''.join([
        gcard(1, 'sigpro-softy', 'Best golf hitting mat overall', 'SIGPRO Softy 4 x 7', '$999.99',
              ['4 ft x 7 ft', '2 3/8 in thick', 'Real tee', 'Replaceable 28 x 12 in strip'],
              'The softest of the popular simulator mats, built so you can hit down on the ball without jarring your wrists or elbows. Shop Indoor Golf, which makes it, says the 4 x 10 was its best-selling mat of 2026, and Breaking Eighty picks it as the best indoor-only mat.',
              ['Joint comfort is your top priority', 'You want a real tee in the mat', 'Your setup stays indoors'],
              ['Your ceiling is tight (MyGolfSpy flags the 2 3/8 in height)', 'You want an outdoor mat'],
              'Want room for your feet on both sides? The 4 x 10 was $899.99 on sale against $1,199.99. Spare strips were $186.99.',
              'sigpro-softy', 'puck', 'orange', where='Shop Indoor Golf'),
        gcard(2, 'fiberbuilt', 'Most turf-like feel', 'Fiberbuilt Grass Series Studio 7 x 4', '$1,199–$1,249',
              ['7 ft x 4 ft', 'About 2 in thick', 'Grass panel + stance turf', 'Spacer for a launch monitor'],
              'Breaking Eighty\'s pick for most people: Fiberbuilt\'s fiber turf lets the club enter the surface like real grass, so a slightly heavy shot is not hidden the way it is on stiff nylon. It is the premium choice for golfers who care about honest feedback.',
              ['You want feedback close to a fairway', 'You are building a premium bay'],
              ['You want the cheapest full-size mat', 'You putt with a SkyTrak (one owner reported misreads after switching to this mat)'],
              'The single-hitting mat pairs a 4 x 4 stance mat with a 1 x 4 grass panel and a 2 x 4 spacer for a launch monitor or ball tray. Fiberbuilt rates its grass for 300,000 shots. Try the surface first with the Flight Deck below.', 'fiberbuilt-studio', 'puck', 'green', was='List $1,349', where='Rain or Shine Golf, Shop Indoor Golf'),
        gcard(3, 'carls-hotshot', 'Best value for DIY simulators', "Carl's Place HotShot mat system", 'from $534.95',
              ['4 x 5 up to 6 x 10 ft', '1.75 in thick', 'Standard or gel divot strip', 'Replaceable strips from $79.95'],
              "A modular system from the company behind the popular DIY enclosure kits. You choose the size and the hitting strip; the gel divot strip is the softer option. Golfer Geeks named it its editor's pick.",
              ['You are building a Carl\'s DIY bay', 'You want to pick size and strip yourself'],
              ['You want a real tee with the gel strip (only the standard insert takes one)', 'You want everything in one box'],
              'The 5 x 8 with gel strip was $965.90 at Scheels.', 'carls-hotshot', 'puck', 'blue', where="Carl's Place"),
        gcard(4, 'truestrike', 'Best for indoor and outdoor', 'TrueStrike Single golf mat', '$1,127',
              ['77 x 52 in', '2 3/8 in high, 112 lb', 'Gel strike section', '40-ball tray + real-tee holder'],
              'TrueStrike\'s gel section lets the club move through the strike zone, which many golfers find easier on the joints than firm turf. Shop Indoor Golf has listed it as its best outdoor mat.',
              ['You want one mat for the garage and the patio', 'You like a gel feel'],
              ['Your ceiling is tight (it is as tall as the Softy)', 'You want a lighter mat to move around'],
              '', 'truestrike-single', 'puck', 'mist', where='Shop Indoor Golf'),
        gcard(5, 'softy-lite', 'Best for low ceilings', 'SIGPRO Softy LITE 4 x 7', '$799.99–$839.99',
              ['4 ft x 7 ft', '1 1/4 in thick', 'Replaceable strip', 'Indoor only'],
              'Half the thickness of the original Softy. In a 9 ft room, an inch of mat height matters, and the LITE gives some of it back while keeping the replaceable strip.',
              ['Your ceiling is close to 9 ft', 'You want a lighter mat that stores easily'],
              ['You want a real tee (the LITE strip cannot take one)'],
              '', 'sigpro-softy-lite', 'puck', 'orange', where='Shop Indoor Golf, PGA Tour Superstore'),
        gcard(6, 'flight-deck', 'Best budget and portable', 'Fiberbuilt Flight Deck', '$99.99',
              ['21.25 x 13.5 in oval', '1 in Fiberbuilt turf', 'Adjustable tee', '300,000-shot guarantee'],
              'A small oval of the same Fiberbuilt grass turf used in its big mats. Use it on its own in front of a net, on a backyard lawn or on top of other turf. It is the cheapest way to try a premium surface.',
              ['You want a premium surface for under $100', 'You practice outdoors on grass'],
              ['You need a stance area under both feet', 'You are building a full simulator bay'],
              '', 'fiberbuilt-flight-deck', 'puck', 'green', was='Was $109.99', where='Shop Indoor Golf'),
    ])
    hero_side = """<div class="quick rv"><h2>Top picks</h2><ul>
<li><span class="tag">Overall</span><span><a href="#sigpro-softy"><b>SIGPRO Softy 4 x 7</b></a>, $999.99</span></li>
<li><span class="tag">Turf feel</span><span><a href="#fiberbuilt"><b>Fiberbuilt Studio</b></a>, $1,199</span></li>
<li><span class="tag">DIY value</span><span><a href="#carls-hotshot"><b>Carl's HotShot</b></a>, from $534.95</span></li>
<li><span class="tag">Budget</span><span><a href="#flight-deck"><b>Fiberbuilt Flight Deck</b></a>, $99.99</span></li></ul></div>"""
    body = f"""
{disclosure()}
<p>The best golf hitting mats let you hit down on the ball the way you would on grass, without sending a jolt through your wrists and elbows. For a home simulator that usually means the SIGPRO Softy, a Fiberbuilt mat or a Carl's HotShot. A cheap, stiff mat is the one part of a simulator that can actually hurt you, so it is worth spending here.</p>
{{IMG1}}

<h2 id="compare">The best golf hitting mats compared</h2>
{table(['Mat', 'Price seen', 'Size', 'Thickness', 'Real tee', 'Surface', 'Use'], [
    ['<a href="#sigpro-softy">SIGPRO Softy</a>', '<span class="num">$999.99</span>', '4 x 7 ft', '2 3/8 in', '<span class="yes">Yes</span>', 'Soft foam strip', 'Indoor'],
    ['<a href="#fiberbuilt">Fiberbuilt Studio</a>', '<span class="num">$1,199</span>', '7 x 4 ft', '≈ 2 in', '<span class="yes">Yes</span>', 'Fiber grass turf', 'Indoor / outdoor'],
    ['<a href="#carls-hotshot">Carl\'s HotShot</a>', '<span class="num">from $534.95</span>', '4 x 5 to 6 x 10 ft', '1.75 in', 'Standard strip only', 'Turf or gel strip', 'Indoor'],
    ['<a href="#truestrike">TrueStrike Single</a>', '<span class="num">$1,127</span>', '77 x 52 in', '2 3/8 in', 'Tee holder', 'Gel strike section', 'Indoor / outdoor'],
    ['<a href="#softy-lite">Softy LITE</a>', '<span class="num">$799.99</span>', '4 x 7 ft', '1 1/4 in', '<span class="no">No</span>', 'Putting-turf top', 'Indoor'],
    ['<a href="#flight-deck">Flight Deck</a>', '<span class="num">$99.99</span>', '21 x 13.5 in', '1 in', 'Adjustable tee', 'Fiber grass turf', 'Anywhere'],
], 'Prices seen at Shop Indoor Golf, Rain or Shine Golf, Carl\'s Place and PGA Tour Superstore, December 2026.')}

<h2 id="picks">The best golf hitting mats</h2>
<ol class="picklist">{picks}</ol>

<h2 id="choose">How to choose a golf hitting mat</h2>
<h3>Comfort first</h3>
<p>A mat that will not give forces your club to bounce instead of entering the turf. Over hundreds of swings that is where sore elbows come from. Soft strips (SIGPRO Softy), gel sections (TrueStrike, HotShot gel) and fiber turf (Fiberbuilt) all let the club move through the hitting zone.</p>
<h3>Thickness eats ceiling height</h3>
<p>A 2 3/8 in mat lifts you more than two inches closer to the ceiling. If your room is near 9 ft, a thinner mat such as the Softy LITE can make the difference. Run the numbers in our {L('/guides/golf-simulator-ceiling-height/', 'ceiling height guide')}, which adds mat thickness to the calculation.</p>
<h3>Size for your stance and your launch monitor</h3>
<p>A 4 x 7 ft mat fits most single-handed setups. Go 4 x 10 or 5 x 8 if left- and right-handed golfers share the bay. Camera launch monitors that sit beside the ball need floor space on the mat or next to it, so check the placement for yours in {L('/launch-monitors/best-golf-launch-monitors/', 'our launch monitor guide')}.</p>
<h3>Replaceable strips save money</h3>
<p>The hitting strip wears out first. Mats with replaceable strips (Softy, HotShot) let you swap that piece instead of the whole mat.</p>
<span class="hand-note">your elbows will thank you</span>

<h2 id="rest">Building out the rest of the bay</h2>
<p>The mat sits between the {L('/simulator-room/best-golf-impact-screens/', 'impact screen')} and the {L('/simulator-room/best-golf-simulator-projectors/', 'projector')}, inside an {L('/simulator-room/best-golf-simulator-enclosures/', 'enclosure')}. If you are still choosing the software to play, see {L('/simulator-room/best-golf-simulator-software/', 'the best golf simulator software')}. Practicing into a net instead? Our {L('/guides/how-to-practice-golf-at-home/', 'home practice guide')} and {L('/guides/diy-golf-net/', 'DIY net guide')} pair well with a smaller mat, and the {L('/guides/diy-golf-simulator/', 'DIY simulator guide')} covers a full build.</p>

<h2 id="method">How we chose the best golf hitting mats</h2>
{how_block('We compared specs and prices from Shop Indoor Golf, Carl\'s Place and Fiberbuilt, picks from Breaking Eighty and Golfer Geeks, MyGolfSpy\'s hands-on Softy review, Carl\'s Place\'s side-by-side ratings and owner reviews on retailer sites. We have not tested these mats ourselves. Prices were checked in December 2026.')}
"""
    faq = [
        ('What is the best golf hitting mat for a simulator?', 'Of the best golf hitting mats, the SIGPRO Softy is the most popular simulator mat for its soft, replaceable strip that takes a real tee. Fiberbuilt mats feel most like real turf, and Carl\'s HotShot is the value pick for DIY bays.'),
        ('Are golf hitting mats bad for your joints?', 'Stiff mats can be, because the club bounces instead of entering the turf. Soft strips, gel sections and fiber turf reduce the jolt, which is why they cost more.'),
        ('What size golf mat do I need?', '4 x 7 ft suits most single golfers. Choose 4 x 10 or 5 x 8 ft if left- and right-handed players share the setup or your launch monitor sits on the mat.'),
        ('How thick should a golf mat be?', 'Most simulator mats are 1 to 2 1/2 in thick. Thicker mats feel softer but raise you toward the ceiling, which matters in rooms near 9 ft.'),
        ('Can you use a real tee on a golf mat?', 'On some. The SIGPRO Softy and Carl\'s standard HotShot strip take a real tee; the Softy LITE and HotShot gel strip do not.'),
    ]
    tail = sources(src_items(['m_softy47', 'm_sig_coll', 'm_softy_strip', 'm_softy_lite', 'm_softy_lite_pga', 'm_mgs_softy', 'm_b80', 'm_carl_sys', 'm_carl_scheels', 'm_igo', 'm_carl_blog', 'm_geeks', 'm_ts', 'm_fb47', 'm_fb_ros', 'm_fb_austad', 'm_fb_owner', 'm_carl_carl', 'm_hotshot_dims', 'm_fd', 'm_fb_guide']))
    rel = related([
        ('Best golf simulator projectors', 'The next piece of the bay', '/simulator-room/best-golf-simulator-projectors/'),
        ('Best golf nets', 'Practicing without a full simulator', '/practice/best-golf-nets/'),
        ('Best home golf simulators', 'Complete packages with mats included', '/golf-simulators/best-home-golf-simulators/'),
        ('Simulator room', 'Screens, projectors, mats and software', '/simulator-room/'),
    ])
    desc = 'The best golf hitting mats for home simulators in 2026: six mats compared on comfort, thickness, real-tee support and price, plus how to choose a golf mat.'
    return 'best-golf-hitting-mats.html', page(
        url=URL, title='Best Golf Hitting Mats 2026: 6 Picks for Simulators', description=desc,
        h1='Best Golf Hitting Mats', lede='Six golf hitting mats for simulators and home practice, compared on joint comfort, thickness, real-tee support and price.',
        crumbs=[('Home', '/'), ('Simulator room', '/simulator-room/'), ('Best golf hitting mats', URL)], hero_side=hero_side, body=body, tail=tail, faq=faq,
        schema_extra=[article_schema(URL, 'Best Golf Hitting Mats', desc)],
        toc=[('compare', 'Compared'), ('picks', 'The picks'), ('choose', 'How to choose'), ('rest', 'The rest of the bay'), ('method', 'How we chose'), ('faq', 'Questions'), ('sources', 'Sources')],
        related=rel)
