import os
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
"""Shared facts with sources. Prices checked during research on 2026-12-10 unless noted."""
import json, html

S = json.load(open(os.path.join(DATA, 'schedule.json')))
LIVE = set(S['launch']) | {'/', '/launch-monitors/', '/golf-simulators/', '/simulator-room/', '/practice/', '/guides/',
                          '/about/', '/how-we-research/', '/affiliate-disclosure/', '/privacy-policy/', '/contact/'}

def L(url, text):
    """Link only to pages live at launch; later pages render as text until published (backfill)."""
    return f'<a href="{url}">{text}</a>'

def V(note):
    return f'<span class="verify">CẦN XÁC NHẬN: {html.escape(note)}</span>'

# Source URLs reused across pages
SRC = {
    'r10_manual': ('Garmin Approach R10 owner\'s manual', 'https://www8.garmin.com/manuals/webhelp/GUID-E2BBF6BE-4276-436F-B697-59ABEFD61933/EN-US/Approach_R10_OM_EN-US.pdf'),
    'r10_faq': ('Garmin Approach R10 FAQs and specs (PlayBetter help center)', 'https://help.playbetter.com/en-US/garmin-approach-r10-faqs-&-specs-36859'),
    'r10_toms': ("Tom's Guide: Garmin Approach R10 review", 'https://www.tomsguide.com/Garmin-approach-R10-review'),
    'r10_yahoo': ('Yahoo Tech: Garmin Approach R10 review (specs and space)', 'https://tech.yahoo.com/general/articles/garmin-approach-r10-launch-monitor-094500836.html'),
    'r10_9to5': ('9to5Toys: Garmin Approach R10 launch details', 'https://9to5toys.com/2021/07/08/garmin-approach-r10/'),
    'r10_target': ('Target: Approach R10 listing with 1-year membership bundle', 'https://target.com/p/garmin-approach-r10-golf-launch-monitor-indoor-simulator/-/A-94175456'),
    'r10_forum_short': ('Garmin Forums: "R10 distances seem off" owner thread', 'https://forums.garmin.com/outdoor-recreation/golf/f/approach-r10/271911/r10-distances-seem-off/1303916'),
    'r10_forum_gspro': ('Garmin Forums: R10 and third-party apps (GSPro support)', 'https://forums.garmin.com/outdoor-recreation/golf/f/approach-r10/331028/r10-working-with-app/1609399'),
    'awesome_garmin': ('Awesome Golf docs: Garmin Golf membership and Awesome Golf licences', 'https://insights.awesome-golf.com/reference/licenses/with-garmin-golf-subscription'),
    'pb_r10_space': ('PlayBetter: Garmin R10 space requirements', 'https://www.playbetter.com/blogs/golf/garmin-approach-r10-golf-simulator-space-requirements'),
    'golfcom_r50': ('GOLF.com: Garmin Approach R50 hands-on (mentions R10 value)', 'https://golf.com/gear/garmin-approach-r50-launch-monitor/?amp=1'),
    'mlm_space': ('Shop Indoor Golf: Rapsodo MLM2PRO specs and space requirements', 'https://shopindoorgolf.com/blogs/product-manuals-guides/rapsodo-mlm2pro-manuals-guides'),
    'ros_mlm': ('Rain or Shine Golf: MLM2PRO product specs', 'https://rainorshinegolf.com/products/rapsodo-mlm2pro-practice-package'),
    'pb_mlm_space': ('PlayBetter: Rapsodo MLM2PRO space requirements', 'https://www.playbetter.com/blogs/golf-simulator-space/rapsodo-mlm2pro-home-golf-simulator-space-requirements'),
    'ros_square': ('Rain or Shine Golf: Square Golf practice bundle specs', 'https://rainorshinegolf.com/products/square-golf-launch-monitor-practice-package'),
    'pb_square_space': ('PlayBetter: Square Golf space requirements', 'https://www.playbetter.com/blogs/golf-simulator-space/square-golf-launch-monitor-space-requirements'),
    'ros_omni': ('Rain or Shine Golf: Square Golf Omni', 'https://rainorshinegolf.com/products/square-golf-omni-launch-monitor'),
    'sig_placement': ('Shop Indoor Golf: launch monitor placement table', 'https://support.shopindoorgolf.com/en-US/launch-monitor-placement-1148576'),
    'stmax_sig': ('Shop Indoor Golf: SkyTrak ST MAX listing', 'https://shopindoorgolf.com/products/skytrak-golf-launch-monitor'),
    'stmax_lineup': ('Shop Indoor Golf: SkyTrak lineup (ST PRO vs ST MAX, SkyTrak+ status)', 'https://shopindoorgolf.com/collections/skytrak-golf-simulators?aff=160'),
    'stmax_golflink': ('GolfLink: SkyTrak ST Max review', 'https://golflink.com/equipment/skytrak-st-max-review-3579027'),
    'stmax_stymie': ('Stymie: SkyTrak ST MAX specs and subscription tiers', 'https://stymie.golf/launch-monitors/skytrak/st-max'),
    'mevo_pb': ('PlayBetter: FlightScope holiday pricing (Mevo Gen2, Mevo+)', 'https://www.playbetter.com/blogs/golf-tech-news/flightscope-golf-sale'),
    'mevo_fs': ('FlightScope: launch monitor comparison 2026 (Mevo Gen2, no subscription)', 'https://flightscope.com/blogs/blogs/best-golf-launch-monitor-comparison-2026'),
    'blp_bushnell': ('Bushnell Golf: Launch Pro subscriptions', 'https://www.bushnellgolf.com/launch-monitors/launch-pro'),
    'blp_ga': ('Golfers Authority: Bushnell Launch Pro vs GC3 (Sep 2026 plan changes)', 'https://golfersauthority.com/bushnell-launch-pro-vs-gc3/'),
    'blp_mgs': ('MyGolfSpy: Bushnell Circle B Launch Pro pricing', 'https://mygolfspy.com/news-opinion/why-the-new-bushnell-circle-b-launch-pro-series-has-me-confused/'),
    'r50_gm': ('Golf Monthly: Garmin R50 price and where to buy', 'https://www.golfmonthly.com/buying-advice/where-can-i-buy-the-garmin-r50-and-how-much-does-it-cost'),
    'r50_abt': ('Abt: Garmin Approach R50 listing (rebate pricing)', 'https://www.abt.com/Garmin-Approach-R50-Premium-Golf-Launch-Monitor-Simulator-0100254200/p/214838.html'),
    'r50_sea': ('Garmin press release via Seeking Alpha: Approach R50 launch', 'https://seekingalpha.com/pr/19911635-meet-the-garmin-approach-r50-the-only-portable-golf-launch-monitor-with-a-built-in-simulator'),
    'kit_troon': ('Troon shop: Full Swing KIT pricing', 'https://shop.troon.com/products/full-swing-kit-launch-monitor'),
    'kit_nbc': ('NBC Sports: Full Swing KIT launch', 'https://www.nbcsports.com/golf/news/full-swing-offering-kit-launch-monitor-studio-at-friendly-prices'),
    'xo2_uneekor': ('Uneekor: EYE XO2 product page', 'https://uneekor.com/en-je/products/eye-xo2-standalone'),
    'xo2_sig': ('Shop Indoor Golf: Uneekor EYE XO2 listing', 'https://shopindoorgolf.com/products/uneekor-eye-xo2'),
    'io_tm': ('Trackman: iO tech setup and subscription', 'https://www.trackman.com/golf/products/tech-setup'),
    'io_gg': ('Golf Galaxy: Trackman iO Home listing', 'https://www.golfgalaxy.com/p/trackman-io-home-golf-simulator-26traugolfwhm6kbojbbk/26traugolfwhm6kbojbbk'),
    'gc3_mgs_sub': ('MyGolfSpy: launch monitor subscriptions explained (reader notes on GC3 fees)', 'https://mygolfspy.com/news-opinion/launch-monitor-subscriptions-explained-what-you-pay-after-you-buy/'),
    'tm_room': ('Trackman blog: how much room for a golf simulator', 'https://www.trackman.com/blog/how-much-room-for-a-golf-simulator'),
    'sig_room': ('Shop Indoor Golf: key considerations for a simulator room', 'https://shopindoorgolf.com/blogs/helpful-articles-videos/key-considerations-for-building-a-golf-simulator-room'),
    'sig_support_room': ('Shop Indoor Golf support: space requirements for a golf simulator', 'https://support.shopindoorgolf.com/en-US/what-are-the-space-requirements-for-a-golf-simulator-1126560'),
    'trugolf_room': ('TruGolf: golf simulator room dimensions', 'https://trugolf.com/?p=976'),
    'mgs_space': ('MyGolfSpy: how much space you need for a golf simulator', 'https://mygolfspy.com/news-opinion/how-much-space-do-you-need-to-build-a-golf-simulator/'),
    'pb_garage_ceiling': ('PlayBetter: ceiling height for a garage golf simulator', 'https://www.playbetter.com/blogs/golf-simulator-space/ceiling-height-for-a-garage-golf-simulator-what-you-need-to-know-before-buying'),
    'benq_space': ('BenQ: measuring a golf simulator space', 'https://www.benq.com/en-au/golf-simulator-projector/knowledge/measure-the-space.html'),
}

def src(*keys, note=''):
    return [(SRC[k][0], SRC[k][1], '') for k in keys]
SRC.update({
    'mlm_pb': ('PlayBetter: Rapsodo MLM2PRO listing (membership tiers)', 'https://www.playbetter.com/products/rapsodo-mlm2pro'),
    'mlm_pb_sale': ('PlayBetter: Rapsodo MLM2PRO sale listing', 'https://www.playbetter.com/collections/golf-simulators/products/rapsodo-mlm-2-pro-golf-launch-monitor-simulator'),
    'mlm_awesome': ('Awesome Golf docs: MLM2PRO needs Rapsodo Premium to connect', 'https://insights.awesome-golf.com/docs/reference/licenses/with-rapsodo-mlm2pro-premium'),
    'lm1_golfcom': ('GOLF.com: Shot Scope LM1, five metrics for $199', 'https://golf.com/gear/launch-monitor-provides-5-crucial-swing-metrics-199/'),
    'lm1_carls': ("Carl's Golfland: Shot Scope LM1 listing (no subscription)", 'https://www.carlsgolfland.com/shot-scope-lm1-launch-monitor'),
    'lm1_gm': ('Golf Monthly: Shot Scope LM1 review vs a GC3', 'https://www.golfmonthly.com/reviews/golf-tech-and-training-aids/shot-scope-lm1-launch-monitor-review'),
    'sq_sig_review': ('Shop Indoor Golf: Square Golf review (credits model, missing metrics)', 'https://shopindoorgolf.com/blogs/news/square-golf-launch-monitor-is-it-worth-it'),
    'sq_pb': ('PlayBetter: Square Golf listing (credits, third-party software)', 'https://www.playbetter.com/products/square-golf-simulator-launch-monitor?ghref=2301%3A1334338'),
    'sq_sig': ('Shop Indoor Golf: Square Golf listing (battery, price)', 'https://shopindoorgolf.com/products/square-golf-launch-monitor'),
    'gc3_slick': ('Slickdeals: GC3 bundle at $3,999 on Amazon (30-day Foresight+ trial)', 'https://slickdeals.net/f/20154747-foresight-sports-gc3-golf-launch-monitor-and-rangefinder-bundle-3999'),
    'gc3_pb_update': ('PlayBetter: Foresight and Bushnell product line updates (GC3, GC3S)', 'https://playbetter.com/blogs/golf/foresight-sports-and-bushnell-golf-product-updates'),
    'gc3_bb': ('Best Buy: Foresight GC3 Link bundle list price', 'https://www.bestbuy.com/product/foresight-sports-gc3-link-enabled-w-pro-x3-link-rangefinder-golf-launch-monitor-bundle-black/J3R858W95T'),
})
SRC['lm1_fj'] = ('Fairway Jockey: Shot Scope LM1 listing (3.5-inch display)', 'https://fairwayjockey.com/collections/all-products-minus-gift-cards/products/lm1-launch-monitor')
