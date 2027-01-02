#!/usr/bin/env python3
"""Feed refresh 2027-01-02 13:23 ET.

Add: (1) Minimum wage rises in 16 states on New Year's Day, lifting pay
for 6.6 million workers.
Drop for the 10-item cap: Man charged with reckless endangerment after
East Village truck blast injures eight (already imported as a site post;
dropping from the feed only). Its image was a real site photo, so step 5a
has nothing to delete (no repo image file, no media-generation json).

Gap-check summary (this run):
- Minimum wage: not in seen-titles (no 'minimum wage' title); site
  searches "minimum wage" and "wages rise" returned no dedicated story --
  only a Dec 31 CBS video roundup ("New laws set to take effect in 2027")
  that mentions higher minimum wages in one phrase, and a federal-minimum
  explainer video. The dedicated 16-state story is missing. Freshness:
  MarketRealist article published 2027-01-02T15:00Z (10:00 ET), ~3.5h
  before this run; EPI figures widely reported Jan 1-2.
- Rejected this run: Kashmir/Gurez avalanches (site posts 7985584,
  7985491); Newsom commutations (seen: "California Supreme Court blocks
  Newsom's plan..."); Zeldin UN ambassador (seen, exact title); China
  countermeasures on cars (seen); QatarEnergy ports halt (site 7984923);
  Ras Tanura refinery attack (covered in site 7985629); MOAB strike on
  Iranian island (site 7983991); Medicare drug prices (site 7983481);
  UNIFIL withdrawal (site 7983609); Bangladesh Gopalganj killings (seen);
  Storm Eric (seen); RAISE Act (seen); Iran supreme leader fate (site
  7984572); Victorville/Mojave flooding + Rose Bowl postponement (both
  covered in site post 7983930); Dubai Indian killed (site 7985448);
  OpenAI math papers (site 7983153); Iran war powers vote (site 7983952);
  Cuba drones (site 7983956); Nancy Mace ethics report (released Dec 31,
  >24h old); Sabarimala pilgrims crash (Jan 1 ~3pm IST, >24h old);
  South Korea jets vs Russian aircraft (stale/mixed dates, recurring
  event); OTF Jam death (unconfirmed); Pattinson/Bond (casting rumour);
  River AI model (single digest source, niche).
- Re-verified kept items: all 10 live items from today, still accurate,
  none superseded/corrected/withdrawn. No staleness drops.
- Image: real site photo, the featured image of site post 7981859
  (hands counting dollar bills, SocialNews watermarked) -- viewed before
  use; no AI image generated. URL used without the ?v= cache-buster,
  matching the East Village item's pattern.

DRY RUN: `DRY_RUN=1 python3 hidden_files/build_20270102_1323.py` builds
and validates the new item fragment only and touches no repo files.
"""
import json, os, re, time, uuid
from email.utils import formatdate

REPO = os.path.expanduser('~/workspace/socialnews-missing-articles')
DRY_RUN = os.environ.get('DRY_RUN') == '1'

TITLE = "Minimum wage rises in 16 states on New Year's Day, lifting pay for 6.6 million workers"

IMG = 'https://s3.socialnews.xyz/wp-content/uploads/2026/12/31/maxresdefault-24.jpg'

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
    desc = desc.replace('&amp;amp;quot;', '&amp;quot;')
    return ('<item><author>25</author><title> %s </title>%s'
            '<autopostToMastodon> on </autopostToMastodon>%s'
            '<jetpackmsg> %s %s </jetpackmsg>'
            '<guid isPermaLink="false">%s</guid><pubDate>%s</pubDate>'
            '<description>%s</description></item>') % (
        title, cat_xml, sec_xml, title, hashtags, guid, pub, desc)

paras = [
    "<strong>Washington, Jan 2 (SocialNews.XYZ)</strong> -- Sixteen states raised their minimum wage on New Year's Day, giving a pay rise to more than 6.6 million workers in the first hours of 2027. The Economic Policy Institute, a research group, estimates the increases will add nearly $4.3 billion a year to workers' pay, with affected full-time workers gaining about $645 a year on average.",
    "Washington state now has the highest statewide rate in the country, at $17.73 an hour, after a 60-cent rise. Connecticut follows at $17.48, California at $17.40 and Rhode Island at $17.00, after a $1 rise set by legislation. Virginia rose 98 cents to $13.75. At the other end of the scale, Montana's new rate of $11.20 is the lowest among the 16 states. Michigan saw the biggest jump, up $1.27 to $15.00 an hour, while Nebraska rose by the smallest amount, 26 cents, to $15.26.",
    "Thirteen of the 16 increases were automatic adjustments tied to inflation, the institute said, rather than new laws. Michigan's and Rhode Island's rises were set by legislation, and Nebraska's followed a fixed schedule agreed earlier. About 50 cities and counties raised their own wage floors at the same time. California accounts for the largest group of affected workers, about 2.84 million, followed by Michigan with roughly 678,000 and New Jersey with about 639,000.",
    "The rises mean that just over half of American workers are now covered by a minimum wage of $15 an hour or more, with Michigan's move taking the number of states at $15 or above to 18, plus Washington, D.C. Ten of the 16 states that raised their rates are now at $15 or higher. The federal minimum wage, by contrast, has not moved since July 2009 and remains $7.25 an hour; 20 states still use it as their floor.",
    "New York was the notable exception this year: its scheduled inflation rise did not happen after an employment-based off-ramp in its 2023 indexing law was triggered, leaving the standard rate unchanged at $17 an hour in New York City, Long Island and Westchester County and $16 elsewhere in the state. Governor Kathy Hochul has proposed raising the rates to $17.60 and $16.55 from March 1, but the legislature would have to approve it. More increases are coming later in the year: Alaska's rate is set to go from $14 to $15 on July 1, and Oregon and Washington, D.C., also adjust their rates in July.",
]

item1 = make_item(TITLE, ['Top', 'Business'], [MAIN],
                  '#MinimumWage #Workers #PayRaise #Economy #socialnewsxyz',
                  IMG, paras)

# --- fragment validation (runs in both modes, touches no repo files) ---
import xml.etree.ElementTree as ET
assert '<p>' not in item1, 'literal <p> in raw item'
assert '&lt;p&gt;' in item1, 'no escaped body paragraphs'
assert item1.count('&lt;p&gt;') == item1.count('&lt;/p&gt;'), 'unbalanced paragraphs'
root = ET.fromstring(item1)
desc_el = root.find('description')
assert len(list(desc_el)) == 0, 'literal child elements in description'
desc = desc_el.text
assert desc.count('<p>') == desc.count('</p>'), 'unbalanced decoded paragraphs'
assert 'Source: AI Generated' in desc, 'missing Source line'
assert '<!--' not in desc, 'HTML comment in description'
assert root.find('author').text == '25'
assert root.find('guid').get('isPermaLink') == 'false'
print('item OK; words:', sum(len(p.split()) for p in paras))

if DRY_RUN:
    print('DRY RUN only -- no repo files touched')
    raise SystemExit(0)

os.chdir(REPO)

with open('missing.xml', encoding='utf-8') as f:
    text = f.read()

drops = ["Man charged with reckless endangerment after East Village truck blast injures eight"]
blocks = re.findall(r' *<item>.*?</item>\n?', text, re.S)
assert len(blocks) == 10, 'expected 10 item blocks, found %d' % len(blocks)
kept_blocks, dropped = [], []
for b in blocks:
    if any(d in b for d in drops):
        dropped.append(b)
    else:
        kept_blocks.append(b)
assert len(dropped) == 1, 'expected to drop 1 block, dropped %d' % len(dropped)
for b in dropped:
    m = re.search(r'<title>(.*?)</title>', b, re.S)
    print('dropping:', m.group(1).strip() if m else '?')
first = text.index(blocks[0])
last_end = text.index(blocks[-1]) + len(blocks[-1])
text = text[:first] + ''.join(kept_blocks) + text[last_end:]

idx = text.index('<channel>') + len('<channel>')
text = text[:idx] + '\n    ' + item1 + text[idx:]

with open('missing.xml', 'w', encoding='utf-8') as f:
    f.write(text)

with open('seen-titles.json', encoding='utf-8') as f:
    seen = json.load(f)
assert TITLE not in seen['titles'], 'duplicate seen title: %s' % TITLE
seen['titles'].append(TITLE)
seen['count'] = len(seen['titles'])
with open('seen-titles.json', 'w', encoding='utf-8') as f:
    json.dump(seen, f, indent=2, ensure_ascii=False)
    f.write('\n')

print('new count in seen-titles:', seen['count'])
print('done')
