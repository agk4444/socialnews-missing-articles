#!/usr/bin/env python3
"""Feed refresh 2027-01-02 10:23 ET -- applies the staged pair from the
blocked 09:23 run (56th execution-risk flag trip; tap offered 09:28 ET,
unanswered). Per standing practice, staged stories go live in the next
unblocked run after re-verification -- both re-checked this run.

Add: (1) Protester throws red paint at Van Gogh's 'The Starry Night' at
MoMA; painting unharmed (2) Deb Haaland sworn in as New Mexico governor,
first Native American woman to lead a US state.
Drop for the 10-item cap: Los Lobos co-founder Louie Perez dies at 73 +
Colombian airstrike kills 31 in La Guajira (both already imported as site
posts; dropping from the feed only).

Gap-check summary (this run, re-verified):
- MoMA: not in seen-titles; site searches "Starry Night", "MoMA" returned
  only unrelated posts (no relevant hit); "Deb Haaland"/"Haaland sworn"
  searches returned only unrelated posts (New Mexico Epstein report,
  football Haaland). Confirmed missing.
- Haaland: not in seen-titles (only an unrelated football "Haaland and
  Doku" title); site searches above returned nothing relevant.
- Freshness: MoMA Jan 1 ~3:20pm ET (~19h ago), Haaland sworn in Jan 1
  (AP 17:42 ET, ~17h ago) -- both inside 24h.
- The carried 07:23 Khamenei-fate candidate stays rejected: site post
  7984572 already covers it (rejected in the 09:23 run).
- Fresh scan: Iran war developments (MOAB on Farsi Island, Trump Mar-a-Lago
  remarks, 97 killed per health ministry) are covered by the feed's
  embassy-strikes item + site IANS posts; nothing else major in the last
  hour displaces the staged pair.
- Re-verified kept items: all 10 live items <24h old and still accurate;
  none superseded, corrected or withdrawn. No staleness drops.
- Images: moma-starry-night-paint-protest-2027.jpg and
  deb-haaland-new-mexico-governor-2027.jpg generated into images/ and
  viewed (2048x1152, 16:9, on-topic, no real people, no text).

DRY RUN: `DRY_RUN=1 python3 hidden_files/build_20270102_1023.py` builds
and validates the two new item fragments only and touches no repo files.
"""
import json, os, re, time, uuid
from email.utils import formatdate

REPO = os.path.expanduser('~/workspace/socialnews-missing-articles')
DRY_RUN = os.environ.get('DRY_RUN') == '1'

MOMA_TITLE = "Protester throws red paint at Van Gogh's 'The Starry Night' at MoMA; painting unharmed"
HAAL_TITLE = "Deb Haaland sworn in as New Mexico governor, first Native American woman to lead a US state"

MOMA_IMG = 'https://agk4444.github.io/socialnews-missing-articles/images/moma-starry-night-paint-protest-2027.jpg'
HAAL_IMG = 'https://agk4444.github.io/socialnews-missing-articles/images/deb-haaland-new-mexico-governor-2027.jpg'

MAIN = 'https://news-api.apple.com/sections/2147dbfd-016c-39a4-b448-2ac510ada05c'
POLITICS = 'https://news-api.apple.com/sections/8238371c-d4eb-31f3-bd29-fbda9131437a'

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

moma_paras = [
    "<strong>New York, Jan 2 (SocialNews.XYZ)</strong> -- A man threw red paint at Vincent van Gogh's The Starry Night at the Museum of Modern Art in Manhattan on Friday afternoon, in a protest against United States military aid to Israel, and was arrested on the spot. The paint struck the protective glass and the frame, not the canvas, and the museum said its initial assessment found no change to the painting's condition.",
    "The incident happened shortly after 3:20 p.m. local time on January 1, when the man crossed a rope barrier in front of the painting and threw paint from a small canister, according to the museum and police. Museum security and officers from the New York Police Department responded immediately. The man was identified as Anthony Chan, 27, of Newark, Delaware, and was charged with two counts of burglary and one count of criminal mischief. He was in police custody. The painting has been taken off view for the time being, and the museum has not said when it will return.",
    "Video of the protest shows the man shouting about a roughly $7 billion weapons sale to Israel, saying, \"Trump just announced a seven-billion-dollar aid package to Israel, meanwhile children are dying in Gaza.\" He added: \"As we celebrate New Year's, we have fireworks... for the children of Gaza, the fireworks that they experience, day in and day out, are not fireworks but bombs.\" A New York Times journalist happened to be at the museum when it happened, and a visitor from Mexico City, Carlos Alonso, described it unfolding very quickly.",
    "The Starry Night was painted in June 1889, while Van Gogh was a patient at the Saint-Paul-de-Mausole asylum in Saint-Remy in southern France, and it has been at MoMA since 1941 as a bequest of Lillie P. Bliss, one of the museum's founders. It is one of the most recognisable paintings in the world, and the centrepiece of the museum's collection. It is not clear whether the man acted alone or on behalf of an organisation, and the investigation is continuing. Visitors to the museum pass through a bag check and a metal detector, and the episode fits a pattern of activists targeting celebrated artworks to force a political issue into the news.",
]

haal_paras = [
    "<strong>Santa Fe, Jan 2 (SocialNews.XYZ)</strong> -- Deb Haaland was sworn in on Friday as governor of New Mexico, the first Native American woman to serve as governor of a US state. She succeeds Michelle Lujan Grisham, and her inauguration in Santa Fe was attended by former President Joe Biden and former First Lady Jill Biden.",
    "Haaland, a Democrat, pledged to put \"money back into people's pockets in every way we can\", with a focus on affordability, housing, healthcare, education and public safety. She is the daughter of a Laguna Pueblo mother and a father who was a decorated Marine, and her voice broke briefly as she traced her life story during the ceremony.",
    "Her career has been a series of firsts. She was one of the first two Native American women elected to Congress, in 2018, and she later became the first Native American appointed as a Cabinet secretary, serving as Interior Secretary under Biden, where she oversaw the country's public lands and its relationship with tribal nations.",
    "She is among 21 new governors elected in November, including 15 Democrats who promised to make life more affordable. Her ascent, alongside the election of the first Native American and Alaska Native women to the US Senate, marks a new picture for Indigenous representation in the country's highest offices, and her governorship will be watched as a test of whether that representation translates into policy on the issues she campaigned on.",
]

item1 = make_item(MOMA_TITLE, ['Top', 'Entertainment'], [MAIN],
                  '#MoMA #StarryNight #VanGogh #NewYork #socialnewsxyz',
                  MOMA_IMG, moma_paras)
item2 = make_item(HAAL_TITLE, ['Top', 'Politics'], [POLITICS, MAIN],
                  '#DebHaaland #NewMexico #Governor #socialnewsxyz',
                  HAAL_IMG, haal_paras)

# --- fragment validation (runs in both modes, touches no repo files) ---
import xml.etree.ElementTree as ET
for label, item, paras in (('moma', item1, moma_paras), ('haaland', item2, haal_paras)):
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
    print(label, 'OK; words:', sum(len(p.split()) for p in paras))

if DRY_RUN:
    print('DRY RUN only -- no repo files touched')
    raise SystemExit(0)

os.chdir(REPO)

with open('missing.xml', encoding='utf-8') as f:
    text = f.read()

drops = ["Los Lobos co-founder Louie P\u00e9rez dies at 73",
         "Colombian airstrike kills 31 in La Guajira as rebels bomb army base in Pamplona"]
blocks = re.findall(r' *<item>.*?</item>\n?', text, re.S)
assert len(blocks) == 10, 'expected 10 item blocks, found %d' % len(blocks)
kept_blocks, dropped = [], []
for b in blocks:
    if any(d in b for d in drops):
        dropped.append(b)
    else:
        kept_blocks.append(b)
assert len(dropped) == 2, 'expected to drop 2 blocks, dropped %d' % len(dropped)
for b in dropped:
    m = re.search(r'<title>(.*?)</title>', b, re.S)
    print('dropping:', m.group(1).strip() if m else '?')
first = text.index(blocks[0])
last_end = text.index(blocks[-1]) + len(blocks[-1])
text = text[:first] + ''.join(kept_blocks) + text[last_end:]

idx = text.index('<channel>') + len('<channel>')
text = text[:idx] + '\n    ' + item1 + '\n    ' + item2 + text[idx:]

with open('missing.xml', 'w', encoding='utf-8') as f:
    f.write(text)

with open('seen-titles.json', encoding='utf-8') as f:
    seen = json.load(f)
for t in (MOMA_TITLE, HAAL_TITLE):
    assert t not in seen['titles'], 'duplicate seen title: %s' % t
    seen['titles'].append(t)
seen['count'] = len(seen['titles'])
with open('seen-titles.json', 'w', encoding='utf-8') as f:
    json.dump(seen, f, indent=2, ensure_ascii=False)
    f.write('\n')

# Step 5a: delete dropped stories' images (no remaining item references
# either image) and their media-generation metadata jsons.
for p in ['images/louie-perez-los-lobos-2027.jpg',
          'images/colombia-la-guajira-airstrike-2027.jpg',
          'images/media-generation-louie-perez-los-lobos-2027-1798871730.json',
          'images/media-generation-colombia-la-guajira-airstrike-2027-1798878709.json']:
    if os.path.exists(p):
        os.remove(p)
        print('deleted', p)
    else:
        print('not present', p)

print('new count in seen-titles:', seen['count'])
print('done')
