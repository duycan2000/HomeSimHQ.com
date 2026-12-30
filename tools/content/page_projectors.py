from helpers import *

URL = '/simulator-room/best-golf-simulator-projectors/'
SRC.update({
    'j_carl': ("Carl's Place: golf simulator projector prices", 'https://shop.carlofet.com/accessories/golf-simulator-projectors/golf-simulator-projectors'),
    'j_benq_cost': ('BenQ: how much does a golf simulator projector cost (2026 street prices)', 'https://www.benq.com/en-us/golf-simulator-projector/knowledge/how-much-does-a-golf-simulator-projector-cost-2026.html'),
    'j_ah500_bh': ('B&H: BenQ AH500ST specs (0.499 throw, 150 in at 6.6 ft, input lag)', 'https://www.bhphotovideo.com/c/product/1873032-REG/benq_ah500st_4000_lumen_full_hd.html'),
    'j_ah500_bb': ('Best Buy: BenQ AH500ST (price, 3-year warranty)', 'https://www.bestbuy.com/product/benq-ah500st-1080p-full-hd-laser-short-throw-golf-projector-black/J39QZT5G8K'),
    'j_pc_ah500': ('Projector Central: BenQ AH500ST introduction', 'https://www.projectorcentral.com/benq-AH500ST-golf-sim-projector-intro.htm'),
    'j_ah700_bh': ('B&H: BenQ AH700ST specs', 'https://www.bhphotovideo.com/c/product/1845911-REG/benq_ah700st_4000_lumen_full_hd.html'),
    'j_ah700_benq': ('BenQ: AH700ST (Auto Screen Fit, input lag)', 'https://www.benq.com/en-hk/projector/golf/ah700st.html'),
    'j_ak700_bh': ('B&H: BenQ AK700ST specs (XPR 4K, 0.69-0.83 throw)', 'https://www.bhphotovideo.com/c/product/1873033-REG/benq_ak700st_4000_lumen_xpr_uhd.html'),
    'j_mk625': ("Carl's Place: Appotronics MK625B specs", 'https://shop.carlofet.com/appotronics-mk625b-golf-simulator-projector'),
    'j_mk625a_pc': ('Projector Central: Appotronics AL-MK625A specs and lens options', 'https://www.projectorcentral.com/appotronics-al-mk625a.htm'),
    'j_th671': ('BenQ: best budget projector for a home golf simulator (TH671ST)', 'https://benq.com/en-hk/knowledge-center/knowledge/what-is-the-best-cheap-projector-to-buy-for-an-amazing-home-golf.html'),
    'j_benq_lm': ('BenQ: projector by launch monitor tier (TH671ST specs)', 'https://www.benq.com/en-ap/business/resource/trends/golf-launch-monitor-guide-find-the-best-projector-for-your-golf-gimulator-setup.html'),
    'j_pc_top': ('Projector Central: top 10 golf projectors', 'https://www.projectorcentral.com/best-golf-projectors.htm'),
    'j_benq_opt': ('BenQ: AH500ST vs Optoma GT2400HDR (maker comparison)', 'https://www.benq.com/en-us/golf-simulator-projector/knowledge/benq-ah500st-vs-optoma-gt2100hdr-review.html'),
})

def build():
    picks = ''.join([
        gcard(1, 'ah700st', 'Best golf simulator projector overall', 'BenQ AH700ST', '$2,299',
              ['1080p laser', '4,000 lumens', '0.69–0.83 throw, 1.2x zoom', 'Auto Screen Fit'],
              'Built for simulators: the throw ratio lets you ceiling-mount it above and slightly behind the golfer, the zoom gives some placement slack, and Auto Screen Fit sizes the image to your screen from the remote. The laser light source means no lamp swaps.',
              ['You can mount above or behind the hitting area', 'You want easy setup'],
              ['You want true 4K', 'Your room is very short (look at the AH500ST)'],
              'BenQ lists input lag of 16.7 ms at 1080p/120 Hz.', 'benq-ah700st', 'puck', 'blue', where="Carl's Place, B&H"),
        gcard(2, 'ah500st', 'Best for small rooms', 'BenQ AH500ST', '$1,999',
              ['1080p laser', '4,000 lumens', '0.5 throw ratio', 'Screen Fill for 1:1 to 16:10'],
              'The 0.5 throw ratio puts a 150 in image on the screen from about 6.6 ft, so it can sit on the floor in front of the hitting area or close to the screen in a short room. Projector Central notes it shares the AH700ST\'s design apart from the lens.',
              ['Your room is short', 'You want to floor-mount the projector'],
              ['You want to mount it above and behind the golfer', 'You want 4K'],
              'Best Buy lists a 3-year warranty.', 'benq-ah500st', 'puck', 'mist', where='Best Buy, B&H', review='/simulator-room/benq-ah500st-review/'),
        gcard(3, 'ak700st', 'Best 4K under $3,000', 'BenQ AK700ST', '$2,899',
              ['4K on screen (XPR pixel shift)', '4,000 lumens', '0.69–0.83 throw', 'Auto Screen Fit'],
              'The 4K version of the AH700ST layout. It uses pixel shifting from a 1080p chip to put 3840 x 2160 on screen, which helps on large screens where you stand close to the image.',
              ['Your screen is large', 'The room doubles as a home theater'],
              ['You need native 4K', 'You are on a tight budget'],
              '', 'benq-ak700st', 'puck', 'blue', where="Carl's Place, B&H"),
        gcard(4, 'mk625b', 'Best bright 4K for big bays', 'Appotronics MK625B', '$4,999',
              ['4K UHD (3840 x 2160)', '6,200 lumens', '0.7–0.9 short-throw lens', 'ALPD laser'],
              'A professional-grade laser projector paired with a short-throw lens for simulators. At 6,200 lumens it holds a bright image with some ambient light, which helps in garages and rooms you cannot make fully dark.',
              ['Your room has ambient light', 'You are building a premium bay'],
              ['You want a plug-and-play golf mode', 'You are spending under $3,000'],
              "Appotronics ships to US addresses only, per Carl's Place.", 'appotronics-mk625b', 'puck', 'orange', where="Carl's Place", review='/simulator-room/appotronics-mk625b-review/'),
        gcard(5, 'th671st', 'Best budget projector', 'BenQ TH671ST', '$949',
              ['1080p lamp', '3,000 lumens', '0.69–0.83 throw', 'Short throw'],
              'The long-time budget pick for DIY simulators. It uses a lamp rather than a laser, so it costs less up front but needs lamp replacements over time. BenQ pairs it with entry launch monitors such as the R10 or MLM2PRO.',
              ['You want a full simulator under $1,000 for the projector', 'Your room can be made dark'],
              ['You do not want lamp changes', 'Your room has daylight'],
              '', 'benq-th671st', 'puck', 'mist', where="Carl's Place"),
    ])
    hero_side = """<div class="quick rv"><h2>Top picks</h2><ul>
<li><span class="tag">Overall</span><span><a href="#ah700st"><b>BenQ AH700ST</b></a>, $2,299</span></li>
<li><span class="tag">Small room</span><span><a href="#ah500st"><b>BenQ AH500ST</b></a>, $1,999</span></li>
<li><span class="tag">4K</span><span><a href="#ak700st"><b>BenQ AK700ST</b></a>, $2,899</span></li>
<li><span class="tag">Budget</span><span><a href="#th671st"><b>BenQ TH671ST</b></a>, $949</span></li></ul></div>"""
    body = f"""
{disclosure()}
<p>The best golf simulator projectors are short-throw models bright enough for your room and mounted where your swing never casts a shadow. For most home bays that means a 1080p laser projector such as the BenQ AH700ST or AH500ST, at around $2,000. Spend more for 4K on a big screen, or less for a lamp model in a dark room.</p>
{{IMG1}}

<h2 id="compare">The best golf simulator projectors compared</h2>
{table(['Projector', 'Price seen', 'Resolution', 'Lumens', 'Throw ratio', 'Light source', 'Best for'], [
    ['<a href="#ah700st">BenQ AH700ST</a>', '<span class="num">$2,299</span>', '1080p', '4,000', '0.69–0.83', 'Laser', 'Ceiling mount'],
    ['<a href="#ah500st">BenQ AH500ST</a>', '<span class="num">$1,999</span>', '1080p', '4,000', '0.5', 'Laser', 'Short rooms'],
    ['<a href="#ak700st">BenQ AK700ST</a>', '<span class="num">$2,899</span>', '4K (pixel shift)', '4,000', '0.69–0.83', 'Laser', 'Large screens'],
    ['<a href="#mk625b">Appotronics MK625B</a>', '<span class="num">$4,999</span>', '4K UHD', '6,200', '0.7–0.9', 'Laser', 'Bright rooms'],
    ['<a href="#th671st">BenQ TH671ST</a>', '<span class="num">$949</span>', '1080p', '3,000', '0.69–0.83', 'Lamp', 'Budget, dark room'],
], 'Prices seen at Carl\'s Place, Best Buy and in BenQ\'s 2026 street price list, December 2026.')}

<h2 id="picks">The best golf simulator projectors</h2>
<ol class="picklist">{picks}</ol>

<h2 id="throw">Throw ratio: where the projector goes</h2>
<p>Throw ratio is the distance from lens to screen divided by image width. Multiply your screen width by the ratio to find how far back the lens sits. For a common 10 ft (120 in) wide impact screen:</p>
{table(['Throw ratio', 'Lens to screen, 10 ft wide image', 'Typical placement'], [
    ['0.5 (AH500ST)', '<span class="num">5 ft</span>', 'Floor in front of the ball, or ceiling in a short room'],
    ['0.69–0.83 (AH700ST, AK700ST, TH671ST)', '<span class="num">6.9–8.3 ft</span>', 'Ceiling, above or just behind the golfer'],
    ['0.7–0.9 (MK625B)', '<span class="num">7–9 ft</span>', 'Ceiling, behind the golfer in deeper rooms'],
], 'Distance = throw ratio x image width. Check the maker\'s calculator for your exact screen and offset.')}
<p>The goal is a lens position your driver cannot reach and your body does not shade. Our {L('/guides/golf-simulator-ceiling-height/', 'ceiling height guide')} covers swing clearance, and the {L('/guides/golf-simulator-room-size/', 'room size guide')} covers depth.</p>

<h2 id="choose">How to choose a golf simulator projector</h2>
<h3>Brightness for your room</h3>
<p>About 3,000 lumens works in a dark basement. Garages and rooms with windows need 4,000 or more, and bright commercial-style bays use 6,000. More lumens cannot fix a light-colored room, so dark walls around the screen help as much as a brighter projector.</p>
<h3>1080p or 4K</h3>
<p>BenQ says 1080p is worth the small step up from lower resolutions. 4K pays off on large screens where you stand close to the image, or if the room doubles as a theater.</p>
<h3>Laser or lamp</h3>
<p>Laser projectors cost more but skip lamp replacements and keep their brightness longer. Lamp models such as the TH671ST are the cheapest way in.</p>
<h3>Aspect ratio and setup tools</h3>
<p>Impact screens come in 4:3, 16:10, 16:9 and square shapes. BenQ's golf models switch native aspect ratio from the remote, which avoids wasting pixels on black bars. Match this to the screen you choose from our {L('/simulator-room/best-golf-impact-screens/', 'impact screen guide')}.</p>
<span class="hand-note">dark walls help more than lumens</span>

<h2 id="bay">The rest of the simulator room</h2>
<p>The projector shines onto the screen inside an {L('/simulator-room/best-golf-simulator-enclosures/', 'enclosure')}, above a {L('/simulator-room/best-golf-hitting-mats/', 'hitting mat')}, and the picture comes from {L('/simulator-room/best-golf-simulator-software/', 'simulator software')} fed by a launch monitor. Not sure which launch monitor yet? Start with the {L('/launch-monitors/best-golf-launch-monitors/', 'best golf launch monitors')} or the complete {L('/golf-simulators/best-home-golf-simulators/', 'home golf simulator packages')}.</p>

<h2 id="method">How we chose the best golf simulator projectors</h2>
{how_block('We compared maker specs from BenQ and Appotronics, US prices from Carl\'s Place, Best Buy and B&H, Projector Central\'s golf projector coverage and BenQ\'s own buying guides, which we treat as a maker source. We have not tested these projectors ourselves. Prices were checked in December 2026.')}
"""
    faq = [
        ('What is the best projector for a golf simulator?', 'Of the best golf simulator projectors, the BenQ AH700ST suits most home bays: 1080p laser, 4,000 lumens and a throw ratio made for ceiling mounting. In short rooms the BenQ AH500ST, with a 0.5 throw ratio, is easier to place.'),
        ('Do I need a short throw projector for a golf simulator?', 'Almost always. A short throw lens lets the projector sit close to the screen or above the golfer without casting a shadow or sitting in the swing path.'),
        ('How many lumens do I need for a golf simulator?', 'About 3,000 in a dark room, 4,000 or more for garages and rooms with some light, and around 6,000 for bright spaces.'),
        ('Is 4K worth it for a golf simulator?', 'On large screens and in rooms that double as a theater, yes. On a typical 10 ft screen, many golfers are happy with 1080p.'),
        ('How much does a golf simulator projector cost?', 'From about $950 for a lamp model like the BenQ TH671ST to $2,000 to $3,000 for 1080p and 4K laser models, and $5,000 for bright professional units.'),
    ]
    tail = sources(src_items(list(k for k in SRC if k.startswith('j_'))))
    rel = related([
        ('Best golf hitting mats', 'The surface under the ball', '/simulator-room/best-golf-hitting-mats/'),
        ('Golf simulator ceiling height', 'Swing and mounting clearance', '/guides/golf-simulator-ceiling-height/'),
        ('Best home golf simulators', 'Complete packages', '/golf-simulators/best-home-golf-simulators/'),
        ('Simulator room', 'Screens, projectors, mats and software', '/simulator-room/'),
    ])
    desc = 'The best golf simulator projectors for 2026: five short-throw models compared on throw ratio, lumens, resolution and price, plus where to mount yours.'
    return 'best-golf-simulator-projectors.html', page(
        url=URL, title='Best Golf Simulator Projectors 2026: 5 Short-Throw Picks', description=desc,
        h1='Best Golf Simulator Projectors', lede='Five short-throw projectors for home simulators, compared on throw ratio, brightness, resolution and price.',
        crumbs=[('Home', '/'), ('Simulator room', '/simulator-room/'), ('Best golf simulator projectors', URL)], hero_side=hero_side, body=body, tail=tail, faq=faq,
        schema_extra=[article_schema(URL, 'Best Golf Simulator Projectors', desc)],
        toc=[('compare', 'Compared'), ('picks', 'The picks'), ('throw', 'Throw ratio'), ('choose', 'How to choose'), ('bay', 'The rest of the room'), ('method', 'How we chose'), ('faq', 'Questions'), ('sources', 'Sources')],
        related=rel)
