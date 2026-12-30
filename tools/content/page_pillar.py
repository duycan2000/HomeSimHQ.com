from helpers import *

URL = '/launch-monitors/best-golf-launch-monitors/'
KEYS = ['stmax', 'mlm2pro', 'square', 'r10', 'lm1', 'mevo2', 'blp', 'gc3', 'r50', 'kit', 'xo2', 'io']

def build():
    cost = [
        ('Square Golf', 699.99, 0, 'None'),
        ('Garmin R10', 599.99, 99.99, '$99.99/yr'),
        ('Rapsodo MLM2PRO', 699.99, 199.99, '$199.99/yr'),
        ('SkyTrak ST MAX (sale)', 1695, 299.99, 'Core $299.99/yr (course play)'),
        ('Trackman iO Home', 13995, None, 'Year 1 included, then $700/yr'),
    ]
    rows = ''
    for n, dev, fee, lab in cost:
        tot = dev + (2 * 700 if fee is None else 3 * fee)
        rows += f'<tr><th scope="row">{n}</th><td class="num">{money(dev)}</td><td>{lab}</td><td class="num">{money(round(tot, 2))}</td></tr>'

    picks = ''.join([
        pick_card(1, 'stmax', 'Best overall for a home simulator',
                  'Camera plus dual Doppler radar, no club stickers, and it sits beside the ball so a short room is fine. It also goes to the range. The catch is a yearly membership for course play.',
                  ['You want one unit for the garage and the range', 'Your room is short on depth', 'You can live with a yearly plan'],
                  ['You want no subscription at all', 'You need more than about 4 hours of battery'],
                  'SkyTrak has replaced the SkyTrak+ with the ST MAX and ST PRO. Course play starts at Core ($299.99 a year, Foresight courses); Essential ($129.99) covers practice tools only.'),
        pick_card(2, 'mlm2pro', 'Best under $1,000',
                  'Radar and two cameras with impact video for $699.99, and a lifetime Premium option so the fee stops at some point.',
                  ['You hit indoors and outdoors', 'You want swing video', 'You have about 15 ft of depth'],
                  ['Your room is short', 'You do not want marked balls for spin']),
        pick_card(3, 'square', 'Best for small rooms on a budget',
                  'The only camera unit under $1,000, according to PlayBetter. It sits beside the ball, plays GSPro and E6 Connect at no extra charge and has no subscription.',
                  ['Your room is shallow', 'You want putting in the sim', 'You dislike subscriptions'],
                  ['You want to use it outdoors', 'You want club head speed and smash factor']),
        pick_card(4, 'r10', 'Best under $500 (on sale)',
                  'Full club data from a tiny radar unit. Strongest at the range; indoors it needs flight distance.',
                  ['You practice at the range', 'You can find it near $400'],
                  ['Your room is under about 14 ft deep', 'You want official GSPro support']),
        pick_card(5, 'lm1', 'Best for just the numbers',
                  'Five numbers, a built-in screen and no fees for $199.99. No simulator play.',
                  ['You want carry and speed numbers only', 'You want zero setup'],
                  ['You want virtual golf', 'You need spin or launch data']),
        pick_card(6, 'mevo2', 'Best with no subscription',
                  'FlightScope pitches the Gen2 as its no-subscription model, and the Pro Package for extra club data is now a one-time add-on.',
                  ['You never want a yearly fee', 'You use it outdoors as much as indoors'],
                  ['Your room is short (radar sits behind you)'],
                  'FlightScope listed it at $1,149 on sale (regular $1,299) in December 2026, with 18 to 20 data points depending on the listing and 8 E6 Connect courses included. Rain or Shine Golf\'s spec puts it about 8 ft behind the ball with 8 ft of ball flight in front.'),
        pick_card(7, 'blp', 'Foresight camera tech for less',
                  'Built on the same camera platform as the Foresight GC3, with a lower up-front price and a yearly plan instead.',
                  ['You want camera accuracy beside the ball', 'You are fine with a yearly plan'],
                  ['You want to own everything outright'],
                  'Bushnell\'s own page lists Gold at $499 a year (GSPro access, $250 GSPro license extra); Golfer\'s Authority cites $599 under the September 2026 plan list, so check the tier price before buying. PlayBetter says it is now sold only in SimStudio packages.'),
        pick_card(8, 'gc3', 'Best premium portable camera',
                  'Three cameras, ball and club data, indoors and out. Seen at $3,999 against a $6,999.99 list price, bundled with a Bushnell rangefinder.',
                  ['You want camera data at the range and at home', 'You can wait for a sale'],
                  ['Fees matter: plans changed in Sep 2026'],
                  'Ball data works on the free tier; course play needs a paid Foresight+ tier every year (about $494 with a Course Pass).'),
        pick_card(9, 'r50', 'Best all-in-one with a built-in screen',
                  'Three cameras and a touchscreen simulator in the unit itself, so you can play without a PC.',
                  ['You want simulation without a PC', 'You want beside-the-ball placement'],
                  ['You need more than about 4 hours of battery', 'Budget is under $4,000']),
        pick_card(10, 'kit', 'Best premium radar for the range',
                  'Radar plus a video camera with 16 data points, developed with Tiger Woods. Seen at $3,999 against $4,999 list.',
                  ['You practice outdoors most of the time', 'You want premium radar for less than Trackman'],
                  ['Your indoor room is short']),
        pick_card(11, 'xo2', 'Best overhead for a dedicated room',
                  'Three infrared cameras in the ceiling, a 28 × 21 in hitting zone and 24 data points, so nothing sits on the floor.',
                  ['You are building a permanent sim room', 'Left- and right-handed players share it'],
                  ['You want to take it to the range', 'You do not want to run Ethernet to the ceiling']),
        pick_card(12, 'io', 'Best premium ceiling unit',
                  'Trackman\'s indoor unit mounts overhead and has no minimum distance in front of or behind the ball.',
                  ['Money is no object and you want Trackman software', 'Your room is short on depth'],
                  ['You want to use it outdoors', 'You want no yearly fee ($700 after year one)']),
    ])
    hero_side = f"""<div class="quick rv"><h2>Top picks</h2><ul>
<li><span class="tag">Overall</span><span><a href="#stmax"><b>SkyTrak ST MAX</b></a>, {money(P['stmax']['seen'])} on sale</span></li>
<li><span class="tag">Under $1,000</span><span><a href="#mlm2pro"><b>Rapsodo MLM2PRO</b></a>, {money(P['mlm2pro']['list'])}</span></li>
<li><span class="tag">Small room</span><span><a href="#square"><b>Square Golf</b></a>, {money(P['square']['list'])}</span></li>
<li><span class="tag">Premium</span><span><a href="#gc3"><b>Foresight GC3</b></a>, {money(P['gc3']['seen'])} seen</span></li></ul></div>"""
    body = f"""
{disclosure()}
<p>A launch monitor measures your club and ball at impact and works out where the shot would go. Prices run from $200 to over $13,000, and the right one depends on two things more than any spec: how deep your room is and whether you will also take it to the range. This guide ranks the twelve best golf launch monitors by the job each does best. If you are new to the category, start with {L('/guides/what-is-a-launch-monitor/', 'what a launch monitor is')}.</p>

<h2 id="compare">The best golf launch monitors at a glance</h2>
{compare_table(KEYS, 'The best golf launch monitors at the lowest price we saw on December 10, 2026; list price where no sale was found')}

<h2 id="picks">The best golf launch monitors, ranked</h2>
<ol class="picklist">{picks}</ol>

<h3>Other models we are covering</h3>
<p>These did not make the list yet because our research is still in progress: {L('/launch-monitors/blue-tees-rainmaker-review/', 'Blue Tees Rainmaker')}, {L('/launch-monitors/swing-caddie-sc4-review/', 'Voice Caddie SC4')}, {L('/launch-monitors/prgr-launch-monitor-review/', 'PRGR')}, {L('/launch-monitors/vtrack-launch-monitor-review/', 'vTrack')}, {L('/launch-monitors/protee-vx-review/', 'ProTee VX')} and the {L('/launch-monitors/flightscope-mevo-plus-review/', 'FlightScope Mevo+')}. Deeper dives on the numbers: {L('/guides/launch-monitor-accuracy/', 'accuracy')} and {L('/guides/trackman-numbers-explained/', 'what each number means')}.</p>

<h2 id="tech">Radar, camera or overhead?</h2>
<div class="tbl-wrap rv"><table><thead><tr><th scope="col">Type</th><th scope="col">Where it sits</th><th scope="col">Room depth</th><th scope="col">Outdoors</th><th scope="col">Examples</th></tr></thead><tbody>
<tr><th scope="row">Radar</th><td>Behind the ball</td><td>Needs flight distance; ≈ 14–16 ft for small units</td><td class="yes">Yes</td><td>Garmin R10, Full Swing KIT</td></tr>
<tr><th scope="row">Radar + camera</th><td>Behind or beside</td><td>Depends on placement</td><td class="yes">Yes</td><td>Rapsodo MLM2PRO, SkyTrak ST MAX</td></tr>
<tr><th scope="row">Camera (side)</th><td>Beside the ball</td><td>Room to swing</td><td>Most models</td><td>Square Golf (indoor only), Foresight GC3, Garmin R50</td></tr>
<tr><th scope="row">Overhead</th><td>Ceiling</td><td>Room to swing</td><td class="no">No</td><td>Uneekor EYE XO2, Trackman iO</td></tr>
</tbody></table></div>
<p>Weighing two premium systems? Our head-to-heads cover {L('/launch-monitors/skytrak-vs-trackman/', 'SkyTrak vs TrackMan')}, {L('/launch-monitors/foresight-gcquad-vs-trackman/', 'GCQuad vs TrackMan')}, {L('/launch-monitors/trackman-vs-uneekor/', 'TrackMan vs Uneekor')}, {L('/launch-monitors/full-swing-vs-trackman/', 'Full Swing vs TrackMan')}, {L('/launch-monitors/golfzon-vs-trackman/', 'Golfzon vs TrackMan')} and {L('/launch-monitors/trackman-4-vs-trackman-io/', 'TrackMan 4 vs iO')}.</p>
<p>The full trade-offs are in {L('/guides/radar-vs-camera-launch-monitors/', 'radar vs camera launch monitors')}. For ceiling-mounted units, see {L('/launch-monitors/best-overhead-launch-monitors/', 'the best overhead launch monitors')}.</p>

<h2 id="cost">The yearly fee changes the real price</h2>
<p>Many launch monitors need a plan for course play or full data. Three years in, the fee can add more than the device cost on budget units.</p>
<div class="tbl-wrap rv"><table><caption>Three-year cost of the best golf launch monitors: device plus the plan needed for course play</caption><thead><tr><th scope="col">Model</th><th scope="col">Device</th><th scope="col">Plan</th><th scope="col">3-year total</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="small">SkyTrak course play needs Core ($299.99 a year); Essential covers practice only. Garmin's $99.99 is the launch price of Garmin Golf. Full plan details: {L('/guides/launch-monitor-subscription-costs/', 'launch monitor subscription costs')}.</p>

<h2 id="choose">How to choose between the best golf launch monitors</h2>
<h3>Measure the room before the budget</h3>
<p>Radar units such as the Garmin R10 and FlightScope Mevo Gen2 sit behind you and need room to watch the ball fly, so indoors they want a deep room. Camera units such as Square Golf, SkyTrak and the Foresight GC3 sit beside the ball and work in shorter spaces. Overhead units like the Uneekor EYE XO2 need ceiling height and a fixed install. Our {L('/guides/golf-simulator-ceiling-height/', 'ceiling height guide')} covers the vertical side.</p>
<h3>Decide where you will use it</h3>
<p>If you also want numbers at the range, a portable radar or a battery camera unit makes sense. If it never leaves the simulator room, an overhead or plugged-in camera unit gives the most consistent indoor data.</p>
<h3>Count the plan, not just the price</h3>
<p>The cheapest device is not always the cheapest to own. Add three years of whatever plan includes course play, as in the table above, plus any third-party software such as {L('/simulator-room/best-golf-simulator-software/', 'GSPro or E6')}.</p>
<h3>Check the data you care about</h3>
<p>Beginners mostly need carry distance and ball speed. Players working on their swing want club path, face angle and spin, which separates mid-range and premium units from entry radar.</p>

<h2 id="budget">The best golf launch monitors by budget</h2>
<ul class="chiprow">
<li>{L('/launch-monitors/best-launch-monitors-under-500/', 'Under $500')}</li>
<li>{L('/launch-monitors/best-launch-monitors-under-1000/', 'Under $1,000')}</li>
<li>{L('/launch-monitors/best-budget-launch-monitors/', 'Budget picks')}</li>
<li>{L('/launch-monitors/best-portable-launch-monitors/', 'Portable')}</li>
<li>{L('/launch-monitors/best-outdoor-launch-monitors/', 'Outdoor and range')}</li>
<li>{L('/launch-monitors/foresight-sports-launch-monitors/', 'Foresight lineup')}</li>
<li>{L('/launch-monitors/skytrak-launch-monitors/', 'SkyTrak lineup')}</li>
<li>{L('/launch-monitors/uneekor-launch-monitors/', 'Uneekor lineup')}</li>
</ul>
<p>Building a full bay rather than buying a monitor alone? {L('/golf-simulators/best-home-golf-simulators/', 'The best home golf simulators')} covers complete packages.</p>

<h2 id="left-out">What we left out of the best golf launch monitors</h2>
<ul>
<li><strong>SkyTrak+.</strong> SkyTrak lists it as no longer available; the ST MAX replaces it.</li>
<li><strong>FlightScope Mevo+.</strong> FlightScope says it is in its final sales phase, with the Gen2 taking over.</li>
<li><strong>Trackman 4.</strong> A pro and fitter tool priced well above home budgets; covered in our {L('/launch-monitors/trackman-launch-monitor-review/', 'Trackman review')}.</li>
</ul>

<h2 id="method">How we ranked the best golf launch monitors</h2>
{how_block('We started from every launch monitor sold by major US golf retailers, then compared maker specs, space needs, yearly fees, independent reviews (GOLF.com, Golf Monthly, MyGolfSpy, Tom\'s Guide, GolfLink) and owner reports on Garmin\'s forum and retail sites. Each pick is ranked for a specific job, not by a single score. We have not tested these units ourselves. Prices checked December 10, 2026. Read more about <a href="/how-we-research/">how we research</a>.')}
"""
    keys = []
    for k in KEYS:
        keys += P[k]['src']
    keys += ['mevo_fs', 'r10_forum_short']
    tail = sources(src_items(keys))
    rel = related([
        ('Golf launch monitors', 'Every review, comparison and guide', '/launch-monitors/'),
        ('Best launch monitors under $1,000', 'Four picks for tighter budgets', '/launch-monitors/best-launch-monitors-under-1000/'),
        ('What is a launch monitor?', 'How they measure and what the numbers mean', '/guides/what-is-a-launch-monitor/'),
        ('Best home golf simulators', 'Complete packages for real rooms', '/golf-simulators/best-home-golf-simulators/'),
    ])
    faq = [
        ('What is the best golf launch monitor for home use?',
         'Of the best golf launch monitors for a home simulator, we pick the SkyTrak ST MAX because it sits beside the ball, works in short rooms and also goes outdoors. Under $1,000, the Rapsodo MLM2PRO or the Square Golf, depending on your room.'),
        ('Which launch monitors have no subscription?',
         'Among the best golf launch monitors, the Square Golf (credits for its own courses), the Shot Scope LM1 and the FlightScope Mevo Gen2 have no subscription. Plans for others range from about $100 to $700 a year.'),
        ('How much room does a launch monitor need?',
         'Radar units that sit behind the ball need about 14–16 ft of depth for small models. Camera units that sit beside the ball and overhead units need only room to swing.'),
        ('Can you use a launch monitor outdoors?',
         'Most portable units work outdoors. The Square Golf and the overhead units (Uneekor EYE XO2, Trackman iO) are indoor only.'),
        ('Is an expensive launch monitor more accurate?',
         'Generally the premium units measure more directly and in more conditions, but setup matters a lot. A radar unit with too little flight distance can read short even if it is accurate at the range.'),
    ]
    desc = 'The best golf launch monitors for 2026, ranked by job: home simulator, small rooms, range use and budget. Twelve models compared on space, fees and data.'
    return 'best-golf-launch-monitors.html', page(
        url=URL, title='Best Golf Launch Monitors 2026: 12 Picks by Room and Budget', description=desc,
        h1='Best Golf Launch Monitors', lede='Twelve launch monitors from $200 to $14,000, ranked by the job each one does best, with the room depth it needs and what you pay every year after buying.',
        crumbs=[('Home', '/'), ('Launch monitors', '/launch-monitors/'), ('Best golf launch monitors', URL)], hero_side=hero_side, body=body, tail=tail, faq=faq,
        schema_extra=[article_schema(URL, 'Best Golf Launch Monitors', desc), item_list(KEYS, URL)],
        toc=[('compare', 'At a glance'), ('picks', 'The picks'), ('tech', 'Radar or camera'), ('cost', 'Yearly fees'), ('choose', 'How to choose'), ('budget', 'By budget'), ('left-out', 'Left out'), ('method', 'How we ranked'), ('faq', 'Questions'), ('sources', 'Sources')],
        related=rel)
