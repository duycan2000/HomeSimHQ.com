from helpers import *

URL = '/practice/best-putting-mats/'
SRC.update({
    'p_pp_target': ('Target: Perfect Practice Putting Mat V5 XL', 'https://www.target.com/p/perfect-practice-putting-mat-v5-xl/-/A-90572472'),
    'p_pp_carls': ("Carl's Golfland: Perfect Practice XL specs (stimp 10-14, 15 ft 6 in)", 'https://www.carlsgolfland.com/perfect-practice-perfect-putting-mat-xl-edition'),
    'p_pp_faq': ('Perfect Practice FAQ via Golfer Geeks (sizes, hole sizes, stimp by floor)', 'https://golfergeeks.com/buy-perfect-practice'),
    'p_pp_gg': ('Golf Galaxy: Perfect Practice V5 XL owner reviews', 'https://www.golfgalaxy.com/p/perfect-practice-v5-xl-putting-mat-23yrcmprfctpttngmtrna/23yrcmprfctpttngmtrna'),
    'p_gm': ('Golf Monthly: best indoor putting green (tested picks)', 'https://www.golfmonthly.com/buying-advice/best-indoor-putting-green-year'),
    'p_well': ('PlayBetter: Wellputt 13 ft putting mat', 'https://playbetter.com/products/wellputt-13-foot-putting-training-mat'),
    'p_well_pga': ('PGA Tour Superstore: Wellputt mat specs (stimp 10/11.5)', 'https://www.pgatoursuperstore.com/10-high-speed-mat/2000000014223.html'),
    'p_well_gi': ('Golf Insider UK: Wellputt putting mat review', 'https://golfinsideruk.com/wellputt-putting-mat-review/'),
    'p_golfcom': ('Golf.com: best putting mats for at-home practice', 'https://golf.com/?p=14976683'),
    'p_bm410': ('Shop Indoor Golf: Big Moss Augusta 410 V2', 'https://shopindoorgolf.com/products/big-moss-augusta-410-putting-green-chipping-mat'),
    'p_bm412': ('Shop Indoor Golf: Big Moss Augusta 412 (sizes, outdoor use)', 'https://shopindoorgolf.com/products/big-moss-augusta-putting-green-chipping-mat'),
    'p_bm_ros': ('Rain or Shine Golf: Big Moss Augusta V2 (stimp, sizes)', 'https://rainorshinegolf.com/products/big-moss-augusta-putting-green'),
    'p_air_pga': ('PGA Tour Superstore: PuttOUT AirBreak', 'https://www.pgatoursuperstore.com/airbreak-putting-matt/2000000065733.html'),
    'p_air_ch': ('Clubhouse Golf: PuttOUT AirBreak (green reading app)', 'https://www.clubhousegolf.co.uk/acatalog/PuttOut-AirBreak-Putting-Mat.html'),
    'p_puttr_ml': ('GolfLink: PUTTR smart putting green review', 'https://golflink.com/equipment/puttr-review-2786894'),
    'p_puttr_mgs': ('MyGolfSpy: PUTTR smart putting green review', 'https://mygolfspy.com/we-tried-it/puttr-smart-putting-green-review/'),
    'p_puttr_app': ('App Store: PuttrCo app (subscription prices)', 'https://apps.apple.com/us/app/puttrco/id1528616307'),
    'p_ga': ("Golfer's Authority: best putting mats (PUTTR price)", 'https://golfersauthority.com/best-putting-mats/'),
    'p_sklz': ('Academy: SKLZ Accelerator Pro', 'https://www.academy.com/shop/pdp/sklz-accelerator-pro-putting-mat'),
    'p_sklz_b80': ('Breaking Eighty: SKLZ Accelerator Pro review', 'https://breakingeighty.com/sklz-accelerator-pro-review'),
    'p_sklz_ace': ('Ace Hardware: SKLZ Accelerator Pro specs', 'https://www.acehardware.com/departments/outdoor-living/sporting-goods/outdoor-games/8023271'),
})

def build():
    picks = ''.join([
        gcard(1, 'perfect-practice', 'Best putting mat overall', 'Perfect Practice V5 XL', '$179.99',
              ['15 ft 5 in long', 'Stimp 10–14 by floor', 'Two hole sizes', 'Wood ball-return track'],
              'The most recommended home putting mat for good reason: a long, true-rolling velvet surface, a regulation hole and a smaller training hole, and a ramp that sends the ball back. Golf Monthly ranks the standard version among the best it has tested.',
              ['You want long putts at home', 'You want a mat that rolls out and stores'],
              ['You want to practice break (it is a straight putt)', 'You dislike the uphill return ramp (a few Golf Galaxy owners do)'],
              'The standard 9 ft 6 in version gives an 8 ft putt if your room is shorter.', 'perfect-practice-v5-xl', 'puck', 'green', where='Target, Carl\'s Golfland'),
        gcard(2, 'wellputt', 'Best for drills', 'Wellputt 13 ft mat', '$189',
              ['13 ft long', 'Stimp 10 / 11.5 by direction', 'Six targets', 'Free drill app'],
              'Approved by Cameron McCormick, Jordan Spieth\'s coach, and printed with targets and alignment lines that turn practice into structured drills. The app holds more than 50 exercises.',
              ['You want structured speed and aim drills', 'You get bored putting at one hole'],
              ['You want a ball return', 'You want a sunken cup (Golf Insider misses one)'],
              'Each mat has two directions: one for aim, one for speed, at a slightly different stimp.', 'wellputt-13', 'puck', 'mist', where='PlayBetter'),
        gcard(3, 'big-moss', 'Best real putting green', 'Big Moss Augusta 410 V2', '$289',
              ['4 ft x 10 ft', 'Stimp about 10', '2 cups', 'Chipping mat + break snake'],
              'A small, handmade putting green rather than a strip. Its 4 ft width lets you putt from different angles, the break snake adds slope under the turf, and the chipping mat lets you hit short chips onto it. The V2 surface is weather resistant.',
              ['You want a green, not a strip', 'You also want to chip at home'],
              ['Your room is tight (it needs 4 x 10 ft of floor)', 'You want to roll it up every night'],
              'Bigger 4 x 12 ($329) and 4 x 15 Pro sizes exist.', 'big-moss-augusta', 'puck', 'green', was='Was $329', where='Shop Indoor Golf, Rain or Shine Golf'),
        gcard(4, 'airbreak', 'Best for breaking putts', 'PuttOUT AirBreak', '$339.99–$399.99',
              ['Inflatable podium under the mat', 'Stimp 10', 'Green-reading app', 'Adjustable break'],
              'An air bladder under the mat creates slopes so you can practice left-to-right and right-to-left putts, which flat mats cannot teach. Golf Monthly calls the concept bold and well executed for the price, though it notes a more complex design raises durability questions.',
              ['You want to learn to read break', 'You already own a straight mat'],
              ['You want the cheapest way to practice', 'You want a long straight putt'],
              '', 'puttout-airbreak', 'puck', 'orange', was='List $399.99', where='PGA Tour Superstore, Dick\'s'),
        gcard(5, 'puttr', 'Best smart putting green', 'PUTTR smart putting green', '$699',
              ['11 ft green', '80 fps camera', 'App games and stats', 'Optional subscription'],
              'A camera in the hole-end box tracks every putt and feeds an app full of games, leagues and stats. MyGolfSpy found it easy to recommend; GolfLink spent hours on it while asking whether it justifies the price.',
              ['You want putting practice to feel like a game', 'You track stats'],
              ['You want to avoid subscriptions (Club is $19.99/month, but many features are free)', 'You want a cheap mat'],
              '', 'puttr', 'puck', 'blue', where='PGA Tour Superstore'),
        gcard(6, 'sklz', 'Best budget pick', 'SKLZ Accelerator Pro', '$64.99',
              ['9 ft x 16.25 in', 'Gravity ball return', 'Guides at 3, 5, 7 ft', 'Uphill grade at cup'],
              'The office classic. Breaking Eighty uses one at work and says it helped him hole more putts in the 8 to 10 ft range. It works on hard floors and carpet.',
              ['You want a mat for under $70', 'You want something for the office'],
              ['You want long putts', 'You want a premium surface'],
              '', 'sklz-accelerator-pro', 'puck', 'mist', where='Academy, Target'),
    ])
    hero_side = """<div class="quick rv"><h2>Top picks</h2><ul>
<li><span class="tag">Overall</span><span><a href="#perfect-practice"><b>Perfect Practice V5 XL</b></a>, $179.99</span></li>
<li><span class="tag">Real green</span><span><a href="#big-moss"><b>Big Moss Augusta</b></a>, $289</span></li>
<li><span class="tag">Break</span><span><a href="#airbreak"><b>PuttOUT AirBreak</b></a>, from $339.99</span></li>
<li><span class="tag">Budget</span><span><a href="#sklz"><b>SKLZ Accelerator Pro</b></a>, $64.99</span></li></ul></div>"""
    body = f"""
{disclosure()}
<p>The best putting mats roll true, run at a speed close to a real green and are long enough for the putts you actually miss. For most homes that means the Perfect Practice V5 XL. If you want break, a wider green or a smart green with games, the picks below cover those too, from $65 to about $700.</p>
{{IMG1}}

<h2 id="compare">The best putting mats compared</h2>
{table(['Mat', 'Price seen', 'Length', 'Speed (stimp)', 'Ball return', 'Break', 'Best for'], [
    ['<a href="#perfect-practice">Perfect Practice V5 XL</a>', '<span class="num">$179.99</span>', '15 ft 5 in', '10–14', '<span class="yes">Yes</span>', '<span class="no">No</span>', 'Long straight putts'],
    ['<a href="#wellputt">Wellputt 13 ft</a>', '<span class="num">$189</span>', '13 ft', '10–11.5', '<span class="no">No</span>', '<span class="no">No</span>', 'Drills'],
    ['<a href="#big-moss">Big Moss Augusta 410</a>', '<span class="num">$289</span>', '10 ft (4 ft wide)', '≈ 10', '<span class="no">No</span>', 'Break snake', 'Putting + chipping'],
    ['<a href="#airbreak">PuttOUT AirBreak</a>', '<span class="num">$339.99</span>', 'Not listed', '10', '<span class="no">No</span>', '<span class="yes">Yes</span>', 'Green reading'],
    ['<a href="#puttr">PUTTR</a>', '<span class="num">$699</span>', '11 ft', 'Not listed', '<span class="yes">Yes</span>', '<span class="no">No</span>', 'Games and stats'],
    ['<a href="#sklz">SKLZ Accelerator Pro</a>', '<span class="num">$64.99</span>', '9 ft', 'Not stated', '<span class="yes">Yes</span>', '<span class="no">No</span>', 'Budget, office'],
], 'Prices seen at US retailers in December 2026. Stimp figures come from the makers; Perfect Practice notes hard floors roll faster than carpet.')}

<h2 id="picks">The best putting mats</h2>
<ol class="picklist">{picks}</ol>

<h2 id="choose">How to choose a putting mat</h2>
<h3>Length decides what you can practice</h3>
<p>Most missed putts that cost strokes are from 6 to 15 ft. A 9 ft mat gives you about 8 ft of putting distance; a 15 ft mat lets you work on lag speed too. Measure the floor first, because a long mat across a doorway gets rolled up and forgotten.</p>
<h3>Speed and the floor underneath</h3>
<p>Mat speed is quoted on the stimpmeter scale. Most good mats sit at 10 to 12, close to an average club green. The floor matters: Perfect Practice says the same mat rolls near 14 on hard floors and near 10 on thick carpet.</p>
<h3>Straight strip or real green</h3>
<p>A strip trains start line and speed. A wider green such as the Big Moss, or a sloped mat such as the AirBreak, trains reading break. Many golfers own one of each.</p>
<h3>Putting inside a simulator</h3>
<p>Some launch monitors read putts, but most golfers find a separate mat or green more useful. If you are fitting a putting area into a simulator room, check the floor plan in our {L('/guides/golf-simulator-room-size/', 'room size guide')} and see the {L('/golf-simulators/best-home-golf-simulators/', 'best home golf simulators')} for packages that include a putting surface.</p>
<span class="hand-note">8 ft putts win money</span>

<h2 id="more">More home practice</h2>
<p>For full swings, pair your putting mat with one of the {L('/practice/best-golf-nets/', 'best golf nets')} and a mat from our {L('/simulator-room/best-golf-hitting-mats/', 'hitting mat guide')}. Our {L('/guides/how-to-practice-golf-at-home/', 'home practice guide')} has a weekly plan, and the {L('/practice/', 'practice hub')} lists everything we cover.</p>

<h2 id="method">How we chose the best putting mats</h2>
{how_block('We compared maker specs and US retail prices, tested picks from Golf Monthly and Golf.com, hands-on reviews from MyGolfSpy, GolfLink and Breaking Eighty, and owner reviews on Golf Galaxy and Shop Indoor Golf. We have not tested these putting mats ourselves. Prices were checked in December 2026.')}
"""
    faq = [
        ('What is the best putting mat?', 'Of the best putting mats, most golfers should start with the Perfect Practice V5 XL: 15 ft 5 in of true-rolling surface, two hole sizes and a ball return for $179.99. For break, look at the PuttOUT AirBreak; for a real green, the Big Moss Augusta.'),
        ('Do putting mats actually help?', 'Yes, for start line and speed. Short daily sessions on a mat build a repeatable stroke. They help less with reading break unless the mat has slope.'),
        ('What stimp should a putting mat be?', 'Around 10 to 12 matches most club greens. Hard floors make a mat faster and thick carpet slows it down.'),
        ('How long should a putting mat be?', 'At least 9 ft for short putts; 12 to 15 ft if you want to practice lag putting. Measure your floor before buying.'),
        ('Is the PUTTR worth it?', 'If games and stats will make you practice more, many owners think so. It costs about $699, and an optional subscription adds extra features.'),
    ]
    tail = sources(src_items(list(k for k in SRC if k.startswith('p_'))))
    rel = related([
        ('Best golf nets', 'Full swings at home', '/practice/best-golf-nets/'),
        ('Best golf hitting mats', 'Joint-friendly mats for nets and simulators', '/simulator-room/best-golf-hitting-mats/'),
        ('Best home golf simulators', 'Complete packages', '/golf-simulators/best-home-golf-simulators/'),
        ('Practice at home', 'All our practice guides', '/practice/'),
    ])
    desc = 'The best putting mats for home practice in 2026: six mats and greens compared on length, speed, break and price, plus how to choose a putting mat.'
    return 'best-putting-mats.html', page(
        url=URL, title='Best Putting Mats 2026: 6 Picks for Home Practice', description=desc,
        h1='Best Putting Mats', lede='Six putting mats and greens for home practice, compared on length, speed, break and price.',
        crumbs=[('Home', '/'), ('Practice', '/practice/'), ('Best putting mats', URL)], hero_side=hero_side, body=body, tail=tail, faq=faq,
        schema_extra=[article_schema(URL, 'Best Putting Mats', desc)],
        toc=[('compare', 'Compared'), ('picks', 'The picks'), ('choose', 'How to choose'), ('more', 'More practice'), ('method', 'How we chose'), ('faq', 'Questions'), ('sources', 'Sources')],
        related=rel)
