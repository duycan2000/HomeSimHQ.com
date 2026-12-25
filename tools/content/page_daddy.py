from helpers import *

URL = '/golf-simulators/golf-daddy-simulator-review/'
SRC.update({
    'gd_site': ('Golf Daddy: Premium product page', 'https://golfdaddy.com/products/premium'),
    'gd_mgs': ('MyGolfSpy: Is a $100 golf simulator any good?', 'https://mygolfspy.com/we-tried-it/is-a-100-golf-simulator-any-good/'),
    'gd_mgs2': ('MyGolfSpy: The worst product we have ever tried, one year later', 'https://mygolfspy.com/news-opinion/the-worst-product-weve-ever-tried-one-year-later/'),
    'gd_hive': ('GolferHive: Golf Daddy review after 30 days', 'https://golferhive.com/golf-daddy-golf-simulator-review/'),
    'gd_tp': ('Trustpilot: Golf Daddy reviews', 'https://at.trustpilot.com/review/golfdaddy.com'),
    'gd_tp2': ('Trustpilot: Golf Daddy / Benchmark Golf company note', 'https://dk.trustpilot.com/review/golfdaddy.com'),
    'gd_app': ('WorldsApps: Golf Daddy Simulator app ratings (US App Store)', 'https://worldsapps.com/reviews-golf-daddy-simulator'),
    'gd_home': ('Golf Daddy: Golf At Home product page ($99, setup distances)', 'https://golfdaddy.com/products/golf-at-home'),
    'gd_appstore': ('App Store: Golf Daddy: Golf At Home (iPhone only, in-app purchases, owner reviews)', 'https://apps.apple.com/us/app/id6463652126'),
    'gd_dicks': ("Dick's Sporting Goods: Golf Daddy simulator reviews and FAQ", 'https://www.dickssportinggoods.com/p/golf-daddy-golf-at-home-simulator-24tcxuglfdddythmstrn/24tcxuglfdddythmstrn'),
    'gd_gg2': ('Golf Galaxy: Golf Daddy Simulator 2.0 listing (claimed 3-yard accuracy)', 'https://www.golfgalaxy.com/p/golf-daddy-simulator-2-0-24tcxuglfdddysmlttrn/24tcxuglfdddysmlttrn'),
    'gd_ga_opti': ("Golfer's Authority: OptiShot 2 cost", 'https://golfersauthority.com/how-much-is-optishot-golf-simulator/'),
    'gd_gg': ('Golf Galaxy: Golf Daddy listing and FAQ', 'https://www.golfgalaxy.com/p/golf-daddy-simulator-24tcxuglfdddythmstrn/24TCXUGLFDDDYTHMSTRN'),
    'gd_dicks': ("Dick's Sporting Goods: Golf Daddy listing (in-app purchases)", 'https://www.dickssportinggoods.com/p/golf-daddy-simulator-24tcxuglfdddythmstrn/24tcxuglfdddythmstrn?AEMpl=GPL'),
})

def build():
    faq = [
        ('Is Golf Daddy worth it?', 'As a fun swing game for kids or beginners, it can be. As a practice tool with reliable distances, independent reviewers say no: MyGolfSpy called the experience underwhelming and GolferHive found yardages badly off.'),
        ('Does Golf Daddy work with a real ball?', 'Golf Daddy says it works with or without a ball. It reads your swing through the mat and phone app rather than tracking ball flight, so a real ball does not make the numbers more accurate.'),
        ('How much space does Golf Daddy need?', 'Only enough room to swing a club safely, according to the retailer FAQ. There is no ball flight to track, so you do not need a net or screen depth.'),
        ('Does Golf Daddy need a subscription?', 'The app is free with the device, but retailers note there are in-app purchases that open up more of it.'),
        ('What is a better alternative to Golf Daddy?', 'For about $200, the Shot Scope LM1 measures real ball speed and carry with no fees. If you want virtual golf, the Garmin R10 on sale near $400 or the Square Golf at $699.99 are true launch monitors.'),
    ]
    hero_side = f"""<div class="verdict rv" style="grid-template-columns:1fr">
<div class="v-side"><span style="font-size:14px;color:var(--panel-muted)">Price on Golf Daddy's site</span><span class="price">$149</span>
<small>Sensor mat, phone tripod, free app with in-app purchases. Checked December 10, 2026.</small>
<span style="font-size:14px;color:#FFD2B5;font-weight:600">Our take: a swing game, not a simulator</span></div></div>"""
    body = f"""
{disclosure()}
<div class="quick rv"><h2>The short version</h2>
<p>The Golf Daddy simulator is a sensor mat and phone app that turns your swing into a shot in a golf game. It costs $149 and needs no ball, net or screen. Independent reviewers found it entertaining but inaccurate, and MyGolfSpy later called it the worst product it had tried. Buy it as a toy, not as a way to learn your distances.</p></div>

<div class="fit rv" style="margin-top:20px"><div class="good"><b>Could suit</b><ul><li>Kids or new golfers who want a swing game</li><li>Living rooms with no space for ball flight</li><li>A gift under $150</li></ul></div>
<div class="bad"><b>Skip it if</b><ul><li>You want real carry distances</li><li>You want to practice for the course with data</li><li>You expect launch monitor accuracy</li></ul></div></div>

<h2 id="what">What you actually get</h2>
<div class="tbl-wrap rv"><table><caption>From Golf Daddy's product page and retailer listings</caption><tbody>
<tr><th scope="row">Price</th><td class="num">$149</td></tr>
<tr><th scope="row">In the box</th><td>Golf Daddy mat with replaceable pads (rated for up to 5,000 swings), metal adjustable tripod for your phone</td></tr>
<tr><th scope="row">How it reads a swing</th><td>Mat plus an AI phone app; no radar or camera tracking of the ball</td></tr>
<tr><th scope="row">Ball needed</th><td>No; works with or without one</td></tr>
<tr><th scope="row">Space</th><td>Room to swing a club safely</td></tr>
<tr><th scope="row">Software</th><td>Golf Daddy app, free with in-app purchases</td></tr>
<tr><th scope="row">Big screen</th><td>Cast your phone to a TV</td></tr>
<tr><th scope="row">Seller</th><td>Golf Daddy, now run by Benchmark Golf; also sold at Golf Galaxy and Dick's</td></tr>
</tbody></table></div>

<h2 id="how">How the Golf Daddy simulator works</h2>
<p>There is no sensor and no radar. The mat has a black sequined top with a green dot where the ball would be. When your club brushes the sequins, it leaves a mark; your phone, on a tripod 5 to 6 ft in front of you at about waist height, films the swing and the mark, and the app's AI predicts the shot. MyGolfSpy's tester was unsure how that could reliably give distance and direction, and after a year concluded it could not.</p>
<p>Because nothing measures the ball, you can swing with or without one. That is the appeal for apartments and kids, and also the reason its numbers are estimates rather than readings.</p>

<h2 id="models">Models, price and the app</h2>
{table(['Version', 'Price seen', 'What changes'], [
    ['Golf At Home', '<span class="num">$99</span>', 'Mat and phone stand'],
    ['Plus / Premium', '<span class="num">$149</span>', 'Replaceable pads (rated to 5,000 swings), metal tripod'],
    ['Simulator 2.0 (Golf Galaxy)', 'Out of stock', 'Claims accuracy within 3 yards'],
], 'Sources: Golf Daddy, Golf Galaxy, December 2026.')}
<p>The app is free with optional in-app purchases and subscriptions for extra courses and tips. Check your phone first: the App Store listing says iPhone only, and Trustpilot owners on Android describe crashes. MyGolfSpy's one-year follow-up found club choice still limited to 8-iron, 9-iron, pitching wedge and sand wedge.</p>

<h2 id="vs-lm">Golf Daddy simulator vs a real launch monitor</h2>
<p>The key difference is what gets measured. A launch monitor reads the ball and club at impact with radar or cameras. Golf Daddy estimates the shot from your swing on the mat, so it never sees ball speed, spin or launch.</p>
<div class="tbl-wrap rv"><table><thead><tr><th scope="col"></th><th scope="col">Golf Daddy</th><th scope="col">Shot Scope LM1</th><th scope="col">Garmin R10</th></tr></thead><tbody>
<tr><th scope="row">Price</th><td class="num">$149</td><td class="num">$199.99</td><td class="num">$599.99 ($399.99 seen)</td></tr>
<tr><th scope="row">Measures the real ball</th><td class="no">No</td><td class="yes">Yes</td><td class="yes">Yes</td></tr>
<tr><th scope="row">Numbers</th><td>Estimated shot in the app</td><td>Club speed, ball speed, smash, carry, total</td><td>Full club and ball data</td></tr>
<tr><th scope="row">Virtual golf</th><td class="yes">Yes (app)</td><td class="no">No</td><td class="yes">Yes (membership)</td></tr>
<tr><th scope="row">Needs a net</th><td>No</td><td>Yes indoors</td><td>Yes indoors, ≈ 14–16 ft deep</td></tr>
<tr><th scope="row">Ongoing cost</th><td>In-app purchases</td><td>None</td><td>$99.99/yr for course play</td></tr>
</tbody></table></div>

<h2 id="testers">What independent testers found</h2>
<ul>
<li><strong>MyGolfSpy:</strong> its tester found the experience fell well short of the site's claims and questioned how durable the hardware is. A year later the same reviewer said it had been collecting dust and labelled it the worst product they had tried.</li>
<li><strong>GolferHive (30 days in a garage):</strong> good visual swing-path feedback and a fun game, but serious yardage errors, and the mat slid on hard floors.</li>
</ul>

<h2 id="owners">What owners say</h2>
<ul>
<li><strong>Trustpilot:</strong> a TrustScore of 2.8 out of 5 from 45 reviews. Complaints focus on swings not registering, slow refunds and damaged parts on arrival, while some parents say their kids love it.</li>
<li><strong>App Store:</strong> about 3.9 out of 5 from 234 US ratings, with a third at two stars. Owners describe practice mode as okay and course play as glitchy.</li>
<li><strong>TV casting:</strong> one reviewer found phone casting to the TV clunky.</li>
</ul>
<ul>
<li><strong>Retail reviews:</strong> at Golf Galaxy, one buyer says every shot came out roughly the same whatever the swing, and another mentions about 10 seconds of lag. A Dick's reviewer found resetting the mat after each swing a hassle and the phone too far away to read.</li>
<li><strong>Durability:</strong> an App Store reviewer says the mat wore out after 5 to 10 rounds, against the maker's claim of up to 5,000 swings. A Trustpilot parent says the mat ripped on day one, though Golf Daddy replaced it once as a courtesy.</li>
<li><strong>Room:</strong> a Golf Galaxy owner who liked it still notes a ceiling of at least 9 ft for an adult swing.</li>
</ul>

<h2 id="who">Who the Golf Daddy simulator suits, and who should skip it</h2>
<h3>It can make sense if</h3>
<ul>
<li>You want a swing game for kids or guests in a room where a real ball cannot fly.</li>
<li>You like the idea of seeing your swing path on a phone and do not need yardages.</li>
<li>Your budget is firmly under $200 and the alternative is no golf at home at all.</li>
</ul>
<h3>Skip it if</h3>
<ul>
<li>You want to learn your real carry distances. Without measuring the ball it cannot give them, and GolferHive saw large yardage errors.</li>
<li>You plan to build a simulator later. Money spent here does not carry over, while a $199.99 LM1 or a Garmin R10 keeps its value in a future bay.</li>
<li>You practice on a hard floor and do not want the mat to slide, a problem GolferHive reported.</li>
</ul>
<h2 id="setup">Space and setup in practice</h2>
<p>Because no ball leaves the mat, the Golf Daddy simulator needs only enough room to swing a club safely, which is far less than any launch monitor setup. The trade-off is that what you see on screen is an estimate from your swing, not a measured shot. If you swing indoors, check the ceiling first: a full driver swing needs more height than most living rooms have. Our {L('/guides/golf-simulator-ceiling-height/', 'golf simulator ceiling height guide')} gives the numbers, and the same rule applies with or without a ball.</p>
<p>Setup itself is simple: place the mat, mount your phone on the included tripod, open the app and cast to a TV if you want a bigger picture. Owners and reviewers mostly complain about reliability once running, not about getting started.</p>

<h2 id="better">Better options for the same goal</h2>
<div class="tbl-wrap rv"><table><thead><tr><th scope="col">If you want…</th><th scope="col">Look at</th><th scope="col">Price</th></tr></thead><tbody>
<tr><th scope="row">Real numbers on a budget</th><td>{L('/launch-monitors/shot-scope-lm1-review/', 'Shot Scope LM1')}</td><td class="num">$199.99</td></tr>
<tr><th scope="row">Virtual golf plus range use</th><td>{L('/launch-monitors/garmin-approach-r10-review/', 'Garmin Approach R10')}</td><td class="num">$399.99–$599.99</td></tr>
<tr><th scope="row">Virtual golf in a small room</th><td>{L('/launch-monitors/square-golf-launch-monitor-review/', 'Square Golf')}</td><td class="num">$699.99</td></tr>
<tr><th scope="row">Another no-ball style option</th><td>{L('/golf-simulators/optishot-2-review/', 'OptiShot 2')}</td><td class="num">$299–$499</td></tr>
</tbody></table></div>
<p>For complete setups at each budget, see {L('/golf-simulators/best-budget-golf-simulators/', 'the best budget golf simulators')}, {L('/golf-simulators/best-portable-golf-simulators/', 'portable simulators')} and {L('/golf-simulators/best-indoor-golf-simulators/', 'indoor simulators')}, or the full picture in {L('/golf-simulators/best-home-golf-simulators/', 'the best home golf simulators')}.</p>

<h2 id="method">How we researched this</h2>
{how_block('We read Golf Daddy\'s product page and retailer listings, two independent hands-on reviews (MyGolfSpy, GolferHive), Trustpilot reviews and App Store ratings. We have not used a Golf Daddy ourselves. Checked December 10, 2026.')}
"""
    tail = sources(src_items(['gd_site', 'gd_gg', 'gd_dicks', 'gd_mgs', 'gd_mgs2', 'gd_hive', 'gd_tp', 'gd_tp2', 'gd_app', 'gd_home', 'gd_appstore', 'gd_gg2', 'gd_ga_opti', 'lm1_golfcom', 'r10_toms', 'sq_sig']))
    rel = related([
        ('Best budget golf simulators', 'Real setups that do not cost a fortune', '/golf-simulators/best-budget-golf-simulators/'),
        ('Shot Scope LM1 review', 'Real ball data for $199.99', '/launch-monitors/shot-scope-lm1-review/'),
        ('Best home golf simulators', 'Complete packages by room and budget', '/golf-simulators/best-home-golf-simulators/'),
        ('Golf simulators', 'Every simulator guide and review', '/golf-simulators/'),
    ])
    desc = 'Golf Daddy simulator review: what the $149 mat and app really do, what testers and owners report, and better options if you want real golf numbers.'
    schema = [article_schema(URL, 'Golf Daddy Simulator Review', desc),
              {"@type": "Product", "name": "Golf Daddy Simulator", "brand": {"@type": "Brand", "name": "Golf Daddy"},
               "offers": {"@type": "Offer", "priceCurrency": "USD", "price": "149"}}]
    return 'golf-daddy-simulator-review.html', page(
        url=URL, title='Golf Daddy Simulator Review: Is It Worth $149?', description=desc,
        h1='Golf Daddy Simulator Review', lede='A $149 sensor mat and phone app that promises simulator golf with no ball. Here is what it measures, what testers and owners found, and what to buy if you want real numbers.',
        crumbs=[('Home', '/'), ('Golf simulators', '/golf-simulators/'), ('Golf Daddy review', URL)],
        hero_side=hero_side, body=body, tail=tail, faq=faq, schema_extra=schema,
        toc=[('what', 'What you get'), ('how', 'How it works'), ('models', 'Models and app'), ('vs-lm', 'Vs a launch monitor'), ('testers', 'Independent tests'), ('owners', 'Owner reports'), ('who', 'Who it suits'), ('setup', 'Space and setup'), ('better', 'Better options'), ('faq', 'Questions'), ('sources', 'Sources')],
        related=rel)
