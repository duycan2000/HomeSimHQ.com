from helpers import *

SRC.update({
    'ce_irc': ('ICC: IRC R305.1 ceiling height (basements, beams and ducts)', 'https://www.iccsafe.org/wp-content/uploads/bcac/IRC-R3051.pdf'),
    'ce_boise': ('City of Boise: IRC R305 ceiling height handout', 'https://www.cityofboise.org/media/3924/434-irc-code-section-r305-ceiling-height.pdf'),
    'ce_clopay': ('Clopay: garage door track options, headroom and specs', 'https://www.clopaydoor.com/residential/buyingguide/garage-door-track-options'),
    'ce_clopay_inst': ('Clopay: installation overview (10 in and 12 in headroom)', 'https://www.clopaydoor.com/installation-overview.aspx'),
    'ce_garaga': ('Garaga: headroom required (add 2 in for an electric opener)', 'https://www.GARAGA.com/information/faq/headroom-required'),
})

URL = '/guides/golf-simulator-ceiling-height/'

def elevation_svg():
    # 1 ft = 30 px, floor at y=330
    def y(ft): return 330 - ft * 30
    lines = ''
    for ft, col, lab in [(8, '#C2410C', '8 ft: wedges and short irons, shortened driver'), (9, '#E0A800', '9 ft: workable minimum for most'), (10, '#3E7B4F', '10 ft: room for a full driver swing')]:
        lines += (f'<line x1="40" x2="780" y1="{y(ft)}" y2="{y(ft)}" stroke="{col}" stroke-width="2" stroke-dasharray="6 6"/>'
                  f'<text x="784" y="{y(ft)+5}" class="mono" text-anchor="end" dy="-10">{ft} ft</text>'
                  f'<text x="44" y="{y(ft)-8}" class="lbl">{lab}</text>')
    return f"""<svg viewBox="0 0 820 360" role="img" aria-labelledby="el-t el-d">
<title id="el-t">Side view of a driver swing against 8, 9 and 10 foot ceilings</title>
<desc id="el-d">A 6-foot golfer at the top of a driver swing. The club head rises roughly 3 to 4 feet above head height, reaching about 9 to 10 feet, which is why 10 feet is the common recommendation.</desc>
<style>.lbl{{font:500 14px 'IBM Plex Sans',sans-serif;fill:#46607C}}.mono{{font:500 15px 'IBM Plex Mono',monospace;fill:#0E2A47}}</style>
<rect x="40" y="{y(0)}" width="740" height="10" fill="#3E7B4F" rx="3"/>
{lines}
<g transform="translate(400 0)">
  <circle cx="0" cy="{y(5.6)}" r="13" fill="#0E2A47"/>
  <path d="M0 {y(5.2)} L0 {y(3)} M0 {y(3)} L-22 {y(0)} M0 {y(3)} L22 {y(0)}" stroke="#0E2A47" stroke-width="8" stroke-linecap="round" fill="none"/>
  <path d="M0 {y(4.6)} L26 {y(5.6)} L34 {y(6.2)}" stroke="#0E2A47" stroke-width="7" stroke-linecap="round" fill="none"/>
  <path class="dimline" pathLength="1" d="M34 {y(6.2)} L-40 {y(9.4)}" stroke="#E8590C" stroke-width="4" stroke-linecap="round" fill="none"/>
  <circle cx="-40" cy="{y(9.4)}" r="7" fill="#E8590C"/>
  <path class="dimline" pathLength="1" d="M-40 {y(9.4)} A 150 150 0 0 0 -150 {y(4)}" stroke="#E8590C" stroke-width="2" stroke-dasharray="3 7" fill="none"/>
  <path d="M70 {y(6)} V{y(9.4)}" stroke="#2F80ED" stroke-width="2"/>
  <path d="M64 {y(6)} H76 M64 {y(9.4)} H76" stroke="#2F80ED" stroke-width="2"/>
  <text x="90" y="{y(7.9)}" class="mono">3–4 ft</text>
  <text x="90" y="{y(7.9)+20}" class="lbl">above head height</text>
</g>
<text x="400" y="352" class="lbl" text-anchor="middle">6-ft golfer at the top of a driver swing (illustration)</text>
</svg>"""

TOOL_JS = r"""
var T={'s-flat':[9,10,0,'','Low'],'s-up':[9.5,10,0,'+','Moderate'],'m':[10,10,11,'','High below 10 ft'],'t':[10.5,11,0,'+','Very high below 10.5 ft']};
var tool=document.getElementById('ceil-tool');
if(tool){
  function fmt(ft){var f=Math.floor(ft),i=Math.round((ft-f)*12);if(i===12){f++;i=0}return f+' ft'+(i?' '+i+' in':'')}
  function run(){
    var h=tool.querySelector('input[name=h]:checked').value,s=tool.querySelector('input[name=s]:checked').value,m=Number(tool.querySelector('input[name=m]:checked').value);
    var k=h==='s'?(s==='up'?'s-up':'s-flat'):h;var r=T[k];
    document.getElementById('c-min').textContent=fmt(r[0]+m/12);
    document.getElementById('c-rec').textContent=fmt(r[1]+m/12)+(r[2]?'–'+fmt(r[2]+m/12):'')+r[3];
    document.getElementById('c-risk').textContent='Strike risk: '+r[4];
    document.getElementById('c-swing').style.opacity=h==='s'?1:.45;
  }
  tool.addEventListener('change',run);run();
}
"""

def build():
    faq = [
        ('What is the minimum ceiling height for a golf simulator?',
         'Most makers and dealers put the minimum golf simulator ceiling height at 9 ft for full swings. MyGolfSpy calls 8 ft the absolute floor if you shorten your driver swing or leave the driver out.'),
        ('Is a 9-foot ceiling high enough for a golf simulator?',
         'For many golfers under about 5 ft 10 in with a flatter swing, yes. Taller players and upright swings are safer with 10 ft or more.'),
        ('Can you swing a driver under an 8-foot ceiling?',
         'Usually not with a full, natural swing. An 8-ft room is better suited to wedges, short irons and putting.'),
        ('Does the hitting mat change the ceiling height I need?',
         'Yes. A thicker mat raises you, so subtract its height from your clearance.'),
        ('What ceiling height does a garage golf simulator need?',
         'The same 9 to 10 ft, measured under the door track and opener. With a 7 ft door, a standard track and opener usually sit around 8 ft, so many owners offset the bay or fit a low-headroom track.'),
        ('Is a basement tall enough for a golf simulator?',
         'Often not for a full driver swing. Code allows finished basements at 7 ft, with beams down to 6 ft 4 in, so measure under the lowest beam first.'),
        ('Do overhead launch monitors need a taller ceiling?',
         'They mount to the ceiling and need a specific mounting height. Trackman asks you to pick your ceiling height when you order the iO, so check the maker\'s range before buying.'),
    ]
    hero_side = """<div class="quick rv"><h2>Quick answer</h2><ul>
<li><span class="tag">Minimum</span><span><b>9 ft</b> for most golfers taking full swings</span></li>
<li><span class="tag">Recommended</span><span><b>10 ft</b> for a full driver swing</span></li>
<li><span class="tag">Tall players</span><span><b>10.5–11 ft+</b> if you are over 6 ft 2 in</span></li>
<li><span class="tag">Floor</span><span><b>8 ft</b> works only with shortened or partial swings</span></li></ul></div>"""
    body = f"""
<h2 id="consensus">Golf simulator ceiling height: what makers and dealers say</h2>
<p>Golf simulator ceiling height comes up first in almost every build because it is the one dimension you usually cannot change. The numbers below come from simulator makers, dealers and an independent review site. They agree more than they disagree.</p>
<div class="tbl-wrap rv"><table><caption>Published ceiling guidance, checked December 10, 2026</caption>
<thead><tr><th scope="col">Source</th><th scope="col">Minimum</th><th scope="col">Recommended</th><th scope="col">Note</th></tr></thead><tbody>
<tr><th scope="row">Trackman (maker)</th><td class="num">10 ft</td><td>More is better</td><td>Calls 10 ft the practical floor, not a luxury</td></tr>
<tr><th scope="row">TruGolf (maker)</th><td class="num">9 ft</td><td class="num">10 ft</td><td>10.5–12 ft for taller golfers</td></tr>
<tr><th scope="row">Shop Indoor Golf (dealer)</th><td class="num">9 ft</td><td class="num">10 ft+</td><td>Varies by golfer height and swing plane</td></tr>
<tr><th scope="row">PlayBetter (dealer)</th><td class="num">9–10 ft</td><td class="num">10 ft</td><td>Enclosures themselves need at least 8 ft</td></tr>
<tr><th scope="row">MyGolfSpy (independent)</th><td class="num">8 ft</td><td class="num">9 ft</td><td>8 ft means a shortened driver swing or no driver</td></tr>
<tr><th scope="row">BenQ (projector maker)</th><td class="num">9–10 ft</td><td>—</td><td>For the average golfer</td></tr>
</tbody></table></div>

<h2 id="why">Why 10 feet keeps coming up</h2>
<p>At the top of a driver swing the club head sits roughly 3–4 ft above your head. Shop Indoor Golf uses that to put a 6-ft golfer at 9–10 ft of total clearance, and the follow-through can climb just as high.</p>
<figure class="diagram rv">{elevation_svg()}<figcaption>Illustration only. Your own arc depends on height, club length and swing plane.</figcaption></figure>

<h2 id="by-height">Golf simulator ceiling height by golfer height</h2>
<p>This tool uses Shop Indoor Golf's published table and adds your mat thickness, since a thicker mat lifts you closer to the ceiling.</p>
<form class="tool rv" id="ceil-tool" onsubmit="return false">
  <div>
    <h3>Check your ceiling</h3>
    <fieldset><legend>Your height</legend><div class="seg">
      <label><input type="radio" name="h" value="s" checked><span>Under 5′10″</span></label>
      <label><input type="radio" name="h" value="m"><span>5′10″–6′2″</span></label>
      <label><input type="radio" name="h" value="t"><span>Over 6′2″</span></label></div></fieldset>
    <fieldset id="c-swing"><legend>Swing plane (matters under 5′10″)</legend><div class="seg">
      <label><input type="radio" name="s" value="flat" checked><span>Flatter</span></label>
      <label><input type="radio" name="s" value="up"><span>Upright</span></label></div></fieldset>
    <fieldset><legend>Hitting mat thickness</legend><div class="seg">
      <label><input type="radio" name="m" value="0"><span>None</span></label>
      <label><input type="radio" name="m" value="1" checked><span>1 in</span></label>
      <label><input type="radio" name="m" value="1.5"><span>1.5 in</span></label>
      <label><input type="radio" name="m" value="2"><span>2 in</span></label></div></fieldset>
  </div>
  <div class="readout" aria-live="polite">
    <span style="font-size:14px;color:var(--panel-muted)">Recommended ceiling</span>
    <span class="big" id="c-rec">10 ft 1 in</span>
    <div class="row"><span>Minimum</span><b id="c-min">9 ft 1 in</b></div>
    <span class="risk" id="c-risk">Strike risk: Low</span>
    <p style="margin-top:8px">Based on Shop Indoor Golf's table plus mat height. Always confirm with a slow practice swing.</p>
  </div>
</form>

<h2 id="measure">How to check your golf simulator ceiling height</h2>
<p>Tables give a starting point. A ten-minute check in your actual room tells you more.</p>
<ol>
<li><strong>Measure the lowest point, not the average.</strong> Beams, light fittings, a garage door track or opener can sit well below the ceiling. Measure from the floor where you will stand.</li>
<li><strong>Subtract your mat.</strong> Put the hitting mat down first, or subtract its thickness from the measurement.</li>
<li><strong>Swing slowly with your longest club.</strong> Make a slow-motion full swing with your driver where you will hit, with someone watching the club head at the top and in the follow-through.</li>
<li><strong>Leave a margin.</strong> Real swings are faster and less consistent than practice ones. If the slow swing only just clears, plan on irons and wedges indoors.</li>
<li><strong>Check where the projector goes.</strong> A ceiling-mounted projector or an overhead launch monitor takes up height in front of or above you.</li>
</ol>
<span class="hand-note">measure at the lowest beam, not mid-room</span>

<h2 id="low">If your ceiling is under 9 feet</h2>
<ul>
<li><strong>Use it for wedges, short irons and putting.</strong> MyGolfSpy notes an 8-ft room works if you shorten or skip the driver.</li>
<li><strong>Check the garage door.</strong> In a garage, the door track and opener are often the real limit, so measure under them.</li>
<li><strong>Practice instead of play.</strong> A net and {L('/practice/best-putting-mats/', 'putting mat')} work under almost any ceiling; see {L('/practice/', 'home practice gear')}.</li>
<li><strong>Look at other spaces.</strong> A garage, basement or {L('/guides/golf-simulator-shed/', 'a backyard shed')} may have more height than a spare room, and a {L('/guides/diy-golf-simulator/', 'DIY build')} lets you size the enclosure to the room.</li>
<li><strong>Pick the launch monitor last.</strong> Ceiling height limits your swing, not the sensor, but overhead units need a mounting height of their own. Our {L('/launch-monitors/best-overhead-launch-monitors/', 'overhead launch monitor guide')} lists those.</li>
</ul>


<h2 id="by-room">Golf simulator ceiling height by room type</h2>
<p>The room you pick usually sets the golf simulator ceiling height before any product does. Each common space has its own trap:</p>
<h3>Basements</h3>
<p>US building code sets a lower bar than a golf swing needs. Under IRC R305.1, finished basement living space needs at least 7 ft of ceiling, and beams, girders and ducts may hang down to 6 ft 4 in from the finished floor. A basement that meets code can still be 2 to 3 ft too low for a full driver swing, so measure under the lowest beam or duct where you will stand. Owners who need more height sometimes lower the floor or move ductwork, which is a structural job for a contractor.</p>
<h3>Garages</h3>
<p>In a garage the door, not the ceiling, is often the limit. Clopay lists at least 12 in of headroom above the door for a standard torsion-spring track with a 12 in radius, and Garaga adds 2 in when an electric opener is fitted. With a 7 ft door that puts the track and opener rail around 8 ft off the floor, right where a backswing goes. Your options:</p>
<ul>
<li>Set the hitting spot to the side of the door, out from under the track.</li>
<li>Switch to a low-headroom track or a wall-mounted (jackshaft) opener that frees the space under the rail.</li>
<li>Use a camera unit beside the ball and swing with irons only under the track.</li>
</ul>
<h3>Spare rooms</h3>
<p>Standard US rooms are often 8 ft, so a spare bedroom suits putting, chipping and short irons. If the room has a 9 ft or vaulted ceiling, swing-test under the lowest point and the ceiling fan or light.</p>
{table(['Room', 'Common limit', 'What to measure', 'Usual fix'], [
    ['Basement', 'Beams and ducts (code allows 6 ft 4 in under them)', 'Floor to the lowest beam or duct', 'Set the bay between beams; reroute a duct'],
    ['Garage', 'Door track and opener rail ≈ 8 ft with a 7 ft door', 'Floor to the underside of the track', 'Offset the bay; low-headroom track; jackshaft opener'],
    ['Spare room', 'Flat 8 ft ceiling, light or fan', 'Floor to the fixture', 'Short game only, or a different room'],
], 'Code figures from IRC R305.1; garage figures from Clopay and Garaga headroom specs.')}

<h2 id="lm-type">Launch monitor type and the ceiling</h2>
<p>The launch monitor does not change how high you swing, but it changes where hardware sits and how much of the room you need. Here is how the main types compare:</p>
{table(['Type', 'Examples', 'Where it sits', 'Ceiling effect', 'Space note'], [
    ['Radar behind the ball', 'Garmin R10, Rapsodo MLM2PRO', '6–8.5 ft behind the ball', 'None', 'About 14–16 ft of depth with 8 ft of ball flight to the net'],
    ['Camera beside the ball', 'Square Golf, Foresight GC3, SkyTrak ST MAX', 'Next to the hitting area', 'None', 'GC3: PlayBetter suggests about 10 x 10 x 9 ft'],
    ['Overhead', 'Uneekor EYE XO2, Trackman iO', 'Mounted on the ceiling above the hitting area', 'Needs its mounting height', 'Trackman asks for your ceiling height when you order the iO'],
], 'Placement figures from maker specs and dealer guides cited in our reviews.')}
<p>Details for each unit are in our reviews of the {L('/launch-monitors/garmin-approach-r10-review/', 'Garmin R10')}, {L('/launch-monitors/rapsodo-mlm2pro-review/', 'Rapsodo MLM2PRO')}, {L('/launch-monitors/square-golf-launch-monitor-review/', 'Square Golf')} and {L('/launch-monitors/foresight-gc3-review/', 'Foresight GC3')}. For a short room, a camera beside the ball saves the depth a radar unit needs.</p>

<h2 id="checklist">Ceiling checklist before you buy</h2>
<ol>
<li>Lowest point above the hitting spot (beam, duct, light, track): ______ ft ______ in</li>
<li>Minus mat thickness: ______ in</li>
<li>Your height and swing plane, from the tool above: recommended ______ ft</li>
<li>Slow driver swing with a spotter: clears / does not clear</li>
<li>Projector or overhead unit position checked: yes / no</li>
</ol>
<p>Write the numbers down and take them with you when you compare {L('/golf-simulators/best-home-golf-simulators/', 'complete simulator packages')}; dealers ask for them.</p>

<h2 id="other-dims">Ceiling is one of three numbers</h2>
<p>Depth and width matter too. Shop Indoor Golf's ideal room is 14 ft wide, 18 ft deep and 10 ft high, while TruGolf's minimum is 10 ft wide, 12 ft deep and 9 ft high. Our {L('/guides/golf-simulator-room-size/', 'room size guide')} covers depth and width, and the {L('/guides/golf-simulator-cost/', 'cost guide')} shows what a build costs once the room fits. Garage builds have their own quirks, covered in {L('/guides/garage-golf-simulator-setup/', 'the garage setup guide')}.</p>
<div class="callout green"><b>Ready to shop?</b>Once you know your room fits, compare full packages in {L('/golf-simulators/best-home-golf-simulators/', 'the best home golf simulators')} or lower-cost builds in {L('/golf-simulators/best-budget-golf-simulators/', 'the best budget golf simulators')}.</div>

<h2 id="method">How we researched golf simulator ceiling height</h2>
{how_block('We compared published guidance from Trackman, TruGolf, BenQ, two US simulator dealers and MyGolfSpy, and used Shop Indoor Golf\'s height table for the tool. We have not measured swings ourselves. Checked December 10, 2026.')}
"""
    tail = sources(src_items(['tm_room', 'trugolf_room', 'sig_room', 'sig_support_room', 'pb_garage_ceiling', 'mgs_space', 'benq_space', 'io_gg', 'ce_irc', 'ce_boise', 'ce_clopay', 'ce_clopay_inst', 'ce_garaga', 'r10_faq', 'mlm_space']))
    rel = related([
        ('Golf simulator room size', 'Depth and width for each type of setup', '/guides/golf-simulator-room-size/'),
        ('Golf simulator cost', 'What a home build costs, tier by tier', '/guides/golf-simulator-cost/'),
        ('Best home golf simulators', 'Complete packages that fit real rooms', '/golf-simulators/best-home-golf-simulators/'),
        ('Home practice gear', 'Nets and putting mats for low ceilings', '/practice/'),
    ])
    desc = 'Golf simulator ceiling height: 9 ft is the workable minimum and 10 ft fits a full driver swing. Check your room by golfer height, mat and swing plane.'
    return 'golf-simulator-ceiling-height.html', page(
        url=URL, title='Golf Simulator Ceiling Height: How Much You Need (2026)', description=desc,
        h1='Golf Simulator Ceiling Height', lede='Nine feet is the workable minimum for most golfers and ten feet fits a full driver swing. Here is what makers and dealers publish, and how to check your own room.',
        crumbs=[('Home', '/'), ('Guides', '/guides/'), ('Ceiling height', URL)], hero_side=hero_side, body=body, tail=tail, faq=faq,
        schema_extra=[article_schema(URL, 'Golf Simulator Ceiling Height', desc)],
        toc=[('consensus', 'What sources say'), ('why', 'Why 10 feet'), ('by-height', 'By golfer height'), ('measure', 'Check your room'), ('low', 'Under 9 feet'), ('by-room', 'By room type'), ('lm-type', 'Launch monitor type'), ('checklist', 'Checklist'), ('other-dims', 'Depth and width'), ('faq', 'Questions'), ('sources', 'Sources')],
        extra_js=TOOL_JS, related=rel)
