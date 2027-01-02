#!/usr/bin/env python3
"""Feed refresh 2027-01-01 21:23 ET: add Bangladesh Gopalganj killings +
Yemen Amran cement-factory airstrike; drop Iran ministers item (superseded:
US-Israel strikes on Iran actually happened tonight, "no strikes imminent"
now false) + Oil jumps 7% (superseded: strikes no longer being weighed).

Gap-check summary (this run):
- REJECTED (already on site via IANS): US-Israel strikes on Iran -- site
  has 7983941 "US, Israel launch fresh strikes against Iran (Ld)",
  7983916 "Trump announces new military strikes on Iran", 7983933,
  7983927, 7983947. The breaking story is NOT missing; IANS carried it.
- ADDED: Bangladesh Gopalganj (site searches "Gopalganj", "Hasina
  supporters", "Bangladesh" found no post on today's killings; newest
  Bangladesh posts are cricket/Awami League statements; not in
  seen-titles), Yemen Amran strike (site searches "Yemen", "Amran" found
  no post on today's cement-factory strike; Dec 27 Amran power station
  post is a different event; not in seen-titles).
- REJECTED: Newsom commutes 167 death sentences -- seen-titles has
  "Newsom to commute 166 California death sentences as court stalls on
  382 others" (same event, feed carried it); Rose Parade/Bowl
  postponement -- seen-titles ("Powerful storm forces first-ever weather
  postponement of California's Rose Parade"); Cuba/Nicaragua China drone
  systems -- site already has extensive Cuba-drone coverage today.
- TRENDS checked: Google Trends US Jan 1 -- "iran" #2, "is the stock
  market open today" #1, "nelly"; Bangladesh trending in 16 countries;
  HugeNews top stories: Iran war, Gaza, Bangladesh Gopalganj. No other
  major/newsworthy trend qualified (sports, New Year fluff).
- Images: real site photo for Bangladesh (featured image of the Dec 30
  crackdown post 7978182, police on a debris-strewn street, s3 URL,
  viewed and on-topic); AI illustration for Yemen (Sanaa old-city
  skyline, no people, no explosion, verified visually).
"""
import json, os, re, time, uuid
from email.utils import formatdate

REPO = os.path.expanduser('~/workspace/socialnews-missing-articles')
os.chdir(REPO)

BD_TITLE = "At least six killed as Bangladesh forces open fire on Hasina supporters in Gopalganj"
YE_TITLE = "Eleven killed in Saudi airstrike on cement factory housing north of Yemen's capital"

BD_IMG = 'https://s3.socialnews.xyz/wp-content/uploads/2026/12/30/202612304066587.jpg?v=1798619446'
YE_IMG = 'https://agk4444.github.io/socialnews-missing-articles/images/yemen-amran-airstrike-2027.jpg'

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

bd_paras = [
    "<strong>Dhaka, Jan 2 (SocialNews.XYZ)</strong> -- At least six people were killed and dozens injured when army-led security forces opened fire on supporters of exiled former Prime Minister Sheikh Hasina in Bangladesh on Friday, local media reported, in the deadliest day of unrest since Hasina was turned back at the border earlier this week.",
    "The shooting took place in Tungipara Upazila in Gopalganj district, Hasina's home district and a stronghold of her Awami League party, where activists had gathered to protest against the arrests of party leaders and the killing of fellow supporters during recent unrest. Security forces opened fire on the gathering, injuring scores of people with gunfire, according to the reports. Authorities imposed an indefinite curfew across Gopalganj, and Awami League supporters had blocked key roads in the district for weeks, disrupting transport links with southwestern Bangladesh as they demanded Hasina's safe return.",
    "Bangladesh has been gripped by unrest since Hasina retreated to New Delhi early this week after being denied entry into the country. At least 17 people had been killed in the ensuing violence before Friday's clashes, taking the toll from the latest round of turmoil past 20. Prime Minister Tarique Rahman's government has since intensified a crackdown on Awami League members and supporters, and the party is banned.",
    "Hasina said on Monday she had been barred from returning home from India as she tried to cross a heavily fortified border despite facing a death sentence. The 79-year-old, who fled to India in August 2024 after a deadly student-led uprising toppled her government, had said she planned to return via the Benapole Land Port, and made her first public appearance since her exile at a press conference at the border.",
    "The curfew and the mounting death toll underline how quickly the standoff over Hasina's return has escalated from a border drama into a nationwide crackdown, with Gopalganj -- the district where her political base is strongest -- now at the centre of the confrontation. The government has given no sign of easing the crackdown, and the Awami League has shown no sign of calling off its demand for her safe return.",
]

ye_paras = [
    "<strong>Sanaa, Jan 1 (SocialNews.XYZ)</strong> -- Eleven people were killed and 17 wounded when an airstrike hit housing at a cement factory north of Yemen's capital Sanaa on Friday, according to Houthi-run Al Masirah television, which blamed the Saudi-led coalition for the attack.",
    "Video from Al Masirah, verified by Reuters, showed the aftermath of the strike in Amran, north of Sanaa, with bodies visible and crowds gathered around heavily damaged structures and debris. People could be seen searching the rubble for bodies and pulling survivors from the wreckage. Reuters verified the location from the road layout, vegetation, the factory structure, poles and the shape of the mountains, which matched satellite imagery and topography of the area. The date the video was filmed could not be verified, but no older version of it had been released before January 1.",
    "The Saudi government media office did not immediately respond to a request for comment. It was not immediately clear who the victims were, or whether the factory housing was the intended target.",
    "The strike is the latest in a sharp escalation of the war between the Houthis and Saudi Arabia in recent days. Houthi media said 12 people were killed in a Saudi airstrike in southern Yemen on Tuesday, and Saudi air defences have intercepted Houthi missiles fired at Riyadh in the past week, while the Saudi-led coalition said this week that Houthi forces had laid naval mines in the southern Red Sea. The fighting has spread beyond Yemen's borders in recent weeks, with Houthi strikes hitting targets in Saudi Arabia and the coalition hitting ports, power stations and the capital.",
    "With neither side showing signs of restraint, the Amran strike adds to a civilian toll that has been climbing through the holiday week, and the absence of any Saudi comment leaves the circumstances of the attack unanswered for now.",
]

item1 = make_item(BD_TITLE, ['Top', 'International'], [MAIN],
                  '#Bangladesh #Gopalganj #Hasina #AwamiLeague #socialnewsxyz',
                  BD_IMG, bd_paras)
item2 = make_item(YE_TITLE, ['Top', 'International'], [MAIN],
                  '#Yemen #Amran #SaudiArabia #Airstrike #socialnewsxyz',
                  YE_IMG, ye_paras)

with open('missing.xml', encoding='utf-8') as f:
    text = f.read()

drops = ["Iran to host five regional foreign ministers as Trump says no strikes are imminent",
         "Oil jumps 7% to $90 as Trump weighs new strikes on Iran"]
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
for t in (BD_TITLE, YE_TITLE):
    assert t not in seen['titles'], 'duplicate seen title: %s' % t
    seen['titles'].append(t)
seen['count'] = len(seen['titles'])
with open('seen-titles.json', 'w', encoding='utf-8') as f:
    json.dump(seen, f, indent=2, ensure_ascii=False)
    f.write('\n')

# Step 5a: delete dropped stories' images + metadata (no remaining item
# references either image; the oil item's raw generation file is also
# unreferenced).
for p in ['images/iran-regional-talks-2027.jpg',
          'images/media-generation-iran-regional-talks-2027-1798853709.json',
          'images/oil-jumps-iran-strike-fears-2027.jpg',
          'images/media-generation-oil-jumps-iran-strike-fears-2027-1798850487.json',
          'images/media-generation-oil-jumps-iran-strike-fears-20-0-3b3d00ab-b337-40f0-abd5-3d143acfc10e.jpg']:
    if os.path.exists(p):
        os.remove(p)
        print('deleted', p)
    else:
        print('not present', p)

print('new count in seen-titles:', seen['count'])
print('word counts: BD', sum(len(p.split()) for p in bd_paras),
      'YE', sum(len(p.split()) for p in ye_paras))
print('done')
