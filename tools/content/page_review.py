from helpers import *

URL = '/launch-monitors/garmin-approach-r10-review/'

def space_svg():
    # 1 ft = 34 px; origin x=40
    def x(ft): return 40 + ft * 34
    return f"""<svg viewBox="0 0 820 300" role="img" aria-labelledby="sp-t sp-d">
<title id="sp-t">Garmin Approach R10 indoor space diagram</title>
<desc id="sp-d">Top row: Garmin's minimum, unit 6 to 8 feet behind the ball and at least 8 feet from ball to net, 14 to 16 feet in total. Bottom row: a dealer suggestion of 8 feet behind and 13 feet to the screen, 21 feet in total.</desc>
<style>.lbl{{font:500 14px 'IBM Plex Sans',sans-serif;fill:#46607C}}.mono{{font:500 15px 'IBM Plex Mono',monospace;fill:#0E2A47}}.ttl{{font:600 16px 'IBM Plex Sans Condensed',sans-serif;fill:#0E2A47}}</style>
<text class="ttl" x="40" y="28">Garmin's minimum</text>
<rect x="{x(0)-10}" y="62" width="20" height="28" rx="5" fill="#0E2A47"/><text class="lbl" x="{x(0)-14}" y="112">R10</text>
<circle cx="{x(7)}" cy="80" r="8" fill="#fff" stroke="#0E2A47" stroke-width="2"/><text class="lbl" x="{x(7)-14}" y="112">Ball</text>
<rect x="{x(15)}" y="44" width="10" height="60" rx="3" fill="#3E7B4F"/><text class="lbl" x="{x(15)-6}" y="124">Net</text>
<path class="dimline" pathLength="1" d="M{x(0)} 52 H{x(7)}" stroke="#2F80ED" stroke-width="3" fill="none"/>
<text class="mono" x="{x(1.4)}" y="46">6–8 ft</text>
<path class="dimline" pathLength="1" d="M{x(7)} 52 H{x(15)}" stroke="#E8590C" stroke-width="3" fill="none"/>
<text class="mono" x="{x(9.4)}" y="46">8 ft or more</text>
<text class="lbl" x="{x(16.2)}" y="84">≈ 14–16 ft</text>

<text class="ttl" x="40" y="168">A dealer's suggestion for steadier readings</text>
<rect x="{x(0)-10}" y="202" width="20" height="28" rx="5" fill="#0E2A47"/>
<circle cx="{x(8)}" cy="220" r="8" fill="#fff" stroke="#0E2A47" stroke-width="2"/>
<rect x="{x(21)-14}" y="184" width="10" height="60" rx="3" fill="#3E7B4F"/>
<path class="dimline" pathLength="1" d="M{x(0)} 192 H{x(8)}" stroke="#2F80ED" stroke-width="3" fill="none"/>
<text class="mono" x="{x(3)}" y="186">8 ft</text>
<path class="dimline" pathLength="1" d="M{x(8)} 192 H{x(21)-14}" stroke="#E8590C" stroke-width="3" fill="none"/>
<text class="mono" x="{x(13)}" y="186">13 ft</text>
<text class="lbl" x="{x(15)}" y="262">≈ 21 ft in total</text>
</svg>"""

def build():
    p = P['r10']
    y3_list = 599.99 + 3 * 99.99
    y3_bundle = 599.99 + 2 * 99.99
    y3_sale = 399.99 + 3 * 99.99
    faq = [
        ('Do you need a subscription for the Garmin R10?',
         'No for practice data. The Garmin Golf membership ($9.99 a month or $99.99 a year at launch) adds Home Tee Hero course play and some app features. Awesome Golf works without the Garmin membership but needs its own license.'),
        ('How much room does the Garmin R10 need indoors?',
         'Garmin says to keep the ball at least 8 ft from the net and the unit sits 6–8 ft behind the ball, so plan on roughly 14–16 ft of depth. A longer flight to the net can improve accuracy.'),
        ('Does the Garmin R10 work with GSPro?',
         'Garmin does not list GSPro as officially supported. Owners use community connectors, but treat that as unsupported. E6 Connect and Awesome Golf are the supported third-party options.'),
        ('Is the Garmin R10 accurate indoors?',
         'It is a radar unit that reads the early part of ball flight, so short indoor setups give it less to work with. Owners on Garmin\'s forum report carry numbers reading short into nets; more distance to the net and correct tilt help.'),
        ('Is the Garmin R10 waterproof?',
         'It carries an IPX7 water rating and runs up to 10 hours per charge, which suits range and backyard use.'),
    ]
    hero_side = f"""<div class="verdict rv" style="grid-template-columns:1fr">
<div class="v-side"><span style="font-size:14px;color:var(--panel-muted)">Lowest price we saw</span><span class="price">{money(p['seen'])}</span>
<small>List {money(p['list'])}. Walmart price seen during research {V('re-check price and date before publish')}</small>{buy(p['slug'],'Check today\'s price')}</div></div>"""

    body = f"""
{disclosure()}
<div class="quick rv"><h2>The short version</h2>
<p>The Garmin Approach R10 is a small radar launch monitor that gives club and ball numbers for a few hundred dollars. It is at its best on the range or hitting into a backyard net with room to spare. In a short garage it has less flight to read, and owners report short carry numbers indoors.</p></div>

<div class="fit rv" style="margin-top:20px"><div class="good"><b>Buy it if</b><ul><li>You want club path, face angle and spin data under $600</li><li>You practice at the range as much as at home</li><li>You can give it about 14–16 ft of depth</li></ul></div>
<div class="bad"><b>Skip it if</b><ul><li>Your room is under about 14 ft deep</li><li>You want official GSPro support</li><li>You want camera-level indoor accuracy</li></ul></div></div>

<h2 id="specs">Garmin Approach R10 specs that matter</h2>
<div class="tbl-wrap rv"><table><caption>From Garmin's listing and independent reviews</caption><tbody>
<tr><th scope="row">Price</th><td>{money(p['list'])} list; {money(p['seen'])} seen at Walmart {V('confirm')}</td></tr>
<tr><th scope="row">Tracking</th><td>Doppler radar, sits behind the ball</td></tr>
<tr><th scope="row">Numbers shown</th><td>Club head speed, face angle, club path, angle of attack, ball speed, launch angle, launch direction, spin rate, spin axis, apex, smash factor, carry, total, deviation</td></tr>
<tr><th scope="row">Weight</th><td>5.22 oz (7.79 oz with tripod)</td></tr>
<tr><th scope="row">Battery</th><td>Up to 10 hours</td></tr>
<tr><th scope="row">Water rating</th><td>IPX7</td></tr>
<tr><th scope="row">Simulator software</th><td>Home Tee Hero in the Garmin Golf app (membership), E6 Connect, Awesome Golf (own license)</td></tr>
<tr><th scope="row">Space indoors</th><td>Unit 6–8 ft behind the ball, ball at least 8 ft from the net</td></tr>
</tbody></table></div>

<h2 id="space">How much space you need</h2>
<p>Radar units read the ball after it leaves the face, so the R10 needs room on both sides of the ball. Garmin's guidance is to keep the ball at least 8 ft from a net and notes that a longer distance can improve accuracy. The unit itself sits 6–8 ft behind the ball. Add those up and a workable indoor bay is roughly 14–16 ft deep before you count the space behind the net.</p>
<figure class="diagram rv">{space_svg()}<figcaption>Garmin's minimum versus one dealer's suggestion (PlayBetter recommends 8 ft behind and 13 ft to the screen). Not to scale for width.</figcaption></figure>
<p>Ceiling height is a separate question. Garmin's manual only asks for enough height that nothing blocks your backswing or follow-through. Our {L('/guides/golf-simulator-ceiling-height/', 'ceiling height guide')} covers what that means by golfer height.</p>
<div class="callout warm"><b>Short room?</b>If you have less than about 14 ft, a camera unit that sits beside the ball needs only swing room. The {L('/launch-monitors/square-golf-launch-monitor-review/', 'Square Golf')} is the under-$1,000 option built that way, though it is indoor only.</div>

<h2 id="owners">What owners report</h2>
<p>We do not test hardware ourselves. This section pulls together what owners say in public threads and verified-buyer reviews.</p>
<ul>
<li><strong>Short carry into nets.</strong> A long-running Garmin forum thread has owners reporting carries around 20 yards short when hitting into a net, with some tying it to firmware versions. One owner saw better apex and flight readings after moving to 9–10 ft from ball to net.</li>
<li><strong>Retail ratings are solid.</strong> Target's listing shows 4.3 out of 5 from 509 reviews, and the top reviews praise value for the price (Target notes some reviews are incentivized).</li>
<li><strong>Range use is the sweet spot.</strong> GOLF.com called it probably the best personal launch monitor at $500 or less, which matches the outdoor-first design.</li>
</ul>
<p class="small">{V('Add 2–3 Reddit r/Golfsimulator or GolfWRX owner reports with links before publish')}</p>

<h2 id="software">Software and what it costs</h2>
<div class="tbl-wrap rv"><table><thead><tr><th scope="col">Option</th><th scope="col">What you get</th><th scope="col">Cost</th></tr></thead><tbody>
<tr><th scope="row">Garmin Golf app (free)</th><td>Practice data, session history</td><td class="num">$0</td></tr>
<tr><th scope="row">Garmin Golf membership</th><td>Home Tee Hero course play (42,000+ courses), weekly tournaments</td><td><span class="num">$9.99/mo or $99.99/yr</span> {V('price at launch; confirm current')}</td></tr>
<tr><th scope="row">Awesome Golf</th><td>Arcade-style sim; does not need the Garmin membership</td><td class="num">$14.99/mo, $159.99/yr or $349.99 once</td></tr>
<tr><th scope="row">E6 Connect</th><td>Listed as compatible by Garmin</td><td>Separate purchase {V('price')}</td></tr>
<tr><th scope="row">GSPro</th><td>Not officially supported by Garmin</td><td>—</td></tr>
</tbody></table></div>

<h3>Three-year cost</h3>
<div class="tbl-wrap rv"><table><thead><tr><th scope="col">Scenario</th><th scope="col">Device</th><th scope="col">Membership</th><th scope="col">3-year total</th></tr></thead><tbody>
<tr><th scope="row">List price, pay membership all 3 years</th><td class="num">$599.99</td><td class="num">3 × $99.99</td><td class="num">{money(round(y3_list,2))}</td></tr>
<tr><th scope="row">Target bundle with 1 year included</th><td class="num">$599.99</td><td class="num">2 × $99.99</td><td class="num">{money(round(y3_bundle,2))}</td></tr>
<tr><th scope="row">Sale price, pay membership all 3 years</th><td class="num">$399.99</td><td class="num">3 × $99.99</td><td class="num">{money(round(y3_sale,2))}</td></tr>
</tbody></table></div>
<p class="small">Membership price is the US launch price; check the current rate in the Garmin Golf app.</p>

<h2 id="alternatives">How it compares under $1,000</h2>
<div class="tbl-wrap rv"><table><thead><tr><th scope="col">Model</th><th scope="col">Price</th><th scope="col">Tracking</th><th scope="col">Room depth</th><th scope="col">Sim fee</th></tr></thead><tbody>
<tr><th scope="row">Garmin R10</th><td class="num">$599.99</td><td>Radar</td><td>≈ 14–16 ft</td><td>$99.99/yr</td></tr>
<tr><th scope="row">{L('/launch-monitors/rapsodo-mlm2pro-review/', 'Rapsodo MLM2PRO')}</th><td class="num">$699.99</td><td>Radar + cameras</td><td>≈ 14.5–16.5 ft</td><td>$199.99/yr or $599.99 once</td></tr>
<tr><th scope="row">{L('/launch-monitors/square-golf-launch-monitor-review/', 'Square Golf')}</th><td class="num">$699.99</td><td>Camera</td><td>Swing room only</td><td>None</td></tr>
</tbody></table></div>
<p>See all three side by side in {L('/launch-monitors/best-launch-monitors-under-1000/', 'the best launch monitors under $1,000')}, or the wider field in {L('/launch-monitors/best-golf-launch-monitors/', 'our best golf launch monitors guide')}. If you mostly hit at the range, {L('/launch-monitors/best-portable-launch-monitors/', 'portable launch monitors')} and {L('/launch-monitors/best-outdoor-launch-monitors/', 'outdoor launch monitors')} are the better lists; on a tight budget, see {L('/launch-monitors/best-budget-launch-monitors/', 'budget launch monitors')}. Setting one up? Our {L('/launch-monitors/garmin-approach-r10-setup-guide/', 'R10 setup guide')} walks through placement and tilt.</p>

<h2 id="method">How we researched this</h2>
{how_block('We read Garmin\'s manual and FAQ, independent reviews from Tom\'s Guide and GOLF.com, retailer listings for current prices, and owner threads on Garmin\'s forum. We have not tested the R10 ourselves. Prices were checked on December 10, 2026.')}
"""
    body_end = sources(src_items(['r10_manual', 'r10_faq', 'r10_toms', 'r10_yahoo', 'r10_9to5', 'r10_target', 'r10_forum_short', 'r10_forum_gspro', 'awesome_garmin', 'pb_r10_space', 'golfcom_r50']))
    rel = related([
        ('Best launch monitors under $1,000', 'R10, MLM2PRO and Square Golf compared', '/launch-monitors/best-launch-monitors-under-1000/'),
        ('Rapsodo MLM2PRO review', 'Radar plus cameras for about $700', '/launch-monitors/rapsodo-mlm2pro-review/'),
        ('Golf simulator ceiling height', 'How much headroom your swing needs', '/guides/golf-simulator-ceiling-height/'),
        ('All launch monitors', 'Every review and buying guide', '/launch-monitors/'),
    ])
    desc = 'Garmin Approach R10 review: specs, real space needs, owner reports on indoor accuracy, software options and 3-year cost, checked December 2026.'
    schema = [article_schema(URL, 'Garmin Approach R10 Review', desc),
              {"@type": "Product", "name": "Garmin Approach R10", "brand": {"@type": "Brand", "name": "Garmin"}, "category": "Golf launch monitor",
               "offers": {"@type": "AggregateOffer", "priceCurrency": "USD", "lowPrice": "399.99", "highPrice": "599.99"}}]
    return 'garmin-approach-r10-review.html', page(
        url=URL, title='Garmin Approach R10 Review: Space, Accuracy, Cost', description=desc,
        h1='Garmin Approach R10 Review', lede='A pocket-size radar launch monitor with full club data. Here is how much room it really needs, what owners say about indoor numbers, and what it costs over three years.',
        crumbs=[('Home', '/'), ('Launch monitors', '/launch-monitors/'), ('Garmin Approach R10 review', URL)],
        hero_side=hero_side, body=body, tail=body_end,
        faq=faq, schema_extra=schema,
        toc=[('specs', 'Specs'), ('space', 'Space you need'), ('owners', 'What owners report'), ('software', 'Software and cost'), ('alternatives', 'Alternatives'), ('method', 'How we researched'), ('faq', 'Questions'), ('sources', 'Sources')],
        related=rel)
