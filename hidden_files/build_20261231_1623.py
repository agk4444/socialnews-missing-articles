#!/usr/bin/env python3
"""Feed refresh 2026-12-31 16:23 ET: add Fujitsu quantum + Kucherov suspension;
drop Saudi Houthi missile + UN Lebanon mission (10-item cap)."""
import json, os, re, time, uuid
from email.utils import formatdate

REPO = os.path.expanduser('~/workspace/socialnews-missing-articles')
os.chdir(REPO)

FUJITSU_TITLE = "Fujitsu to invest $1.85 billion in quantum computing over five years to build Japan's own supply chain"
KUCHEROV_TITLE = "Lightning suspend reigning NHL MVP Nikita Kucherov without pay and say they will trade him"

FUJITSU_IMG = 'https://agk4444.github.io/socialnews-missing-articles/images/fujitsu-quantum-computing-2026.jpg'
KUCHEROV_IMG = 'https://agk4444.github.io/socialnews-missing-articles/images/kucherov-lightning-suspension-2026.jpg'

TECH = 'https://news-api.apple.com/sections/c8364921-0dce-3c18-89d2-3bf4dbf35aff'
SPORTS = 'https://news-api.apple.com/sections/5d2484dc-3f28-3223-a64a-730880935a5d'
MAIN = 'https://news-api.apple.com/sections/2147dbfd-016c-39a4-b448-2ac510ada05c'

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
    # esc() turns the &amp;quot; in the img tag into &amp;amp;quot; -- fix back:
    desc = desc.replace('&amp;amp;quot;', '&amp;quot;')
    return ('<item><author>25</author><title> %s </title>%s'
            '<autopostToMastodon> on </autopostToMastodon>%s'
            '<jetpackmsg> %s %s </jetpackmsg>'
            '<guid isPermaLink="false">%s</guid><pubDate>%s</pubDate>'
            '<description>%s</description></item>') % (
        title, cat_xml, sec_xml, title, hashtags, guid, pub, desc)

fujitsu_paras = [
    "<strong>Tokyo, Dec 31 (SocialNews.XYZ)</strong> -- Fujitsu plans to invest 300 billion yen, about $1.85 billion, in quantum computing over the five fiscal years starting in 2027, President Takahito Tokita told Nikkei in an interview published on Thursday, in Japan's biggest corporate bet yet on building a home-grown quantum industry.",
    "The money will go to research and development, manufacturing equipment and hiring specialist staff, covering hardware, software and the supply chains quantum machines depend on. Tokita said the aim is to build a domestic technology base so Japan does not have to rely on foreign-controlled core technologies as the United States and China race for leadership in the field.",
    "Fujitsu is not starting from scratch. Working with RIKEN, Japan's government-backed research institute, it launched its first quantum computer in 2023 and unveiled a 256-qubit superconducting machine in 2025. Its public roadmap calls for a machine with more than 1,000 qubits by the end of fiscal 2026 and one with more than 10,000 qubits by fiscal 2030, with 1,000 logical qubits targeted by fiscal 2035.",
    "The commercial payoff is further out. Fujitsu has set quantum revenue targets of 50 billion yen by fiscal 2030 and 300 billion yen by fiscal 2035, and says the business will become profitable only after 2030. The 300 billion yen plan sits inside a much larger long-term budget of about 3 trillion yen that Fujitsu has set aside for emerging growth areas, including quantum computing and artificial intelligence, through fiscal 2035.",
    "The announcement lands a week after Prime Minister Sanae Takaichi's cabinet approved a five-year public-private investment roadmap targeting 160 trillion yen across 17 strategic industries, including quantum devices alongside semiconductors and physical AI. Tokita has also asked the government to help create demand through research grants and public purchasing. NEC withdrew from quantum hardware development in March, leaving Fujitsu as Japan's leading domestic developer of quantum computers -- but the hardest problems, error correction above all, remain unsolved at scale, and the five-year figure is a corporate commitment, not a guarantee of leadership.",
]

kucherov_paras = [
    "<strong>Tampa, Dec 31 (SocialNews.XYZ)</strong> -- The Tampa Bay Lightning have suspended reigning NHL most valuable player Nikita Kucherov without pay and told him to stay away from the team until a trade can be arranged, general manager Julien BriseBois announced on Wednesday.",
    "\"Nikita Kucherov's recent behavior has fallen short of the standards our organization has established,\" BriseBois said in a statement. \"As a result, he has been suspended without pay and has been instructed to remain away from the team until a suitable trade can be arranged.\" BriseBois said the decision was solely his, and did not disclose details of the behaviour behind it.",
    "The suspension followed a heated exchange between Kucherov and head coach Jon Cooper on the bench during Tuesday's 5-4 shootout loss to the Nashville Predators, when Kucherov appeared not to want to take part in the shootout. Cooper said on Thursday that there was no rift between Kucherov and the coaching staff, and BriseBois said the decision went beyond whatever happened on Tuesday.",
    "Kucherov, 33, requested a trade on October 25 after contract extension talks that began in October 2025 failed to gain traction. BriseBois responded at the time that the Lightning had \"unequivocally no intention\" of trading him, but said on Wednesday that going forward, keeping him for the rest of the season was no longer a scenario available to the team. Kucherov's agent, Dan Milstein, said the Lightning have given him permission to speak with other clubs, and the NHL Players' Association said it is reviewing whether Kucherov can be suspended without pay while being told to stay away.",
    "The stakes are high for both sides. Kucherov is a two-time Stanley Cup winner and the franchise's all-time leading scorer, and he leads the Lightning with 42 points -- 13 goals and 29 assists -- in 33 games this season. He is in the final season of an eight-year, $76 million contract signed in 2018, worth $9.5 million a year against the salary cap, and can become an unrestricted free agent on July 1, 2027. His contract includes a modified no-trade clause allowing him to submit a list of 10 approved destinations.",
    "The trade deadline is March 1, giving the Lightning two months to find a deal. Tampa Bay, 20-14-6, has lost five straight and is ravaged by injuries, and BriseBois said the market would decide: \"If the market has a proposal for me that I believe is in the best interest of the Lightning, then we'll capitalize on that opportunity. If not, we'll wait it out.\"",
]

item1 = make_item(FUJITSU_TITLE, ['Top', 'Technology'], [TECH, MAIN],
                  '#Fujitsu #QuantumComputing #Japan #Technology #socialnewsxyz',
                  FUJITSU_IMG, fujitsu_paras)
item2 = make_item(KUCHEROV_TITLE, ['Top', 'Sports'], [SPORTS, MAIN],
                  '#Kucherov #Lightning #NHL #Hockey #socialnewsxyz',
                  KUCHEROV_IMG, kucherov_paras)

with open('missing.xml', encoding='utf-8') as f:
    text = f.read()

drops = ['Saudi air defences intercept Houthi missile fired at Riyadh after tower evacuation warning',
         'UN peacekeeping mission in Lebanon ends after 48 years as troops begin year-long withdrawal']
# Drop the two oldest items: remove whole <item>...</item> blocks containing them.
blocks = re.findall(r' *<item>.*?</item>\n?', text, re.S)
assert len(blocks) == 10, 'expected 10 item blocks, found %d' % len(blocks)
kept_blocks, dropped = [], []
for b in blocks:
    if any(d in b for d in drops):
        dropped.append(b)
    else:
        kept_blocks.append(b)
assert len(dropped) == 2, 'expected to drop 2 blocks, dropped %d' % len(dropped)
# Rebuild: everything before the first item block + kept blocks + everything after the last.
first = text.index(blocks[0])
last_end = text.index(blocks[-1]) + len(blocks[-1])
text = text[:first] + ''.join(kept_blocks) + text[last_end:]

# Insert the two new items right after the <channel> line.
idx = text.index('<channel>') + len('<channel>')
text = text[:idx] + '\n    ' + item1 + '\n    ' + item2 + text[idx:]

with open('missing.xml', 'w', encoding='utf-8') as f:
    f.write(text)

# seen-titles.json
with open('seen-titles.json', encoding='utf-8') as f:
    seen = json.load(f)
for t in (FUJITSU_TITLE, KUCHEROV_TITLE):
    assert t not in seen['titles'], 'duplicate seen title: %s' % t
    seen['titles'].append(t)
seen['count'] = len(seen['titles'])
with open('seen-titles.json', 'w', encoding='utf-8') as f:
    json.dump(seen, f, indent=2, ensure_ascii=False)
    f.write('\n')

# Step 5a: delete dropped story's image + metadata (only the Houthi one has repo files).
for p in ['images/houthi-missile-riyadh-2026.jpg',
          'media-generation-houthi-missile-riyadh-2026-1798727610.json']:
    if os.path.exists(p):
        os.remove(p)
        print('deleted', p)

print('new count in seen-titles:', seen['count'])
print('done')
