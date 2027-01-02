#!/usr/bin/env python3
"""Feed refresh 2027-01-02 03:23 ET.

Add: Tunisia migrant boat disaster off Didon platform (25 feared dead) +
Colombia La Guajira airstrike kills 31, ELN car bomb in Pamplona. Drop for
the 10-item cap: Khanna impeachment announcement + California New Year's
storm (both already imported as site posts; dropping from the feed only).

Gap-check summary (this run):
- ADDED: Tunisia (site searches "Tunisia migrants" and broad "Tunisia"
  found no post on the incident; not in seen-titles; Reuters/Sea-Watch:
  at least 25, incl. women and children, feared drowned after a dinghy
  hit the disused Didon platform ~78 km off Zarzis Dec 28-29; Sea-Watch 5
  rescued ~80 on Dec 30; figures unconfirmed by authorities, framed as
  charity/survivor accounts. Real site photo: the Lampedusa shipwreck
  featured image (s3 URL, HTTP 200) -- on-topic migrant-boat photo.
- ADDED: Colombia (site searches "Colombia bombing", "Colombia military"
  found no post; not in seen-titles; Reuters/AP: Operation Elias,
  1:30 a.m. Jan 1, La Guajira, 31 killed (preliminary, up from 29),
  2 captured, 26 weapons seized; same day ELN truck bomb in Pamplona
  killed 2 civilians incl. a 10-year-old girl. Toll government-reported,
  not independently verified -- framed honestly). AI illustration (La
  Guajira desert + mountains + distant aircraft, no people, no text) --
  the site's Colombia photos show different incidents (ELN drone attacks,
  festival explosion), so no suitable site photo.
- REJECTED (already on site): Kashmir avalanche toll 72 (site post
  7984191, per 01:23 run); Manhattan truck explosion (7983784, 7983796);
  Newsom death-row commutations block (7982995); Canadian auto tariffs
  35% (7981902); Anthropic privacy incidents (7982949); Virginia cyber
  emergency (7981890); Gaza New Year strikes (7983870); Congo ceasefire
  (7981891); Chinese cars ban signing (7980099); US-Israel strikes on
  Iran (site has 7983991, 7984069, 7984193, 7983927 -- IANS carried it);
  Greece social media ban (7983498, 7978365, 7977613); F-16 collision
  (7977271); Arthur Sales death (7984083); Ocmulgee national park (seen
  title); UK smoke-free generation law (seen title); US Do Not Travel
  advisory for Mideast (7983949, same story, five nations); Woolworths
  hack cost (seen title, same event); Iraq PMF strikes -- site post
  7983927 covers the overnight explosions in Iraq after the US-Israel
  attack, so treated as covered by the site's war coverage.
- CARRIED to next run: Brendan Dassey sentence commuted by Gov. Evers
  (will leave prison 2036) -- confirmed MISSING (site searches "Brendan
  Dassey" + "Dassey" found only a 2018 post; not in seen-titles). Still
  fresh for the 04:23 run. Machado Jan 23 protest call also confirmed
  missing (site search found nothing recent) but lower priority.
- TRENDS checked: X/Google Trends/Reddit Jan 2 dominated by Iran strikes
  (already on site), New Year, sports, "claude anthropic" (class action,
  already on site per 01:23 run), F-16 collision (already on site),
  Rinku Singh / Cupid shares (not major). No other major/newsworthy
  trend qualified.
- Re-verified kept items: all 10 live items are <24h old and still
  accurate; none superseded/corrected/withdrawn. No staleness drops.
- Images: colombia-la-guajira-airstrike-2027.jpg generated into images/
  and viewed (16:9, 2048x1152, on-topic, no people, no text). Tunisia
  uses the real site photo (Lampedusa shipwreck, HTTP 200).
"""
import json, os, re, time, uuid
from email.utils import formatdate

REPO = os.path.expanduser('~/workspace/socialnews-missing-articles')
os.chdir(REPO)

TUN_TITLE = "At least 25 migrants feared dead as boat hits abandoned platform off Tunisia"
COL_TITLE = "Colombian airstrike kills 31 in La Guajira as rebels bomb army base in Pamplona"

TUN_IMG = 'https://s3.socialnews.xyz/wp-content/uploads/2026/12/18/lampedusa-shipwreck.jpg'
COL_IMG = 'https://agk4444.github.io/socialnews-missing-articles/images/colombia-la-guajira-airstrike-2027.jpg'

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

tun_paras = [
    "<strong>Tunis, Jan 2 (SocialNews.XYZ)</strong> -- At least 25 migrants, including women and many children, are feared to have drowned off the coast of Tunisia after the rubber dinghy they were travelling in was smashed against a disused oil platform in rough seas, the rescue charity Sea-Watch said, citing survivors. The figures have not been independently confirmed, and Tunisian authorities have made no specific statement about the incident.",
    "According to Sea-Watch's reconstruction, based on what survivors told its crew, three boats reached the disused Didon platform at different times on December 28 and 29 to shelter from the rough sea. At least one of the dinghies was thrown against the structure before everyone aboard could get out, and survivors said people were also missing from the other two boats, so the toll could still climb. The charity's ship, the Sea-Watch 5, reached the platform on December 30 and took about 80 people off it, some of them in critical condition.",
    "The platform lies about 78 kilometres off Zarzis in south-eastern Tunisia, in water roughly 70 metres deep, according to documents from the Tunisian state oil company Etap. Sea-Watch describes it as unstaffed, and it is not the first time migrants have ended up stranded there -- in April last year another of its vessels picked up 44 people who had been stuck on the same platform for days. No bodies have been recovered from this incident, and the nationalities of the dead and the boats' place of departure remain unknown.",
    "Three of the rescued people were evacuated for urgent care, two to the Italian island of Lampedusa aboard a coastguard patrol boat and the most critical one to Malta by helicopter, after Sea-Watch medics worked on the patient for more than two hours. The Sea-Watch 5 was carrying about 230 rescued people from six rescues in three days, including 71 unaccompanied minors, when Italian authorities assigned it the port of Bari, more than 1,100 kilometres and four days of sailing away, with arrival expected on the evening of January 1.",
    "The disaster is the latest on the central Mediterranean route, one of the deadliest migration crossings in the world. The International Organization for Migration estimates at least 1,210 people died or went missing on the route in 2026. Arrivals in Italy have fallen sharply -- 31,570 by December 24, 2026, against 157,651 in 2023, according to Italy's Interior Ministry -- but the crossings have not stopped, and the Didon platform has become a grim landmark of a route where bad weather can turn a shelter into a trap.",
]

col_paras = [
    "<strong>Bogota, Jan 2 (SocialNews.XYZ)</strong> -- A Colombian military airstrike on a drug-trafficking group's camp in the northern department of La Guajira killed at least 31 people on New Year's Day, President Abelardo de la Espriella said, in the deadliest operation of his six-month-old offensive against the country's armed groups. The toll is preliminary and comes from the government; it has not been independently verified.",
    "The bombs fell at about 1:30 a.m. on Friday on a camp of the Conquistadores de la Sierra Nevada, also known as Los Pachenca or the Autodefensas Conquistadoras de la Sierra Nevada, in an operation the military called Operation Elias. De la Espriella, announcing the results on X, first put the toll at about 29 and later raised it to 31, saying two more people were captured and 26 weapons seized, including 22 long guns and four handguns, along with other war materiel and communications gear. The military is checking whether the group's leader, Fredy Castillo Carrillo, known as Pinocho, is among the dead.",
    "The group, which the government says has about 850 members across La Guajira, Magdalena and Cesar, is accused of shipping cocaine to the United States and Europe and of extortion, and of fighting the Gulf Clan, Colombia's largest criminal organisation, for control of the Caribbean coast around the Sierra Nevada de Santa Marta. Its leader carries a bounty of up to 5.3 billion pesos. De la Espriella, who took office on August 7 on a promise to drop peace talks and go after the armed groups by force, has now ordered 16 airstrikes, hitting the ELN guerrillas, FARC dissidents and the Gulf Clan as well, and his campaign has killed more than 140 people, with military backing from the United States.",
    "Hours after the strike, the war hit back. A truck packed with explosives detonated outside an infantry battalion in Pamplona, in the north-eastern department of Norte de Santander near the Venezuelan border, killing two civilians -- a 10-year-old girl and an elderly woman -- and wounding several others. The army blamed the National Liberation Army, the ELN, and the president vowed he would not give in to what he called criminal blackmail. The bombing followed a series of attacks across the country on New Year's Eve that left about a dozen people wounded.",
    "The president has stepped up the military presence in La Guajira and neighbouring Magdalena, both popular tourist destinations, and the La Guajira strike is the sharpest single blow of his campaign so far. Whether the operation weakens Los Pachenca or simply draws the same retaliation seen in Pamplona will be the test of a strategy that has replaced negotiation with bombing -- and of a government that is now counting its deadliest airstrike in the same breath as a bombing that killed a child.",
]

item1 = make_item(TUN_TITLE, ['Top', 'International'], [MAIN],
                  '#Tunisia #Migrants #Mediterranean #SeaWatch #socialnewsxyz',
                  TUN_IMG, tun_paras)
item2 = make_item(COL_TITLE, ['Top', 'International'], [MAIN],
                  '#Colombia #LaGuajira #Airstrike #ELN #socialnewsxyz',
                  COL_IMG, col_paras)

with open('missing.xml', encoding='utf-8') as f:
    text = f.read()

drops = ["Khanna announces impeachment articles against Trump will be introduced on Jan 3",
         "New Year's storm floods California, spawns tornadoes and forces thousands to evacuate"]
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
for t in (TUN_TITLE, COL_TITLE):
    assert t not in seen['titles'], 'duplicate seen title: %s' % t
    seen['titles'].append(t)
seen['count'] = len(seen['titles'])
with open('seen-titles.json', 'w', encoding='utf-8') as f:
    json.dump(seen, f, indent=2, ensure_ascii=False)
    f.write('\n')

# Step 5a: delete dropped stories' images (only the California storm story
# has a repo image; Khanna used a real site photo, so nothing to delete).
# No remaining item references the California storm image.
for p in ['images/california-new-years-storm-2027.jpg',
          'images/media-generation-california-new-years-storm-2027-1798853570.json']:
    if os.path.exists(p):
        os.remove(p)
        print('deleted', p)
    else:
        print('not present', p)

# Metadata file for the new Colombia illustration (convention: one
# media-generation-<slug>-<epoch>.json per generated image).
with open('images/media-generation-colombia-la-guajira-airstrike-2027-%d.json' % int(time.time()), 'w', encoding='utf-8') as f:
    json.dump({'slug': 'colombia-la-guajira-airstrike-2027',
               'prompt': 'Wide 16:9 landscape editorial illustration of the arid La Guajira peninsula in northern Colombia at dawn',
               'snapshot_id': '5b3a2395-05b9-4e4b-ab11-b39fff922d9a:9v673j',
               'image': 'images/colombia-la-guajira-airstrike-2027.jpg'}, f, indent=2)

print('new count in seen-titles:', seen['count'])
print('word counts: Tunisia', sum(len(p.split()) for p in tun_paras),
      'Colombia', sum(len(p.split()) for p in col_paras))
print('done')
