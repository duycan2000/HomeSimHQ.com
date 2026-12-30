from helpers import *

URL = '/launch-monitors/best-launch-monitors-under-1000/'
KEYS = ['mlm2pro', 'square', 'r10', 'lm1']

def build():
    c = {'mlm2pro': 699.99 + 3 * 199.99, 'mlm_life': 699.99 + 599.99, 'square': 699.99, 'r10': 599.99 + 3 * 99.99, 'lm1': 199.99}
    faq = [
        ('What is the best launch monitor under $1,000?',
         'Of the best launch monitors under $1,000, the Rapsodo MLM2PRO suits most people who want simulator play indoors and outdoors. If your room is short, the Square Golf fits because it sits beside the ball and needs no subscription.'),
        ('Is there a camera launch monitor under $1,000?',
         'Yes. The Square Golf uses a photometric camera and sells for $699.99. PlayBetter describes it as the only camera-based model under $1,000.'),
        ('Do launch monitors under $1,000 need a subscription?',
         'Some do for course play. Rapsodo Premium costs $199.99 a year or $599.99 once, and Garmin Golf was $99.99 a year at launch. Square Golf and Shot Scope LM1 have no subscription.'),
        ('Which cheap launch monitor works in a small room?',
         'A unit that sits beside the ball. The Square Golf needs only room to swing, while radar units like the R10 and MLM2PRO need about 14–16 ft of depth.'),
    ]
    picks = ''.join([
        pick_card(1, 'mlm2pro', 'Best overall under $1,000',
                  'Radar plus two cameras, so you get impact video alongside the numbers. It works at the range and at home, and the lifetime Premium option caps what you pay for course play.',
                  ['You hit both outdoors and indoors', 'You want swing and impact video', 'You have about 15 ft of depth'],
                  ['Your room is short (it sits 6.5–8.5 ft behind the ball)', 'You do not want any software fee', 'You will not buy marked RPT balls for spin data']),
        pick_card(2, 'square', 'Best for short rooms, no subscription',
                  'A camera unit that sits beside the ball, so depth behind you does not matter. Course play runs on credits instead of a subscription, and GSPro, E6 Connect and Awesome Golf connect through free plug-ins.',
                  ['Your room is shallow', 'You hate subscriptions', 'You want putting in the simulator'],
                  ['You want to use it at the range (indoor only)', 'You want club head speed and smash factor', 'Left- and right-handed golfers share it (you move it between sides)']),
        pick_card(3, 'r10', 'Best value when it is on sale',
                  'Full club data from a radar unit that fits in a pocket. It shines at the range; indoors it needs flight distance, and owners report short carries into nets.',
                  ['You practice outdoors a lot', 'You can find it near $400', 'You want face angle and club path'],
                  ['You have less than about 14 ft of depth', 'You want official GSPro support', 'You want the steadiest indoor numbers']),
        pick_card(4, 'lm1', 'Cheapest way to see your numbers',
                  'Five numbers on a built-in color screen with no phone needed and no fees. It is a practice tool, not a simulator.',
                  ['You want carry and speed numbers only', 'You already use Shot Scope on the course', 'Budget is under $250'],
                  ['You want to play virtual courses', 'You need spin or launch angle', 'You want close agreement with pro units indoors (Golf Monthly saw more variance)']),
    ])
    hero_side = f"""<div class="quick rv"><h2>Top picks</h2><ul>
<li><span class="tag">Overall</span><span><a href="#mlm2pro"><b>Rapsodo MLM2PRO</b></a>, {money(P['mlm2pro']['list'])}</span></li>
<li><span class="tag">Short room</span><span><a href="#square"><b>Square Golf</b></a>, {money(P['square']['list'])}</span></li>
<li><span class="tag">Value</span><span><a href="#r10"><b>Garmin R10</b></a>, from {money(P['r10']['seen'])}</span></li>
<li><span class="tag">Under $250</span><span><a href="#lm1"><b>Shot Scope LM1</b></a>, {money(P['lm1']['list'])}</span></li></ul></div>"""
    body = f"""
{disclosure()}
<p>The best launch monitors under $1,000 come in two kinds: a radar unit that sits behind you or a camera that sits beside the ball. That choice matters more than any spec sheet, because it decides whether the monitor fits your room. We start with the picks, then show the room math and the cost after three years.</p>

<h2 id="compare">Best launch monitors under $1,000, side by side</h2>
{compare_table(KEYS, 'Prices seen December 10, 2026. Fees are for simulator course play.')}

<h2 id="picks">The best launch monitors under $1,000, ranked</h2>
<ol class="picklist">{picks}</ol>

<h2 id="room">Will it fit your room?</h2>
<div class="tbl-wrap rv"><table><thead><tr><th scope="col">Model</th><th scope="col">Where it sits</th><th scope="col">Depth needed indoors</th><th scope="col">Source</th></tr></thead><tbody>
<tr><th scope="row">Rapsodo MLM2PRO</th><td>6.5–8.5 ft behind the ball</td><td class="num">≈ 14.5–16.5 ft</td><td>Rapsodo spec via Shop Indoor Golf</td></tr>
<tr><th scope="row">Garmin R10</th><td>6–8 ft behind the ball</td><td class="num">≈ 14–16 ft</td><td>Garmin FAQ</td></tr>
<tr><th scope="row">Square Golf</th><td>Beside the ball</td><td>Room to swing</td><td>Rain or Shine Golf, PlayBetter</td></tr>
<tr><th scope="row">Shot Scope LM1</th><td>Behind the ball</td><td>4–5 ft behind the ball (Shot Scope user guide via PlayBetter)</td><td>—</td></tr>
</tbody></table></div>
<p>Depth is only half of it. Ceiling height limits the swing whatever monitor you buy, so check our {L('/guides/golf-simulator-ceiling-height/', 'ceiling height guide')} too.</p>

<h2 id="cost">What you pay over three years</h2>
<div class="tbl-wrap rv"><table><caption>List price plus the fee needed for course play, paid every year</caption><thead><tr><th scope="col">Model</th><th scope="col">Device</th><th scope="col">Fees</th><th scope="col">3-year total</th></tr></thead><tbody>
<tr><th scope="row">Shot Scope LM1</th><td class="num">$199.99</td><td>None</td><td class="num">{money(c['lm1'])}</td></tr>
<tr><th scope="row">Square Golf</th><td class="num">$699.99</td><td>None (credits for its own courses)</td><td class="num">{money(c['square'])}</td></tr>
<tr><th scope="row">Garmin R10</th><td class="num">$599.99</td><td>3 × $99.99 (Garmin Golf launch price)</td><td class="num">{money(round(c['r10'],2))}</td></tr>
<tr><th scope="row">Rapsodo MLM2PRO (yearly)</th><td class="num">$699.99</td><td>3 × $199.99</td><td class="num">{money(round(c['mlm2pro'],2))}</td></tr>
<tr><th scope="row">Rapsodo MLM2PRO (lifetime)</th><td class="num">$699.99</td><td>$599.99 once</td><td class="num">{money(round(c['mlm_life'],2))}</td></tr>
</tbody></table></div>
<p class="small">Third-party software such as GSPro or Awesome Golf costs extra on every model. Sale prices lower the device column.</p>

<h2 id="stretch">If you can stretch past $1,000</h2>
<ul>
<li><strong>FlightScope Mevo Gen2, from $1,299.</strong> Radar plus camera with no subscription; FlightScope listed it at $1,149 on sale in December 2026, and the Pro Package for full club data is a one-time add-on.</li>
<li><strong>SkyTrak ST MAX, $1,695 on sale (list $2,995).</strong> Camera plus dual radar, sits beside the ball, works indoors and outdoors. Course play needs a SkyTrak membership.</li>
</ul>
<p>Both appear in {L('/launch-monitors/best-golf-launch-monitors/', 'our full launch monitor rankings')}. For the tightest budgets, see {L('/launch-monitors/best-launch-monitors-under-500/', 'the best launch monitors under $500')}, and for range-first buyers, {L('/launch-monitors/best-outdoor-launch-monitors/', 'outdoor launch monitors')} or {L('/launch-monitors/best-portable-launch-monitors/', 'portable launch monitors')}.</p>

<h2 id="choose">How to choose</h2>
<ol>
<li><strong>Measure depth first.</strong> Under about 14 ft, a radar unit behind you is a squeeze, so look at the Square Golf.</li>
<li><strong>Decide where you will hit.</strong> The Square is indoor only. The R10, MLM2PRO and LM1 all go to the range.</li>
<li><strong>Add up the fees.</strong> A $100–$200 yearly fee changes the real price within two or three years. Our {L('/guides/launch-monitor-subscription-costs/', 'subscription cost guide')} lists every plan.</li>
<li><strong>Check the numbers you care about.</strong> Want spin and club path? The LM1 shows neither. Want club speed? The Square Golf does not show it.</li>
</ol>
<p>Accuracy claims at this price vary by setup; our {L('/guides/launch-monitor-accuracy/', 'launch monitor accuracy guide')} explains why.</p>

<h2 id="method">How we chose the best launch monitors under $1,000</h2>
{how_block('We shortlisted every launch monitor selling for under $1,000 from US retailers, then compared maker specs, space requirements, fees and independent reviews (GOLF.com, Golf Monthly, Tom\'s Guide, dealer reviews), plus owner reports. We have not tested these units ourselves. Prices checked December 10, 2026.')}
"""
    tail = sources(src_items(['mlm_pb', 'mlm_pb_sale', 'mlm_space', 'ros_mlm', 'mlm_awesome', 'ros_square', 'pb_square_space', 'sq_pb', 'sq_sig_review', 'sq_sig',
                              'r10_toms', 'r10_faq', 'r10_forum_short', 'golfcom_r50', 'lm1_golfcom', 'lm1_carls', 'lm1_gm', 'lm1_fj', 'mevo_pb', 'stmax_sig']))
    rel = related([
        ('Garmin Approach R10 review', 'Space, owner reports and 3-year cost', '/launch-monitors/garmin-approach-r10-review/'),
        ('Rapsodo MLM2PRO review', 'Radar plus cameras for about $700', '/launch-monitors/rapsodo-mlm2pro-review/'),
        ('Square Golf review', 'The camera unit for short rooms', '/launch-monitors/square-golf-launch-monitor-review/'),
        ('Best golf launch monitors', 'Every price tier ranked', '/launch-monitors/best-golf-launch-monitors/'),
    ])
    desc = 'The best launch monitors under $1,000 for 2026: Rapsodo MLM2PRO, Square Golf, Garmin R10 and Shot Scope LM1 compared on room size, fees and data.'
    return 'best-launch-monitors-under-1000.html', page(
        url=URL, title='Best Launch Monitors Under $1,000 (2026)', description=desc,
        h1='Best Launch Monitors Under $1,000', lede='Four picks that cover a short garage, the driving range and a $200 budget, with the room depth each one needs and what you pay over three years.',
        crumbs=[('Home', '/'), ('Launch monitors', '/launch-monitors/'), ('Under $1,000', URL)], hero_side=hero_side, body=body, tail=tail, faq=faq,
        schema_extra=[article_schema(URL, 'Best Launch Monitors Under $1,000', desc), item_list(KEYS, URL)],
        toc=[('compare', 'Side by side'), ('picks', 'The picks'), ('room', 'Room fit'), ('cost', '3-year cost'), ('stretch', 'Over $1,000'), ('choose', 'How to choose'), ('faq', 'Questions'), ('sources', 'Sources')],
        related=rel)
