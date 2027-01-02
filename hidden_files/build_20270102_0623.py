#!/usr/bin/env python3
"""Feed refresh 2027-01-02 06:23 ET -- STAGED, NOT APPLIED (execution-risk
flag tripped on this run's first exec: git log/status in the repo. Per
standing practice for blocked runs, this script stages the verified update
for the next unblocked run or Gopi's tap: run
`python3 hidden_files/build_20270102_0623.py` from the repo root, then
commit + push + verify as usual.

Add: US embassies in Riyadh and Baghdad hit by drone strikes as Iran
retaliates + South Korea bets $3.5 billion on frontier AI in 2027 push.
Drop for the 10-item cap: JetBlue Fort Lauderdale nose-gear landing +
Medicaid work requirements (both already imported as site posts; dropping
from the feed only).

Gap-check summary (this run):
- ADDED: US embassies Riyadh/Baghdad drone strikes (not in seen-titles;
  site searches "Riyadh embassy" and "Baghdad embassy" found no story on
  the attacks. Lookalikes read in full: site post 7984594 is only an AP
  video embed of smoke over Baghdad, and 7984531 is the India advisory
  for nationals -- neither reports the embassy attacks. Confirmed by AP
  (via TBS), AFP (via The Times), WSJ, France 24, NBC: Riyadh compound
  hit at least twice (AFP diplomats: three times), fire, no casualties
  reported, compound mostly empty on the weekend; Baghdad Green Zone
  embassy hit five times, air defences engaged; Saudi Arabia intercepted
  2 ballistic missiles toward Riyadh and 7 toward Al-Kharj; US travel
  advisories raised to Level 4; no group claimed responsibility. AI
  illustration (diplomatic quarter at dawn, smoke in distance, no people,
  no text) -- no on-topic site photo exists; the Baghdad video post's
  thumbnail is a YouTube still, not a usable site photo.)
- ADDED: South Korea frontier AI push (not in seen-titles; site searches
  "South Korea AI strategy", "South Korea physical AI", "frontier AI
  Korea" and "Bae Kyung-hoon" found nothing on it. Confirmed by Korea
  JoongAng Daily / Asia Business Daily via issuepick/breakingai and the
  ministry's New Year address: Dec 30 approval of a public-private
  Frontier AI company, state 4.645 trillion won (~$3.5B) in 2027, launch
  by July 2027, 2,000 Vera Rubin GPUs; Jan 1 address by Bae Kyung-hoon
  pledging physical-AI world leadership, AI universities 18 -> 67, SEED
  projects. AI illustration (Seoul skyline + data centre + robot arm, no
  people, no text) -- no on-topic site photo exists.)
- REJECTED (already on site): Greece under-15 social media ban (site
  posts 7983498 Jan 1 and 7978365 Dec 30 video); Kashmir avalanches,
  toll 72 (7984191, rejected again in the 01:23 run); US-Israel strikes
  on Iran incl. MOAB/Fordow (IANS posts, per Jan 1 memory); Trump Canada
  auto tariffs 35% (7981902); UK smoking ban (7982474); Anthropic
  Sift/Claude data sharing (seen-titles: "Anthropic removes hidden device
  check from Claude Desktop after privacy backlash"); China AI law
  (7975751); Rose Bowl / Rose Parade postponement (seen-titles:
  "Powerful storm forces first-ever weather postponement of California's
  Rose Parade"); California storm (seen-titles); Gaza New Year strikes
  (7983870); DR Congo humanitarian pause + Sulawesi floods (rejected in
  the 05:23 run, already in seen-titles); Storm Eric (seen-titles);
  Newsom death-row commutations block (7982995); Virginia cyber
  emergency (7981890); Chinese cars ban signing (seen-titles: "Trump
  signs law banning Chinese cars from US roads until at least 2042");
  Woolworths cyberattack (seen-titles). Telugu check: Sabarimala pilgrims
  crash (7 dead, AP road crash -- routine IANS territory, not major
  enough to displace either add); NHRC egg-racket notice (follow-up to
  the oocyte racket already covered); AP steamed-rice pilot (local).
- TRENDS checked: Google Trends Jan 2 led by "why did the U.S. attack
  cuba" and Iran (both already on site), Rose Bowl (in seen-titles);
  "andy cohen", "gta 6 hidden update", "spider man brand new day",
  "james pearce jr" are fluff/sports, none major/newsworthy. X/Turkey
  trends dominated by Iran/Mashhad/Tel Aviv. No other major trend
  qualified.
- Re-verified kept items: all 10 live items are <24h old and still
  accurate; none superseded, corrected or withdrawn. No staleness drops.
- Images: us-embassies-riyadh-baghdad-drone-strikes-2027.jpg and
  south-korea-frontier-ai-2027.jpg already generated into images/ and
  viewed (2048x1152, 16:9, on-topic, no people, no text).

DRY RUN: `DRY_RUN=1 python3 hidden_files/build_20270102_0623.py` builds
and validates the two new item fragments only (XML parses, no literal
<p> in descriptions, escaped &lt;p&gt; present, word counts) and touches
no repo files.
"""
import json, os, re, time, uuid
from email.utils import formatdate

REPO = os.path.expanduser('~/workspace/socialnews-missing-articles')
DRY_RUN = os.environ.get('DRY_RUN') == '1'

EMB_TITLE = "US embassies in Riyadh and Baghdad hit by drone strikes as Iran retaliates"
KOR_TITLE = "South Korea bets $3.5 billion on frontier AI in 2027 push"

EMB_IMG = 'https://agk4444.github.io/socialnews-missing-articles/images/us-embassies-riyadh-baghdad-drone-strikes-2027.jpg'
KOR_IMG = 'https://agk4444.github.io/socialnews-missing-articles/images/south-korea-frontier-ai-2027.jpg'

MAIN = 'https://news-api.apple.com/sections/2147dbfd-016c-39a4-b448-2ac510ada05c'
TECH = 'https://news-api.apple.com/sections/c8364921-0dce-3c18-89d2-3bf4dbf35aff'

def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def desc_html(img, title, paras):
    img_tag = ("<img src='%s' class='aligncenter size-full' "
               "alt=&amp;quot;%s&amp;quot; title=&amp;quot;%s&amp;quot; />" % (img, title, title))
    body = ''.join('<p>%s</p>' % p for p in paras)
    return img_tag + body + '<p>Source: AI Generated</p>'

def make_item(title, cats, sections, hashtags, img, paras):
    guid = 'http://specpals.com/html_parser/ians_download.php?param=missing-%s' % uuid.uuid4()
    pub = formatdate(time.time(), usegmt=True)
    cat_xml = ''.join('<category> %s </category>' % c for c in cats)
    sec_xml = ''.join('<applesection>%s</applesection>' % s for s in sections)
    desc = esc(desc_html(img, title, paras))
    desc = desc.replace('&amp;amp;quot;', '&amp;quot;')
    return ('<item><author>25</author><title> %s </title>%s'
            '<autopostToMastodon> on </autopostToMastodon>%s'
            '<jetpackmsg> %s %s </jetpackmsg>'
            '<guid isPermaLink="false">%s</guid><pubDate>%s</pubDate>'
            '<description>%s</description></item>') % (
        title, cat_xml, sec_xml, title, hashtags, guid, pub, desc)

emb_paras = [
    "<strong>Riyadh, Jan 2 (SocialNews.XYZ)</strong> -- Drones struck the United States embassy in Riyadh at least twice on Saturday, setting part of the compound on fire, as Iran's retaliation for renewed American and Israeli strikes spread to United States diplomatic missions across the Gulf, officials and diplomats said. There were no immediate reports of casualties at the compound, which was mostly empty in the middle of the Saudi weekend.",
    "Western diplomats told AFP the Riyadh compound was hit three times, and witnesses reported a plume of smoke over the Diplomatic Quarter, the gated district that houses most foreign missions in the Saudi capital. Saudi Arabia's Defence Ministry said its air defences had intercepted two ballistic missiles launched by Iran towards Riyadh, and later said seven more had been destroyed on their way to Al-Kharj, south-east of the capital, where Prince Sultan Air Base hosts American forces.",
    "In Baghdad, the United States embassy in the Green Zone came under five drone attacks on Saturday morning, Iraqi security officials said, and the embassy's air defences engaged the drones. It was not immediately clear whether any of the drones struck the compound or who launched them, and Iraq closed its airspace for 24 hours. No group has claimed responsibility for either attack, and it is not yet established whether Iran or Iran-backed groups in Iraq and Yemen carried them out, though Iranian media claimed pro-Iranian armed groups were behind the strikes.",
    "The attacks followed a fresh wave of American and Israeli strikes across Iran that began on Friday, targeting senior officials, military installations and nuclear facilities, including the Fordow enrichment site. Iran answered with waves of missiles and drones aimed at Israel and at American military and diplomatic sites in at least six neighbouring countries. One Indian national was killed in Dubai when debris from an intercepted projectile fell on a home, and Israel's ambulance service said it treated 40 people injured while seeking shelter.",
    "Washington raised its travel advisories to Level 4, the highest warning, for Saudi Arabia, the United Arab Emirates, Bahrain, Jordan and Qatar, urging Americans not to travel there, and embassy staff across Saudi Arabia were told to shelter in place. Saturday's strike was the second attack on the Riyadh embassy compound in this war: on March 3, 2026, two drones hit the compound and caused a limited fire and material damage, with no injuries reported. Saudi Arabia condemned the attacks and reserved the right to respond, calling them a flagrant violation of international law, while the scale of the damage in Riyadh and Baghdad was still being assessed.",
]

kor_paras = [
    "<strong>Seoul, Jan 2 (SocialNews.XYZ)</strong> -- South Korea will spend about $3.5 billion this year to build a homegrown frontier artificial intelligence company, betting that the next generation of globally competitive AI can be developed at home rather than rented from abroad.",
    "The Ministry of Science and ICT approved the plan on December 30, creating a public-private company to develop advanced AI models, with the state putting in 4.645 trillion won (about $3.5 billion) in 2027 through the Korea Development Bank and private investors contributing at least as much. The company is targeted to launch by July. Private investors must own more than 70 percent of the venture, the public stake must stay below 30 percent, and applicants must show they can start building a model with at least two trillion parameters, backed by data and computing power including 10,000 of Nvidia's next-generation Vera Rubin graphics processors.",
    "The government will supply 2,000 Vera Rubin chips to the venture, computing power equivalent to about 8,000 of Nvidia's current B200 chips, as part of a 2027 government allocation of 33,000 B200 equivalents. Applications open from December 31 to March 30, with a briefing on January 7 and evaluation in early April, and the first results are expected in late 2027 or the first half of 2028. The initial goal is a model competitive with the world's best open-weight systems, followed over the longer term by models that can stand alongside the top tier of both open and closed systems.",
    "The investment was the centrepiece of Deputy Prime Minister and Science Minister Bae Kyung-hoon's New Year address on January 1, in which he also set a goal of making South Korea the world leader in physical AI, the category covering robots, autonomous vehicles and other AI systems that operate in the physical world. The government will localise core physical AI technologies and push demonstrations at industrial sites, rapidly develop a domestically built AI model specialised for security threats, and use a new AI Data Center Special Act to speed construction of data centres and draw private investment.",
    "Bae also pledged to expand the number of AI-centred universities from 18 to 67 this year, to fund a record slate of basic research projects, and to move seven flagship science efforts known as SEED projects towards commercial use, including small modular reactors, fusion power and a domestically built 100-qubit quantum computer. The ministry framed the push as an answer to the risks of leaning too heavily on foreign AI: high usage fees for frontier models and restrictions on access. Whether a state-backed venture can catch the world's best-funded labs will be the test of a plan that puts public money behind a private company the government does not control.",
]

item1 = make_item(EMB_TITLE, ['Top', 'International'], [MAIN],
                  '#Riyadh #Baghdad #USEmbassy #Iran #socialnewsxyz',
                  EMB_IMG, emb_paras)
item2 = make_item(KOR_TITLE, ['Top', 'Technology'], [TECH, MAIN],
                  '#SouthKorea #FrontierAI #PhysicalAI #AI #socialnewsxyz',
                  KOR_IMG, kor_paras)

# --- fragment validation (runs in both modes, touches no repo files) ---
import xml.etree.ElementTree as ET
for label, item in (('embassy', item1), ('korea', item2)):
    # File-level check (what grep -c '<p>' missing.xml enforces): the raw
    # item string must contain no literal <p> anywhere -- body paragraphs
    # live only as escaped &lt;p&gt; inside the description text node.
    assert '<p>' not in item, '%s: literal <p> in raw item' % label
    assert '&lt;p&gt;' in item, '%s: no escaped body paragraphs' % label
    assert item.count('&lt;p&gt;') == item.count('&lt;/p&gt;'), '%s: unbalanced paragraphs' % label
    root = ET.fromstring(item)
    desc_el = root.find('description')
    assert len(list(desc_el)) == 0, '%s: literal child elements in description' % label
    desc = desc_el.text
    assert desc.count('<p>') == desc.count('</p>'), '%s: unbalanced decoded paragraphs' % label
    assert 'Source: AI Generated' in desc, '%s: missing Source line' % label
    assert '<!--' not in desc, '%s: HTML comment in description' % label
    assert root.find('author').text == '25'
    assert root.find('guid').get('isPermaLink') == 'false'
    print(label, 'OK; words:',
          sum(len(p.split()) for p in (emb_paras if label == 'embassy' else kor_paras)))

if DRY_RUN:
    print('DRY RUN only -- no repo files touched')
    raise SystemExit(0)

os.chdir(REPO)

with open('missing.xml', encoding='utf-8') as f:
    text = f.read()

drops = ["JetBlue flight lands without nose gear at Fort Lauderdale, five taken to hospital",
         "Medicaid work requirements take effect as 12 states begin enforcement"]
blocks = re.findall(r' *<item>.*?</item>\n?', text, re.S)
assert len(blocks) == 10, 'expected 10 item blocks, found %d' % len(blocks)
kept_blocks, dropped = [], []
for b in blocks:
    if any(d in b for d in drops):
        dropped.append(b)
    else:
        kept_blocks.append(b)
assert len(dropped) == 2, 'expected to drop 2 blocks, dropped %d' % len(dropped)
first = text.index(blocks[0])
last_end = text.index(blocks[-1]) + len(blocks[-1])
text = text[:first] + ''.join(kept_blocks) + text[last_end:]

idx = text.index('<channel>') + len('<channel>')
text = text[:idx] + '\n    ' + item1 + '\n    ' + item2 + text[idx:]

with open('missing.xml', 'w', encoding='utf-8') as f:
    f.write(text)

with open('seen-titles.json', encoding='utf-8') as f:
    seen = json.load(f)
for t in (EMB_TITLE, KOR_TITLE):
    assert t not in seen['titles'], 'duplicate seen title: %s' % t
    seen['titles'].append(t)
seen['count'] = len(seen['titles'])
with open('seen-titles.json', 'w', encoding='utf-8') as f:
    json.dump(seen, f, indent=2, ensure_ascii=False)
    f.write('\n')

# Step 5a: delete dropped stories' images (no remaining item references
# either image) and their media-generation metadata jsons.
for p in ['images/jetblue-fort-lauderdale-nose-gear-2027.jpg',
          'images/medicaid-work-requirements-2027.jpg',
          'images/media-generation-jetblue-fort-lauderdale-nose-gear-2027-1798867711.json',
          'images/media-generation-medicaid-work-requirements-2027-1798871736.json',
          'images/media-generation-jetblue-fort-lauderdale-nose-g-0-bd0d2870-1763-4873-b687-de2734b602ff.jpg']:
    if os.path.exists(p):
        os.remove(p)
        print('deleted', p)
    else:
        print('not present', p)

print('new count in seen-titles:', seen['count'])
print('done')
