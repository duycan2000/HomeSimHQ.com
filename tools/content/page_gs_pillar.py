from helpers import *

URL = '/golf-simulators/best-home-golf-simulators/'
SRC.update({
    'pk_stmax': ('Shop Indoor Golf: SkyTrak ST MAX SIG10 golf simulator package', 'https://shopindoorgolf.com/products/skytrak-sig10-golf-simulator-package'),
    'pk_stmax_diy': ('Shop Indoor Golf: SkyTrak ST MAX SIG DIY studio package', 'https://shopindoorgolf.com/products/skytrak-sig-diy-golf-simulator-studio-package'),
    'pk_mlm10': ('Shop Indoor Golf: Rapsodo MLM2PRO SIG10 package', 'https://shopindoorgolf.com/products/rapsodo-mlm2pro-sig10-golf-simulator-package'),
    'pk_mlm12': ('Shop Indoor Golf: Rapsodo MLM2PRO SIG12 package', 'https://shopindoorgolf.com/products/rapsodo-mlm2pro-sig12-golf-simulator-package'),
    'pk_square': ('Shop Indoor Golf: Square Golf SIG10 package', 'https://shopindoorgolf.com/products/square-golf-sig10-golf-simulator-package'),
    'pk_r10_austad': ("Austad's: DIY Series Garmin Approach R10 simulator package", 'https://austads.com/products/diy-series-6-garmin-approach-r10-simulator-package'),
    'pk_r10_carl': ("Carl's Place: Garmin TeeTime+ golf simulator package", 'https://shop.carlofet.com/garmin-teetime-golf-simulator-package'),
    'pk_mlm_carl': ("Carl's Place: Rapsodo MLM2PRO golf simulator package with GSPro", 'https://shop.carlofet.com/rapsodo-mlm2pro-golf-simulator-package'),
    'pk_carl_all': ("Carl's Place: golf simulator packages", 'https://shop.carlofet.com/simulators-and-kits'),
    'pk_eyemini_pb': ('PlayBetter: SimStudio COMPLETE home golf simulator packages', 'https://www.playbetter.com/collections/home-golf-simulator-studio-packages'),
    'pk_fs_room': ('Foresight Sports: complete golf simulator room setup and real costs', 'https://www.foresightsports.com/blogs/golf-tips/complete-golf-simulator-room-setup'),
    'pk_toms': ("Tom's Guide: I built a golf simulator at home for under $10K", 'https://www.tomsguide.com/wellness/fitness/i-built-the-ultimate-golf-simulator-in-my-home-for-under-usd10k-heres-the-products-i-used'),
    'pk_igr': ('Independent Golf Reviews: best home golf simulators', 'https://www.independentgolfreviews.com/best-home-golf-simulators/'),
    'pk_mgs': ('MyGolfSpy: best golf simulators for home', 'https://mygolfspy.com/buyers-guides/golf-technology/best-golf-simulators/'),
    'pk_gg': ('Golf Galaxy: golf simulator bundles and launch monitor prices', 'https://www.golfgalaxy.com/f/advanced-golf-simulator-bundles'),
})

def build():
    picks = ''.join([
        gcard(1, 'stmax-sig10', 'Best overall full-screen package', 'SkyTrak ST MAX SIG10 package', 'from $3,999.99',
              ['Camera + dual radar', 'Sits beside the ball', '10 ft wide enclosure', 'Projector included'],
              'A complete studio built around the ST MAX: enclosure, SIGPRO screen, projector and mat. The launch monitor sits beside the ball, so it suits rooms where depth behind the golfer is short. It is the package Shop Indoor Golf labels its best seller, and it is the one we would start from for a dedicated room.',
              ['You want one box that covers screen, projector and sensor', 'Your room is about 10 ft wide', 'You might take the monitor to the range too'],
              ['You do not want a yearly plan (course play needs a SkyTrak membership)', 'Your budget is under $3,500 all in'],
              'List price $5,145; the $3,999.99 figure was a sale price, so expect it to move. Prefer to assemble it yourself? The ST MAX DIY studio bundle was $3,769.99.',
              'skytrak-st-max', 'radar-cam', 'blue', was='List $5,145', where='Shop Indoor Golf', review='/launch-monitors/skytrak-st-max-review/'),
        gcard(2, 'mlm2pro-sig10', 'Best value full studio', 'Rapsodo MLM2PRO SIG10 package', '$3,299.99',
              ['Radar + 2 cameras', 'Sits behind the ball', 'Enclosure, screen, projector', '45-day Premium trial'],
              'The cheapest way we found to get a branded full-screen studio with a projector. The MLM2PRO reads club and ball with radar and two cameras and records impact video. The SIG12 version adds a larger bay and a year of Premium for $3,899.99.',
              ['You want a full studio for about $3,300', 'You will also hit outdoors', 'You can give the monitor 6.5 to 8.5 ft behind the ball'],
              ['Your room is short on depth', 'You do not want a yearly fee after the trial ($199.99 a year or $599.99 once)'],
              '', 'rapsodo-mlm2pro', 'radar-cam', 'orange', was='List $3,399.99', where='Shop Indoor Golf', review='/launch-monitors/rapsodo-mlm2pro-review/'),
        gcard(3, 'square-sig10', 'Best package with no subscription', 'Square Golf SIG10 package', 'from $3,899.99 (SIG12)',
              ['Camera, beside the ball', 'Indoor only', 'No subscription', 'Projector included'],
              'Square Golf runs on credits for its own courses and free plug-ins for GSPro and E6 Connect, so the price you pay up front is close to the price you pay overall. The monitor sits beside the ball, which keeps the room depth you need down to swing space plus the screen.',
              ['You dislike subscriptions', 'Your room is shallow', 'The setup will stay indoors'],
              ['You want club head speed and smash factor', 'You also want range use'],
              'Shop Indoor Golf lists the SIG10 as its budget pick; we saw only the SIG12 price ($3,899.99), so check the SIG10 at the dealer.',
              'square-golf', 'side-cam', 'green', where='Shop Indoor Golf', review='/launch-monitors/square-golf-launch-monitor-review/'),
        gcard(4, 'r10-diy', 'Best budget DIY build', 'Garmin R10 DIY simulator package', 'from $3,768.84',
              ['Doppler radar', 'DIY enclosure kit', 'You build the frame', 'Range use too'],
              "The R10 is the cheapest launch monitor that plays full simulator software. DIY packages pair it with an enclosure kit you frame yourself, which keeps the total down. Austad's sells one for $3,768.84; Carl's Place sells its TeeTime+ version with a BenQ projector and a HotShot mat.",
              ['You are handy and happy to cut pipe', 'You want the lowest full-screen price', 'You practice at the range as well'],
              ['Your room is under about 14 ft deep', 'You want camera-level indoor accuracy'],
              '', 'garmin-approach-r10', 'radar-small', 'mist', where="Austad's", review='/launch-monitors/garmin-approach-r10-review/'),
        gcard(5, 'carl-mlm-gspro', 'Best for GSPro players', "Carl's Place MLM2PRO + GSPro package", 'from $6,053.14',
              ['Radar + 2 cameras', 'GSPro included', 'BenQ AH700ST projector', 'C-Series DIY enclosure'],
              "Carl's bundles GSPro, the PC software many simulator owners prefer for realistic courses, with an MLM2PRO, its C-Series enclosure, a premium screen and a short-throw BenQ projector. You pay more than the SIG10 above, mainly for the projector and the software license.",
              ['GSPro is the software you want', 'You have or will buy a gaming PC', 'You want a brighter short-throw projector'],
              ['You want to stay under $4,000', 'You do not want to run a PC'],
              '', 'rapsodo-mlm2pro', 'radar-cam', 'orange', where="Carl's Place"),
        gcard(6, 'eye-mini-studio', 'Best compact camera studio', 'Uneekor EYE MINI SimStudio package', 'from $6,995',
              ['Camera, beside the ball', 'Indoor and outdoor', 'Full enclosure + projector', 'Putting mat included'],
              'PlayBetter pairs Uneekor\'s portable EYE MINI with its SimStudio enclosure packages, which add an impact screen, enclosure and optional mats and projector. A camera unit beside the ball reads putts and short shots well, which helps in a small room.',
              ['You want camera tracking without overhead mounting', 'You care about putting in the sim'],
              ['You want Uneekor overhead tracking (see the EYE XO2 below)', 'Budget is under $7,000'],
              'PlayBetter listed the EYE MINI SimStudio BYO package at $6,995 in December 2026; the EYE MINI alone was $4,500 and reads 19 ball and club data points. The Player software package is included; Pro is optional at $199 a year (Stymie).',
              None, 'side-cam', 'blue', where='PlayBetter', review='/launch-monitors/uneekor-launch-monitors/'),
        gcard(7, 'xo2-sig10', 'Best overhead for a dedicated room', 'Uneekor EYE XO2 SIG10 package', 'from about $11,000+',
              ['3 IR cameras, ceiling mounted', 'Left and right handed', '24 data points', 'Nothing on the floor'],
              'Independent Golf Reviews picks the EYE XO2 SIG10 package for group play: the sensor lives in the ceiling, so players of either hand just step up and hit. The EYE XO2 alone was $7,999 on sale, so plan on five figures for the full room.',
              ['You are building a permanent room', 'Several golfers, lefties included, will share it'],
              ['You want to take the monitor to the range', 'Your ceiling height is below the maker\'s mounting range'],
              'Package price depends on the enclosure, projector and PC you choose; ask the dealer for a quote.', 'uneekor-eye-xo2', 'overhead', 'blue', where='Shop Indoor Golf', review='/launch-monitors/uneekor-eye-xo2-review/'),
        gcard(8, 'trackman-io', 'Best premium package', 'Trackman iO SIG10 / SIG12 package', 'from $13,995 (monitor alone)',
              ['Radar + infrared + imaging', 'Ceiling mounted', 'No minimum distance front or back', 'Trackman software'],
              'Independent Golf Reviews ranks the Trackman iO SIG10 as its best home simulator overall. It is the top of the market: the iO alone is $13,995 before an enclosure, projector or PC, and Home software costs $700 a year after the first year.',
              ['Budget is not the constraint', 'You want Trackman data and software at home'],
              ['You want any range use', 'You do not want a yearly fee'],
              'Package price depends on the enclosure, projector and PC you choose; ask the dealer for a quote.', 'trackman-io', 'overhead', 'orange', review='/launch-monitors/trackman-launch-monitor-review/'),
    ])
    hero_side = """<div class="quick rv"><h2>Top picks</h2><ul>
<li><span class="tag">Overall</span><span><a href="#stmax-sig10"><b>SkyTrak ST MAX SIG10</b></a>, from $3,999.99</span></li>
<li><span class="tag">Value</span><span><a href="#mlm2pro-sig10"><b>Rapsodo MLM2PRO SIG10</b></a>, $3,299.99</span></li>
<li><span class="tag">No fees</span><span><a href="#square-sig10"><b>Square Golf SIG10</b></a></span></li>
<li><span class="tag">DIY budget</span><span><a href="#r10-diy"><b>Garmin R10 DIY</b></a>, from $3,768.84</span></li></ul></div>"""
    body = f"""
{disclosure()}
<p>The best home golf simulators for most people are packages built around a mid-price launch monitor, a 10 ft enclosure and a short-throw projector. Right now that means about $3,300 to $5,000 all in. Below are eight home golf simulator packages from a DIY Garmin R10 build to a Trackman iO room, with the room each one needs and what it costs to run.</p>
{{IMG1}}

<h2 id="compare">The best home golf simulators compared</h2>
{table(['Package', 'Price seen', 'Launch monitor', 'Where it sits', 'Room type', 'Yearly fee'], [
    ['<a href="#stmax-sig10">SkyTrak ST MAX SIG10</a>', '<span class="num">from $3,999.99</span>', 'Camera + dual radar', 'Beside the ball', 'Short or long', 'Core $299.99 for courses'],
    ['<a href="#mlm2pro-sig10">Rapsodo MLM2PRO SIG10</a>', '<span class="num">$3,299.99</span>', 'Radar + 2 cameras', '6.5–8.5 ft behind', '≈ 15 ft deep', '$199.99 or $599.99 once'],
    ['<a href="#square-sig10">Square Golf SIG10</a>', '<span class="num">from $3,899.99*</span>', 'Camera', 'Beside the ball', 'Short, indoor', 'None'],
    ['<a href="#r10-diy">Garmin R10 DIY</a>', '<span class="num">from $3,768.84</span>', 'Doppler radar', '6–8 ft behind', '≈ 14–16 ft deep', '$99.99'],
    ['<a href="#carl-mlm-gspro">Carl\'s MLM2PRO + GSPro</a>', '<span class="num">from $6,053.14</span>', 'Radar + 2 cameras', '6.5–8.5 ft behind', '≈ 15 ft deep', 'Premium + GSPro'],
    ['<a href="#eye-mini-studio">EYE MINI SimStudio</a>', '<span class="num">from $6,995</span>', 'Camera', 'Beside the ball', 'Short', 'Player free; Pro $199/yr'],
    ['<a href="#xo2-sig10">EYE XO2 SIG10</a>', '<span class="num">$11,000+ est.</span>', '3 IR cameras', 'Ceiling', 'Dedicated room', 'Pro tier optional'],
    ['<a href="#trackman-io">Trackman iO SIG</a>', '<span class="num">$13,995+</span>', 'Radar + IR', 'Ceiling', 'Dedicated room', '$700 after year 1'],
], 'Prices seen at the retailer named on each pick, December 2026. *SIG12 price; check the SIG10 at the dealer.')}

<h2 id="picks">The best home golf simulators</h2>
<ol class="picklist">{picks}</ol>

<h2 id="cost">What a home golf simulator costs</h2>
<p>Foresight Sports breaks a simulator into six parts: launch monitor, impact screen, enclosure and frame, projector, hitting mat, and a computer with software. Its own estimate is about $5,000 for an enclosure kit if you already own a monitor, and $8,000 to $30,000+ for a turnkey room. The launch monitor is the biggest swing in that range.</p>
{table(['Part', 'Budget', 'Mid', 'Premium', 'Notes'], [
    ['Launch monitor', '$599.99 (R10)', '$1,695 (ST MAX sale)', '$13,995 (iO)', 'See our <a href="/launch-monitors/best-golf-launch-monitors/">launch monitor rankings</a>'],
    ['Enclosure + screen', '$2,510 (Carl\'s DIY kit)', 'Included in SIG packages', 'Custom build', 'Tom\'s Guide paid $2,510 for the Carl\'s kit'],
    ['Projector', 'Often bundled', 'Short-throw 1080p', '4K laser', 'Placement guide below'],
    ['Software', 'Maker app', 'GSPro $250/yr', 'Trackman $700/yr', 'Fees add up every year'],
    ['Hitting mat', 'Bundled', 'Upgrade mat', 'Premium turf', 'A good mat protects joints'],
])}
<p>Our {L('/guides/golf-simulator-cost/', 'golf simulator cost guide')} adds the extras people forget, such as PC, flooring and installation.</p>

<h2 id="choose">How to choose between the best home golf simulators</h2>
<h3>Start with the room, not the monitor</h3>
<p>Measure depth, width and ceiling height first. A radar unit behind you needs about 14 to 16 ft of depth; a camera beside the ball only needs swing room plus the screen. Ceiling height limits your driver swing whatever you buy: 9 ft is the workable floor and 10 ft is comfortable. Our {L('/guides/golf-simulator-ceiling-height/', 'ceiling height guide')} and {L('/guides/golf-simulator-room-size/', 'room size guide')} have the numbers.</p>
<h3>Decide if it stays indoors</h3>
<p>If you also want range sessions, pick a package whose monitor works outside: R10, MLM2PRO, ST MAX or GC3. The Square Golf and the ceiling units stay home.</p>
<h3>Add up three years, not the sticker</h3>
<p>The MLM2PRO SIG10 costs $3,299.99, then $199.99 a year for Premium after the trial, or $599.99 once. The Square Golf has no yearly plan. Over three years that gap can be several hundred dollars.</p>
<h3>Package or DIY?</h3>
<p>Packages save time and match the parts for you. DIY kits like Carl's let you pick the projector and mat, and suit a garage or shed. Our {L('/guides/diy-golf-simulator/', 'DIY golf simulator guide')} and {L('/guides/garage-golf-simulator-setup/', 'garage setup guide')} walk through it.</p>
<span class="hand-note">measure the room before you shop</span>

<h2 id="more">The best home golf simulators by situation</h2>
<ul class="chiprow">
<li>{L('/golf-simulators/best-budget-golf-simulators/', 'Budget')}</li>
<li>{L('/golf-simulators/best-garage-golf-simulators/', 'Garage')}</li>
<li>{L('/golf-simulators/best-indoor-golf-simulators/', 'Indoor')}</li>
<li>{L('/golf-simulators/best-portable-golf-simulators/', 'Portable')}</li>
<li>{L('/golf-simulators/best-outdoor-golf-simulators/', 'Outdoor')}</li>
<li>{L('/golf-simulators/best-inflatable-golf-simulators/', 'Inflatable')}</li>
<li>{L('/golf-simulators/best-commercial-golf-simulators/', 'Commercial')}</li>
</ul>
<p>Looking at low-cost alternatives? We explain why the {L('/golf-simulators/golf-daddy-simulator-review/', 'Golf Daddy simulator')} is a swing game rather than a simulator, and how the {L('/golf-simulators/optishot-2-review/', 'OptiShot 2')} compares. New to all this? Start with {L('/guides/what-is-a-golf-simulator/', 'what a golf simulator is')}.</p>

<h2 id="method">How we researched the best home golf simulators</h2>
{how_block('We compared package listings at Shop Indoor Golf, Carl\'s Place, PlayBetter and Austad\'s, cost guidance from Foresight Sports, a full build diary from Tom\'s Guide and rankings from Independent Golf Reviews and MyGolfSpy. We have not installed these packages ourselves. Prices were checked in December 2026 and move often with sales.')}
"""
    faq = [
        ('What is the best home golf simulator for the money?', 'Among the best home golf simulators for the money, the Rapsodo MLM2PRO SIG10 package at $3,299.99 gives a full enclosure, screen and projector. If you hate subscriptions, the Square Golf SIG packages avoid yearly fees.'),
        ('How much does a good home golf simulator cost?', 'The best home golf simulators cost about $3,300 to $5,000 for a complete package with a mid-price launch monitor. Foresight Sports puts turnkey rooms at $8,000 to $30,000+.'),
        ('How much space do I need for a home golf simulator?', 'Plan on at least 9 ft of ceiling, roughly 10 ft of width and 14 to 16 ft of depth if the launch monitor sits behind you. Camera units beside the ball need less depth.'),
        ('Is it cheaper to build a golf simulator yourself?', 'Usually a little. DIY enclosure kits such as Carl\'s Place let you choose each part; Tom\'s Guide paid $2,510 for the Carl\'s DIY enclosure with impact screen.'),
        ('Do home golf simulators need a subscription?', 'Many do for course play: Rapsodo Premium, SkyTrak memberships and Trackman Home all charge yearly. Square Golf uses credits instead of a subscription.'),
    ]
    tail = sources(src_items(['pk_stmax', 'pk_stmax_diy', 'pk_mlm10', 'pk_mlm12', 'pk_square', 'pk_r10_austad', 'pk_r10_carl', 'pk_mlm_carl', 'pk_eyemini_pb', 'pk_fs_room', 'pk_toms', 'pk_igr', 'pk_mgs', 'pk_gg', 'io_tm', 'xo2_sig', 'mlm_pb', 'sq_pb', 'mlm_space', 'r10_faq', 'tm_room']))
    rel = related([
        ('Best golf launch monitors', 'The sensor at the heart of every package', '/launch-monitors/best-golf-launch-monitors/'),
        ('Golf simulator ceiling height', 'Check your room before you buy', '/guides/golf-simulator-ceiling-height/'),
        ('Best budget golf simulators', 'Full setups for less', '/golf-simulators/best-budget-golf-simulators/'),
        ('Golf simulators', 'Every simulator guide and review', '/golf-simulators/'),
    ])
    desc = 'The best home golf simulators for 2026: 8 complete packages from a $3,300 studio to a Trackman room, with the room size, real costs and yearly fees.'
    return 'best-home-golf-simulators.html', page(
        url=URL, title='Best Home Golf Simulators 2026: 8 Packages Compared', description=desc,
        h1='Best Home Golf Simulators', lede='Eight complete home golf simulator packages compared on price, room size and yearly fees, from a DIY Garmin R10 build to a Trackman iO room.',
        crumbs=[('Home', '/'), ('Golf simulators', '/golf-simulators/'), ('Best home golf simulators', URL)], hero_side=hero_side, body=body, tail=tail, faq=faq,
        schema_extra=[article_schema(URL, 'Best Home Golf Simulators', desc)],
        toc=[('compare', 'Compared'), ('picks', 'The picks'), ('cost', 'What it costs'), ('choose', 'How to choose'), ('more', 'By situation'), ('method', 'How we researched'), ('faq', 'Questions'), ('sources', 'Sources')],
        related=rel)
