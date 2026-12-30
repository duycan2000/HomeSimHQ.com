from helpers import *

URL = '/launch-monitors/square-golf-launch-monitor-review/'
SRC.update({
    'sq_ros': ('Rain or Shine Golf: Square Golf launch monitor specs (space, markings, warranty)', 'https://rainorshinegolf.com/products/square-golf-launch-monitor'),
    'sq_pb': ('PlayBetter: Square Golf launch monitor review (in the box, third-party software)', 'https://www.playbetter.com/blogs/golf/square-golf-launch-monitor-review'),
    'sq_pb_x': ('PlayBetter: MLM2XPRO vs Square Golf Home Edition (3-year cost)', 'https://www.playbetter.com/blogs/golf-simulator-comparisons/rapsodo-mlm2xpro-vs-square-golf-home-edition'),
    'sq_pb_omni': ('PlayBetter: Square Home Edition vs Square Omni', 'https://www.playbetter.com/blogs/golf-simulator-comparisons/square-golf-home-edition-vs-square-omni'),
    'sq_sig': ('Shop Indoor Golf: is the Square Golf launch monitor worth it', 'https://shopindoorgolf.com/blogs/news/square-golf-launch-monitor-is-it-worth-it'),
    'sq_sig_sky': ('Shop Indoor Golf: SkyTrak+ vs Square Golf (1,000 welcome credits)', 'https://shopindoorgolf.com/blogs/product-reviews-comparisons/skytrak-vs-square-golf-home-simulator-comparison-guide'),
    'sq_sig_omni': ('Shop Indoor Golf: Square Golf Omni ($1,599, shipping status)', 'https://shopindoorgolf.com/products/square-omni-launch-monitor'),
    'sq_mgs': ('MyGolfSpy: forum member review of the Square Golf simulator', 'https://mygolfspy.com/news-opinion/forum-member-review-square-golf-simulator/'),
    'sq_gm': ('Golf Monthly: is this the best value launch monitor on the market', 'https://golfmonthly.com/reviews/golf-tech-and-training-aids/is-this-the-best-value-launch-monitor-on-the-market'),
    'sq_gi': ('Golf Insider UK: Square Golf vs TrackMan accuracy test and credit prices', 'https://golfinsideruk.com/square-golf-launch-monitor-review/'),
    'sq_pig': ('Plugged In Golf: Square Golf launch monitor review', 'https://pluggedingolf.com/square-golf-launch-monitor-review/'),
    'sq_pb2026': ('PlayBetter: Square Golf launch monitor review, 2026 update (GCHawk test, setup, credits)', 'https://www.playbetter.com/blogs/golf-simulator-reviews/square-golf-launch-monitor-review'),
    'sq_ga': ("Golfer's Authority: Square Golf launch monitor review (Swing Stick, battery, FAQ)", 'https://golfersauthority.com/square-golf-launch-monitor/'),
    'sq_gso': ('The Golf Shop Online: Square Golf pros and cons (credits, battery)', 'https://www.thegolfshoponline.co.uk/blog/?p=9418%2F'),
})

def build():
    faq = [
        ('Does Square Golf need a subscription?', 'No. Practice modes are free, the unit comes with 1,000 welcome credits (about 55 rounds) for its own courses, and after that you buy credits as you play. GSPro and E6 CONNECT do not use credits, though they need their own licenses.'),
        ('How much space does Square Golf need?', 'Enough to swing a club. It sits beside the ball, so there is no extra depth behind you; you still need room to a net or screen in front.'),
        ('Can you use Square Golf outdoors?', 'No, the Home Edition is indoor only. The newer Square Golf Omni ($1,599) works indoors and outdoors.'),
        ('Does Square Golf work with GSPro?', 'Yes. Square Golf works with GSPro, E6 CONNECT and Awesome Golf, and PlayBetter notes third-party play does not use your Square credits.'),
        ('Do you need special balls for Square Golf?', 'Yes. It uses marked balls, three included, and metallic stickers on the club for club data.'),
    ]
    hero_side = f"""<div class="verdict rv" style="grid-template-columns:1fr">
<div class="v-side"><span style="font-size:14px;color:var(--panel-muted)">Price we saw</span><span class="price">$699.99</span>
<small>US list price, December 2026. No yearly plan required.</small>{buy('square-golf','Check today\'s price')}</div></div>"""
    body = f"""
{disclosure()}
<div class="quick rv"><h2>The short version</h2>
<p>The Square Golf launch monitor is a camera unit that sits beside the ball, reads ball and club data, and asks for no subscription. For about $700 it is the best-value way into an indoor simulator if your room is short. It is indoor only, needs marked balls and club stickers, and reviewers did not all agree on its accuracy.</p></div>

<div class="fit rv" style="margin-top:20px"><div class="good"><b>Buy it if</b><ul><li>You play indoors and want no yearly fees</li><li>Your room is too short for radar</li><li>You plan to use GSPro or E6 CONNECT</li></ul></div>
<div class="bad"><b>Skip it if</b><ul><li>You want to use it at the range (look at the Omni or MLM2PRO)</li><li>You do not want stickers on your clubs</li><li>You need lab-grade accuracy</li></ul></div></div>

<h2 id="specs">Square Golf launch monitor specs that matter</h2>
<div class="tbl-wrap rv"><table><caption>From Rain or Shine Golf's spec sheet and reviewer notes</caption><tbody>
<tr><th scope="row">Price</th><td>$699.99</td></tr>
<tr><th scope="row">Tracking</th><td>Photometric camera, sits beside the ball</td></tr>
<tr><th scope="row">Data</th><td>Ball speed, direction, launch angle, spin, carry and total, plus club path, face angle and angle of attack</td></tr>
<tr><th scope="row">Markings</th><td>Marked balls (3 included); metallic stickers for club data</td></tr>
<tr><th scope="row">In the box</th><td>Launch monitor, Swing Stick, battery, remote, USB-C cable</td></tr>
<tr><th scope="row">Use</th><td>Indoor only</td></tr>
<tr><th scope="row">Software</th><td>Square practice and courses (credits), GSPro, E6 CONNECT, Awesome Golf</td></tr>
<tr><th scope="row">Warranty</th><td>2 years</td></tr>
</tbody></table></div>

<h2 id="space">How much space you need</h2>
<p>This is where the Square beats radar units. Because the camera sits beside the ball, there is no unit standing 6 to 8 ft behind you. Rain or Shine Golf's spec sheet asks only for enough room to swing. Shop Indoor Golf calls the space needs minimal compared with radar units.</p>
{table(['Launch monitor', 'Where it sits', 'Typical depth needed'], [
    ['Square Golf', 'Beside the ball', 'Swing room + distance to net or screen'],
    [L('/launch-monitors/rapsodo-mlm2pro-review/', 'Rapsodo MLM2PRO'), '6.5–8.5 ft behind', '≈ 14.5–16.5 ft'],
    [L('/launch-monitors/garmin-approach-r10-review/', 'Garmin R10'), '6–8 ft behind', '≈ 14–16 ft'],
], 'Sources: Rain or Shine Golf, Rapsodo, Garmin.')}
<p>The trade-off is that you must place the unit in the same spot beside the hitting area each session, and the camera needs a clear view of the ball. You still need ceiling height for a full swing; see our {L('/guides/golf-simulator-ceiling-height/', 'golf simulator ceiling height guide')}.</p>

<h2 id="accuracy">Accuracy, according to independent testers</h2>
<p>We have not tested it ourselves. Here is what reviewers found:</p>
<ul>
<li><strong>PlayBetter</strong> tested it against a $19,999 Foresight GCHawk. Ball speed matched or landed within 1 to 2 mph, carry was within a couple of yards from wedges through 3-wood, backspin within a couple hundred rpm, and driver carry usually within 5 yards, sometimes closer to 10.</li>
<li><strong>Golf Insider UK</strong> ran it against a TrackMan, treating the $20,000-class unit as the benchmark rather than expecting a match.</li>
<li><strong>Plugged In Golf</strong> summed it up as fun, easy to use and strongly accurate.</li>
<li><strong>Golf Monthly</strong> came away seriously impressed and called it excellent value next to other budget launch monitors.</li>
<li><strong>MyGolfSpy's forum testers</strong> had mixed experiences with its accuracy across three people, which is a useful warning that results vary by setup.</li>
</ul>

<h2 id="owners">What owners and testers report</h2>
<ul>
<li><strong>No fees for third-party play.</strong> PlayBetter and Golfer's Authority both highlight that GSPro and E6 CONNECT run without spending credits.</li>
<li><strong>Easy setup.</strong> Shop Indoor Golf says Square guides you through setup well, and the unit is easy to put back in the same spot.</li>
<li><strong>Putting included.</strong> Shop Indoor Golf notes putting is rare at this price.</li>
<li><strong>Stickers and balls.</strong> Club data depends on stickers, and you need the marked balls, which some golfers find fiddly.</li>
</ul>

<h2 id="setup">Unboxing and setup</h2>
<p>The unit is small: PlayBetter measured roughly 7.5 x 2.75 x 2.75 in and about 1 lb. It ships with the Swing Stick but no carry case or impact guard. Setup runs through the app on iOS, Android (version 10 or later) or a Windows PC and takes a couple of minutes using an alignment stick to square the unit to your target line.</p>
<p>Two habits make the data better. Stick the metallic markers on each club you want club data for, and mark the unit's position on your mat so it goes back in the same spot every session. Left-handed golfers are supported; Golfer's Authority says Square sends a free left-hand base on request.</p>

<h2 id="data">Ball and club data</h2>
{table(['Ball data', 'Club data'], [
    ['Ball speed', 'Club path'],
    ['Launch angle and direction', 'Angle of attack'],
    ['Spin rate and axis', 'Dynamic loft'],
    ['Apex', 'Face to target'],
    ['Carry and total distance', 'Not shown: club head speed, smash factor'],
], 'Sources: PlayBetter, Golfer\'s Authority.')}
<p>The missing club head speed and smash factor are the gaps most reviewers point out. If speed training is a big part of your practice, a radar unit like the {L('/launch-monitors/garmin-approach-r10-review/', 'Garmin R10')} reports both.</p>

<h2 id="putting">Putting and short game</h2>
<p>Putting is unusual at this price. PlayBetter reports putting and chipping ball speed and launch direction within 0.5 mph and 0.5 degrees. That makes the Square one of the few budget units where a simulated round can include real putts rather than auto-putts.</p>

<h2 id="swingstick">The Swing Stick</h2>
<p>The 27 in Swing Stick lets you swing without hitting a ball and still see path, face, loft and attack angle. It is handy in a room where you cannot hit balls late at night. PlayBetter's reviewer liked it but says it is not a full replacement for hitting real shots, which matches common sense: there is no ball flight to confirm.</p>

<h2 id="battery">Battery, build and warranty</h2>
<ul>
<li><strong>Battery:</strong> about 8 hours from a removable 6,000 mAh pack, with spares sold separately (Golfer's Authority).</li>
<li><strong>Status:</strong> a green or red LED shows when it is ready; a small remote is included.</li>
<li><strong>Weather:</strong> not waterproof, and water damage can void the warranty.</li>
<li><strong>Warranty:</strong> 2 years on materials and workmanship.</li>
</ul>

<h2 id="software">Software and what it costs</h2>
{table(['Option', 'What you get', 'Cost'], [
    ['Square app practice', 'Range, practice modes, putting', '<span class="num">$0</span>'],
    ['Square courses', '10+ built-in courses; 1 credit per hole, 1,000 welcome credits ≈ 55 rounds', 'Extra credits from about $0.02 each'],
    ['GSPro', 'Realistic course play on a Windows PC', '<span class="num">$250/yr</span> (GSPro)'],
    ['E6 CONNECT / Awesome Golf', 'Third-party sim options', 'Own licenses'],
], 'Golf Insider UK lists UK credit packs from £2.99 for about 5 rounds to £17.99 for about 42.')}
<h3>Three-year cost</h3>
<p>PlayBetter puts three years of an MLM2XPRO with Core at $1,499.96, against $699.99 for a Square plus whatever you spend on credits or third-party software. Even adding three years of GSPro ($750), a Square setup stays in the same range while giving you the better course software.</p>

<h2 id="omni">Square Home or Square Omni?</h2>
<p>Square Golf now sells two launch monitors. The Omni costs $1,599, adds outdoor use, a built-in display and four cameras, and also skips the annual subscription for its core features. PlayBetter's comparison concludes the Omni is worth it for golfers who want range use, more club data and a sturdier build, while golfers who only play on a home simulator may still get better value from the Home Edition.</p>
<p>Timing matters too. Shop Indoor Golf listed the Omni on back order, expected to ship from late December 2026 into January 2027. If you want to start hitting this winter and never practice outdoors, the Home Edition is in stock and costs less than half as much.</p>

<h2 id="alternatives">How it compares</h2>
{table(['Model', 'Price', 'Tracking', 'Indoor / outdoor', 'Yearly fee'], [
    ['Square Golf Home', '<span class="num">$699.99</span>', 'Camera beside ball', 'Indoor', 'None required'],
    ['Square Golf Omni', '<span class="num">$1,599</span>', '4 cameras, built-in display', 'Both', 'None required'],
    [L('/launch-monitors/rapsodo-mlm2pro-review/', 'Rapsodo MLM2PRO'), '<span class="num">$549.99–$699.99</span>', 'Radar + cameras', 'Both', '$199.99'],
    [L('/launch-monitors/skytrak-st-max-review/', 'SkyTrak ST MAX'), '<span class="num">$1,695</span>', 'Camera beside ball', 'Both', '$129.99+'],
], 'Prices seen December 2026. Shop Indoor Golf listed the Omni on back order until early 2027.')}
<p>For more options see the {L('/launch-monitors/best-launch-monitors-under-1000/', 'best launch monitors under $1,000')}. To build a full setup around the Square, start with the {L('/golf-simulators/best-budget-golf-simulators/', 'best budget golf simulators')}.</p>

<h2 id="verdict">Our verdict</h2>
<p>For an indoor-only golfer in a short room, the Square Golf launch monitor is the best value we found: real ball and club data, putting, and no subscription, for $699.99. Its limits are clear. It will not go to the range, it skips club head speed and smash factor, and you live with stickers and marked balls. If those are deal-breakers, the Omni or the MLM2PRO are the next steps up.</p>

<h2 id="method">How we researched this</h2>
{how_block('We read Square Golf\'s spec sheet via Rain or Shine Golf, PlayBetter\'s GCHawk comparison, Golfer\'s Authority\'s long-term notes, reviews from Golf Monthly, Golf Insider UK, Plugged In Golf, PlayBetter and Shop Indoor Golf, and MyGolfSpy\'s forum tester report. We have not tested it ourselves. Prices were checked in December 2026.')}
"""
    tail = sources(src_items(list(k for k in SRC if k.startswith('sq_'))))
    rel = related([
        ('Best launch monitors under $1,000', 'Square, MLM2PRO and R10 compared', '/launch-monitors/best-launch-monitors-under-1000/'),
        ('Rapsodo MLM2PRO review', 'Radar plus cameras, indoors and out', '/launch-monitors/rapsodo-mlm2pro-review/'),
        ('Best budget golf simulators', 'Full setups around the Square', '/golf-simulators/best-budget-golf-simulators/'),
        ('Best golf launch monitors', 'Every price range ranked, with yearly fees', '/launch-monitors/best-golf-launch-monitors/'),
    ])
    desc = 'Square Golf launch monitor review: specs, space needs, what testers found on accuracy, credits vs subscription, 3-year cost and alternatives, December 2026.'
    schema = [article_schema(URL, 'Square Golf Launch Monitor Review', desc),
              {"@type": "Product", "name": "Square Golf Launch Monitor (Home Edition)", "brand": {"@type": "Brand", "name": "Square Golf"}, "category": "Golf launch monitor",
               "offers": {"@type": "Offer", "priceCurrency": "USD", "price": "699.99"}}]
    return 'square-golf-launch-monitor-review.html', page(
        url=URL, title='Square Golf Launch Monitor Review 2026: No-Fee Indoor Pick', description=desc,
        h1='Square Golf Launch Monitor Review', lede='A $700 camera launch monitor that sits beside the ball and skips the subscription. Here is what testers found, how much room it needs and where it falls short.',
        crumbs=[('Home', '/'), ('Launch monitors', '/launch-monitors/'), ('Square Golf launch monitor review', URL)],
        hero_side=hero_side, body=body, tail=tail, faq=faq, schema_extra=schema,
        toc=[('specs', 'Specs'), ('space', 'Space you need'), ('accuracy', 'Accuracy'), ('owners', 'Owner reports'), ('setup', 'Setup'), ('data', 'Data'), ('putting', 'Putting'), ('swingstick', 'Swing Stick'), ('battery', 'Battery'), ('software', 'Software and cost'), ('omni', 'Home or Omni'), ('alternatives', 'Alternatives'), ('verdict', 'Verdict'), ('method', 'How we researched'), ('faq', 'Questions'), ('sources', 'Sources')],
        related=rel)
