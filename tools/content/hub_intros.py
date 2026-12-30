"""Useful lead content for the category hubs, so each hub answers the main question before listing pages."""
from helpers import table, L

GS_INTRO = f"""
<h2 id="what">What a home golf simulator is</h2>
<p>A home golf simulator is a launch monitor that measures each shot, software that turns those numbers into a ball flight, and something to hit into. Everything else, from the enclosure to the projector, decides how real it feels and how much room it takes. Most buyers end up in one of four setups, and the right one depends on your room and budget more than on any single product.</p>
<h2 id="types">Four ways to set one up</h2>
{table(['Setup', 'What you get', 'Typical cost', 'Room it needs', 'Start with'], [
    ['Net + mat + launch monitor', 'Numbers on a phone or tablet, no projected picture', '$700–$1,500', 'About 10 ft deep; works outdoors too', L('/launch-monitors/best-launch-monitors-under-1000/', 'launch monitors under $1,000')],
    ['DIY bay', 'Enclosure kit, impact screen, short-throw projector', '≈ $2,700–$3,500', '9 ft ceiling, 10–12 ft wide', L('/golf-simulators/best-budget-golf-simulators/', 'budget golf simulators')],
    ['Packaged simulator', 'Launch monitor, enclosure, screen and mat sold together', '$5,000–$8,000', '9–10 ft ceiling, 14–18 ft deep', L('/golf-simulators/best-home-golf-simulators/', 'best home golf simulators')],
    ['Premium or installed room', 'Overhead or camera unit, 4K laser projector, finished walls', '$10,000–$30,000+', '10 ft+ ceiling, dedicated room', L('/guides/golf-simulator-cost/', 'cost guide')],
], 'Cost ranges come from our cost guide, using US retail prices checked in December 2026.')}
<h2 id="steps">Choose in four steps</h2>
<ol>
<li><strong>Measure the room.</strong> Ceiling height is the number you can rarely change: 9 ft is the workable minimum for most golfers and 10 ft fits a full driver swing. Our {L('/guides/golf-simulator-ceiling-height/', 'ceiling height guide')} shows how to measure at the lowest point, including garage door tracks.</li>
<li><strong>Set a total budget, fees included.</strong> Many launch monitors charge a yearly plan for course play, and course software can add another fee. The {L('/guides/golf-simulator-cost/', 'golf simulator cost guide')} adds both to the purchase price.</li>
<li><strong>Pick the launch monitor for the space.</strong> Radar units sit behind you and need depth; camera units sit beside the ball; overhead units mount to the ceiling. See the {L('/launch-monitors/best-golf-launch-monitors/', 'best golf launch monitors')} for space needs next to each price.</li>
<li><strong>Add the rest last.</strong> Screen, projector and mat follow from the room and the launch monitor. Start with the {L('/simulator-room/best-golf-hitting-mats/', 'hitting mat')}, the one part that affects your joints.</li>
</ol>
<h2 id="where">Garage, basement or spare room?</h2>
<p>Garages usually offer the most depth and width but bring door tracks, openers and temperature swings. Basements are climate-controlled but often have beams and ducts that sit lower than the ceiling. Spare rooms are the easiest to finish but rarely deep enough for a radar unit behind the golfer. Whichever you use, check the lowest obstruction above where you will swing, not the average ceiling height.</p>
"""
GS_TOC = [('what', 'What it is'), ('types', 'Four setups'), ('steps', 'Choose in 4 steps'), ('where', 'Which room')]

SR_INTRO = f"""
<h2 id="parts">The parts around the launch monitor</h2>
<p>The launch monitor measures the shot; the rest of the simulator room decides what you see, how the ball stops and how your body feels after an hour of hitting. Each part has one spec that matters more than the rest, and getting that one right saves money on everything else.</p>
{table(['Part', 'What it does', 'The spec that matters', 'Typical price', 'Our guide'], [
    ['Hitting mat', 'Turf you hit from', 'Lets the club dig a little; thickness adds to your height', '$100–$1,250+', L('/simulator-room/best-golf-hitting-mats/', 'best golf hitting mats')],
    ['Projector', 'Shows the course on the screen', 'Throw ratio for your room depth; lumens for room light', '$949–$5,000', L('/simulator-room/best-golf-simulator-projectors/', 'best golf simulator projectors')],
    ['Software', 'Turns data into courses, games and practice', 'Works with your launch monitor; yearly fee', '$0–$450/yr', L('/simulator-room/best-golf-simulator-software/', 'best golf simulator software')],
    ['Enclosure + impact screen', 'Stops the ball and holds the picture', 'Size that fits the room with side clearance', '$1,150–$4,000+', L('/golf-simulators/best-home-golf-simulators/', 'complete simulator packages')],
    ['Computer', 'Runs PC software such as GSPro', 'Graphics card the software asks for', '$0 (tablet) to $2,000+', L('/guides/golf-simulator-cost/', 'cost guide')],
], 'Price ranges from our cost guide and buying guides, US retail, December 2026.')}
<h2 id="order">Buy in this order</h2>
<ol>
<li><strong>Room first.</strong> Width, depth and {L('/guides/golf-simulator-ceiling-height/', 'ceiling height')} decide the enclosure size and where a projector can go.</li>
<li><strong>Launch monitor second.</strong> It decides which software you can run and whether you need a PC at all. Compare models in the {L('/launch-monitors/best-golf-launch-monitors/', 'launch monitor guide')}.</li>
<li><strong>Mat third.</strong> A hard mat is the part most likely to cause elbow or wrist pain, so do not save here.</li>
<li><strong>Projector and screen last.</strong> Pick the projector by throw distance once you know where the hitting spot and screen sit.</li>
</ol>
<h2 id="mistakes">Common room mistakes</h2>
<ul>
<li><strong>Projector shadows.</strong> A projector mounted behind the golfer can cast your shadow on the screen; short-throw models mounted above or in front avoid it.</li>
<li><strong>No side clearance.</strong> An enclosure that touches the walls leaves no room for a missed shot or a left-handed player.</li>
<li><strong>Forgetting the mat height.</strong> A thick mat lifts you closer to the ceiling, which matters in rooms under 10 ft.</li>
</ul>
<p>Practicing without a screen? A net and putting mat cost far less; see {L('/practice/', 'home practice gear')}.</p>
"""
SR_TOC = [('parts', 'The parts'), ('order', 'Buy in this order'), ('mistakes', 'Common mistakes')]

PR_INTRO = f"""
<h2 id="why">Practice at home without a full simulator</h2>
<p>A full simulator is not the only way to improve at home. A net, a hitting mat and a putting mat cover most of what a weekly practice routine needs, cost a fraction of a simulator, and fit rooms that are too small for a projector and enclosure. Add a budget launch monitor later and the same net becomes a basic simulator.</p>
{table(['Setup', 'What it trains', 'Space', 'Typical cost', 'Next step'], [
    ['Putting mat', 'Stroke, start line, speed on short putts', 'A hallway or living room floor', '$65–$700', L('/practice/best-putting-mats/', 'best putting mats')],
    ['Net + mat', 'Contact and swing feel, full swings', 'About 10 ft wide; indoors or a backyard', '$90–$800', L('/practice/best-golf-nets/', 'best golf nets')],
    ['Net + mat + launch monitor', 'Carry distance, spin, club path numbers', 'Room for the launch monitor to sit behind or beside the ball', '$700–$1,500', L('/launch-monitors/best-launch-monitors-under-1000/', 'launch monitors under $1,000')],
    ['Full simulator', 'All of the above plus course play', '9–10 ft ceiling, 10–14 ft wide', '$2,700+', L('/golf-simulators/', 'golf simulators')],
], 'Costs are ranges from our buying guides, US retail, December 2026.')}
<h2 id="routine">A simple weekly routine</h2>
<ol>
<li><strong>Putting, 10 minutes a day.</strong> Short putts to a fixed target build a repeatable start line.</li>
<li><strong>Net sessions, two or three a week.</strong> Fewer, focused swings with one goal beat a bucket of rushed ones.</li>
<li><strong>Check your mat.</strong> A thin, hard mat can hurt your joints over time; a better {L('/simulator-room/best-golf-hitting-mats/', 'hitting mat')} is the first upgrade.</li>
</ol>
<h2 id="safety">Before you hit indoors</h2>
<ul>
<li><strong>Measure the ceiling.</strong> Full swings need about 9–10 ft; see the {L('/guides/golf-simulator-ceiling-height/', 'ceiling height guide')}.</li>
<li><strong>Leave space behind the net.</strong> A ball that hits a net stretched against a wall can bounce back.</li>
<li><strong>Use real balls only with a rated net.</strong> Check the net's stated ball speed before hitting a driver into it.</li>
</ul>
"""
PR_TOC = [('why', 'Practice without a sim'), ('routine', 'Weekly routine'), ('safety', 'Before you hit')]

GU_INTRO = f"""
<h2 id="start">Where to start</h2>
<p>Most questions about a home golf simulator come down to three numbers: how much room you have, how much you will spend in total, and which launch monitor fits both. Read the guides in this order and you will know what to shop for before you look at a single product.</p>
{table(['Step', 'Question it answers', 'Guide', 'Key number'], [
    ['1. Room', 'Will a full swing fit?', L('/guides/golf-simulator-ceiling-height/', 'Golf simulator ceiling height'), '9 ft minimum, 10 ft recommended'],
    ['2. Budget', 'What will it cost, fees included?', L('/guides/golf-simulator-cost/', 'Golf simulator cost'), '≈ $2,700 DIY to $30,000+ installed'],
    ['3. Launch monitor', 'Which unit fits the room and budget?', L('/launch-monitors/best-golf-launch-monitors/', 'Best golf launch monitors'), 'Yearly fee next to each price'],
    ['4. Package', 'Buy a full setup or build one?', L('/golf-simulators/best-home-golf-simulators/', 'Best home golf simulators'), 'Complete packages compared'],
], 'Each guide lists its sources and the date numbers were checked.')}
<h2 id="how">How these guides are written</h2>
<p>Every guide answers the question in its first paragraph, then shows the evidence: published maker guidance, dealer data and independent reviews, with links. Numbers carry the date we checked them. When sources disagree, the guide says so instead of picking one. We do not run hands-on tests; the {L('/how-we-research/', 'how we research')} page explains our sources, and the {L('/editorial-policy/', 'editorial policy')} covers how pages are checked and corrected.</p>
<h2 id="next">More guides on the way</h2>
<p>Room size by setup type, garage and basement builds, projector placement, PC requirements and what each launch monitor number means are being written now. Until then, the buying guides for {L('/simulator-room/', 'simulator room parts')} and {L('/practice/', 'home practice gear')} cover the basics.</p>
"""
GU_TOC = [('start', 'Where to start'), ('how', 'How guides are written'), ('next', 'Coming next')]

FAQ_SR = [
    ('What do I need besides a launch monitor?', 'Something to hit into (a net or an enclosure with an impact screen), a hitting mat, software, and for a projected picture a short-throw projector and a computer or tablet.'),
    ('Do I need a gaming PC for a golf simulator?', 'Only for PC software such as GSPro or E6 on PC. Many launch monitors run their own app on a phone or tablet.'),
    ('Which part should I spend the most on after the launch monitor?', 'The hitting mat. A hard mat can cause elbow and wrist pain; the screen and projector can be upgraded later.'),
]
FAQ_PR = [
    ('Can I practice golf at home without a simulator?', 'Yes. A net, a hitting mat and a putting mat cover full swings and putting for a few hundred dollars.'),
    ('How much space do I need for a golf net?', 'The nets in our guide run about 8–10 ft wide; leave room on all sides and behind the net so the ball cannot bounce back off a wall.'),
    ('Can I turn a net into a simulator later?', 'Yes. Add a launch monitor that works with a net, and later a screen and projector, without replacing the mat.'),
]
FAQ_GU = [
    ('What should I read first before buying a golf simulator?', 'The ceiling height guide, because ceiling height is usually the one dimension you cannot change, then the cost guide.'),
    ('Are the numbers in these guides tested by HomeSimHQ?', 'No. They come from makers, dealers and independent reviewers, linked on each page with the date checked.'),
]
FAQ_GS_EXTRA = [
    ('How much does a home golf simulator cost?', 'About $2,700 to $3,500 for a DIY bay, $5,000 to $8,000 for a packaged mid-range setup, and $10,000 to $30,000 or more for a premium room.'),
    ('Can I put a golf simulator in a garage?', 'Yes, it is one of the most common spots. Measure under the door track and opener, which often sit lower than the ceiling.'),
]
