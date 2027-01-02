#!/usr/bin/env python3
"""Feed refresh 2027-01-02 01:23 ET -- STAGED, NOT APPLIED (execution-risk
flag tripped on this run's first exec: git pull/log. Per standing practice
for blocked runs, this script stages the verified update for the next
unblocked run or Gopi's tap: run `python3 hidden_files/build_20270102_0123.py`
from the repo root, then commit + push + verify as usual.

Add: Los Lobos co-founder Louie Perez dies at 73 + Medicaid work
requirements take effect (12 states enforcing now). Drop for the 10-item
cap: UK Channel crossings six-year low + Democrats take Congress Jan 3
(both already imported as site posts; dropping from the feed only).

Gap-check summary (this run):
- ADDED: Louie Perez (site searches "Louie Perez" and broad "Los Lobos"
  found nothing; not in seen-titles; confirmed by AP/USA Today/People/
  Pitchfork: died Dec 31, 2026, age 73, after a stroke; heart attack June
  2026; co-founded Los Lobos 1973; "La Bamba" first all-Spanish No. 1 on
  the Billboard Hot 100; four Grammys). AI illustration (guitar on stage,
  no people, no text) -- no site photo exists, and a real-person likeness
  is not allowed.
- ADDED: Medicaid work requirements (site searches "Medicaid work
  requirements", "Medicaid work rules" and broad "Medicaid" found no post
  on the Jan 1 start; not in seen-titles; H.R. 1, 80 hrs/month, 19-64,
  expansion group; 12 states enforcing now, 31 + DC hold-harmless to
  June 30, Alaska exempt to June 30, 7 non-expansion states unaffected).
  AI illustration (Capitol dome + medical cross, no people, no text) --
  no on-topic site photo exists.
- REJECTED (already on site): Kashmir avalanche toll 72 (site post
  7984191, Gurez rescue ops); Manhattan truck explosion (7983784,
  7983796); Newsom death-row commutations block (7982995); Canadian auto
  tariffs 35% (7981902); Anthropic privacy incidents (7982949); Wizards
  Anthony Davis trade (7977230); Virginia cyber emergency (7981890); UK
  smoking ban (7982474); Communist Control Act (7982000); Zeldin UN
  ambassador (7982033); Gaza New Year strikes (7983870); Ofgem price cap
  (7983597); Grok 5 (7980954); China AI law (7975751); Bengals-Ravens OT
  (7982475); Chinese cars ban signing (7980099); UNIFIL Lebanon pullout
  (7983609); Sulawesi floods (7983806); Turkey bus crash (7980804);
  Serbia factory blasts (7959402); Congo ceasefire (7981891); GST
  collections Dec (7982276); Adani $100bn (7982340); AP/Telangana road
  crashes (7983576, 7983427, 7983077); US-Israel strikes on Iran (site
  has 7983991 MOAB strike, 7984069 Bagheri Kani killed, 7984193
  projectiles over Jordan/Israel -- IANS carried it, per Jan 1 memory).
- Russia Telegram/YouTube advertising ban: site search timed out twice;
  absence NOT confirmed, so not added (minor story in any case).
- TRENDS checked: X/Google Trends Jan 2 dominated by Iran/MOAB/Israel
  (already on site), New Year, sports; India Google Trends showed "rock
  musician" (Louie Perez). No other major/newsworthy trend qualified.
- Re-verified kept items: all 10 live items are <24h old and still
  accurate; none superseded/corrected/withdrawn. No staleness drops.
- Images: louie-perez-los-lobos-2027.jpg and
  medicaid-work-requirements-2027.jpg already generated into images/ and
  viewed (16:9, on-topic, no people, no text).
"""
import json, os, re, time, uuid
from email.utils import formatdate

REPO = os.path.expanduser('~/workspace/socialnews-missing-articles')
os.chdir(REPO)

LOUIE_TITLE = "Los Lobos co-founder Louie Pérez dies at 73"
MED_TITLE = "Medicaid work requirements take effect as 12 states begin enforcement"

LOUIE_IMG = 'https://agk4444.github.io/socialnews-missing-articles/images/louie-perez-los-lobos-2027.jpg'
MED_IMG = 'https://agk4444.github.io/socialnews-missing-articles/images/medicaid-work-requirements-2027.jpg'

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

louie_paras = [
    "<strong>Los Angeles, Jan 2 (SocialNews.XYZ)</strong> -- Louie Pérez, a founding member and the principal lyricist of Los Lobos, the East Los Angeles band that carried Mexican-American music to the top of the American pop charts, died on Thursday after a stroke, the band announced. He was 73.",
    "&quot;It is with heavy hearts that we share the news that our beloved brother Louie Pérez transitioned this afternoon,&quot; the band wrote in a statement on New Year's Eve. &quot;His spirit, his words and his music will live on forever.&quot; Pérez had survived a heart attack in June last year, and the band had been touring through 2026, playing together as recently as December 19 in Iowa City. He is survived by his wife, Mary, and his sons.",
    "Pérez was born Louis Frausto Pérez Jr. on January 29, 1953, in East Los Angeles, and met the band's future singer and guitarist David Hidalgo at James A. Garfield High School. In 1973 they formed Los Lobos -- originally Los Lobos del Este de Los Angeles -- with Cesar Rosas and Conrad Lozano, starting out as a wedding band playing traditional Mexican music. Pérez began as the group's drummer before moving to guitar and percussion, but his defining role was as its lyricist.",
    "The breakthrough came with the 1983 EP ...And a Time to Dance, made with producer T Bone Burnett, which won the band a Grammy for &quot;Anselma.&quot; In 1987 Los Lobos recorded six Ritchie Valens songs for the film La Bamba, and their version of the title song became the first all-Spanish-language song to reach No. 1 on the Billboard Hot 100, staying there for three weeks. The band went on to win four Grammys in all, including one for the &quot;Mariachi Suite&quot; in 1996 and Best Americana Album for Native Sons in 2022.",
    "His most celebrated work came on the 1992 album Kiko, which he called his favourite Los Lobos record, co-writing 14 of its 16 tracks with Hidalgo, including &quot;Kiko and the Lavender Moon&quot; and &quot;Saint Behind the Glass,&quot; about the small house he grew up in. He published the memoir Good Morning, Aztlán in 2019, and a career documentary, Los Lobos Native Sons, premiered at South by Southwest in 2026.",
]

med_paras = [
    "<strong>Washington, Jan 2 (SocialNews.XYZ)</strong> -- Millions of low-income adults on Medicaid must now show 80 hours a month of work, study or volunteering to keep their health coverage, as the federal work requirements passed by Congress in 2025 took effect on Thursday, January 1.",
    "The rule applies to adults aged 19 to 64 covered through Medicaid expansion, the group added under the Affordable Care Act. They can meet it with 80 hours a month of paid work, community service or a work programme, by studying at least half-time, by a mix of the two, or by earning at least $580 a month -- 80 hours at the $7.25 federal minimum wage. States check compliance at application and at every renewal, which now comes every six months instead of twelve.",
    "Where a person lives decides what happens next. Twelve states are enforcing the rule now -- Arkansas, Idaho, Indiana, Iowa, Missouri, Montana, Nebraska, North Dakota, Oklahoma, South Dakota, Tennessee and Utah -- and four of them, Nebraska, Montana, Arkansas and Iowa, had already started in 2026. Thirty-one states and the District of Columbia are checking compliance but cannot end anyone's coverage over it until June 30, under a six-month hold-harmless period offered by the Centers for Medicare and Medicaid Services, and Alaska is exempt until the same date. Seven states that never expanded Medicaid -- Alabama, Florida, Kansas, Mississippi, South Carolina, Texas and Wyoming -- are not affected at all.",
    "Large groups are exempt, including pregnant women and new mothers, parents and carers of children aged 13 or under, people who are medically frail, those in drug or alcohol treatment, Native Americans and Alaska Natives, former foster youth, and veterans with a total disability rating. Two federal courts struck down part of the implementing rule in October and December, restoring the broader exemption for people with serious medical conditions. Supporters say the rules tie benefits to work; critics warn that eligible people could lose coverage over paperwork, and that the first test will come in the 12 states enforcing the rule now, with the rest following on July 1.",
    "The requirements were part of H.R. 1, the tax-and-spending law signed in 2025, and they arrive days before Democrats take control of Congress on January 3, having pledged to make reversing the Medicaid cuts their first priority.",
]

item1 = make_item(LOUIE_TITLE, ['Top', 'Entertainment'], [MAIN],
                  '#LouiePerez #LosLobos #LaBamba #Music #socialnewsxyz',
                  LOUIE_IMG, louie_paras)
item2 = make_item(MED_TITLE, ['Top', 'National'], [MAIN],
                  '#Medicaid #WorkRequirements #Healthcare #socialnewsxyz',
                  MED_IMG, med_paras)

with open('missing.xml', encoding='utf-8') as f:
    text = f.read()

drops = ["UK Channel migrant crossings fall to six-year low in 2026",
         "Democrats take control of Congress on Jan 3, vowing Medicaid reversal and Cuba war powers vote"]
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
for t in (LOUIE_TITLE, MED_TITLE):
    assert t not in seen['titles'], 'duplicate seen title: %s' % t
    seen['titles'].append(t)
seen['count'] = len(seen['titles'])
with open('seen-titles.json', 'w', encoding='utf-8') as f:
    json.dump(seen, f, indent=2, ensure_ascii=False)
    f.write('\n')

# Step 5a: delete dropped stories' images (no remaining item references
# either image; neither story has a media-generation metadata json).
for p in ['images/uk-channel-crossings-six-year-low-2027.jpg',
          'images/democrats-take-control-congress-2027.jpg']:
    if os.path.exists(p):
        os.remove(p)
        print('deleted', p)
    else:
        print('not present', p)

print('new count in seen-titles:', seen['count'])
print('word counts: Louie', sum(len(p.split()) for p in louie_paras),
      'Medicaid', sum(len(p.split()) for p in med_paras))
print('done')
