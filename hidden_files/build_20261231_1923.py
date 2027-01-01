#!/usr/bin/env python3
"""Feed refresh 2026-12-31 19:23 ET: add Virginia cyber emergency + Congo
humanitarian pause; drop Delta Cheng + Seyi Vibez (10-item cap)."""
import json, os, re, time, uuid
from email.utils import formatdate

REPO = os.path.expanduser('~/workspace/socialnews-missing-articles')
os.chdir(REPO)

VA_TITLE = "Virginia declares state of emergency as AI-driven cyberattacks hit state agencies"
CONGO_TITLE = "Congo government and rebels agree one-month humanitarian pause in eastern Congo"

VA_IMG = 'https://agk4444.github.io/socialnews-missing-articles/images/virginia-cyber-emergency-2026.jpg'
CONGO_IMG = 'https://agk4444.github.io/socialnews-missing-articles/images/congo-humanitarian-pause-2026.jpg'

TECH = 'https://news-api.apple.com/sections/c8364921-0dce-3c18-89d2-3bf4dbf35aff'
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

va_paras = [
    "<strong>Richmond, Dec 31 (SocialNews.XYZ)</strong> -- Virginia Governor Abigail Spanberger declared a state of emergency on Thursday in response to escalating cyber threats and ongoing cyberattacks hitting state agencies, activating the Virginia National Guard to support cybersecurity operations and authorising up to $12 million in emergency funding.",
    "Spanberger signed Executive Order 27 as attacks over the Christmas holiday disrupted public services. Cyberattacks between December 24 and 25 hit multiple systems at the Virginia Department of Social Services, including CommonHelp and the Virginia Case Management System, the platforms residents use to apply for and manage benefits. The department confirmed January benefits under Temporary Assistance for Needy Families will be issued one day later than scheduled.",
    "A separate incident struck the Department of Wildlife Resources through Brandt Information Services, the outside vendor that hosts its Go Outdoors Virginia licensing website. The vendor detected suspicious activity on December 24 and temporarily shut down several functions. An earlier attack targeted eight systems across four state agencies and an outside vendor, and the order also cites widespread attacks on unemployment systems. The US Department of Labor's inspector general said on December 11 that his office was leading an active criminal investigation into the targeting of the state unemployment system.",
    "The emergency declaration directs state and local governments to mobilise all available resources to prepare for, respond to and recover from cyber incidents. It keeps the Virginia Emergency Support Team activated, authorises emergency procurement so agencies can bypass standard contracting to buy cybersecurity help quickly, and requires every cyber incident and threat involving a state agency to be reported to the Commonwealth's Cyber Center so the response stays coordinated. Two million dollars of the funding is earmarked for the Virginia Department of Military Affairs. The order stays in effect for 45 days unless it is amended or rescinded.",
    "Spanberger blamed the rapid advance of artificial intelligence for making attacks faster, larger and more sophisticated. Her office said global incident-response providers have seen a 3,000 percent increase in incident-response calls just since December 1. Virginia is the fifth state to declare a cyber emergency this month, joining Maryland, Missouri, Kansas and Wyoming, in a bipartisan wave of state-level responses to AI-assisted attacks on unemployment systems, courts, utilities, emergency healthcare and law enforcement.",
    "The governor has been building toward this step for months. In October, through Executive Directive 6, she ordered a Commonwealth-wide plan to prevent and respond to cyberattacks and strengthen the resilience of critical infrastructure, and on December 15 she announced the Commonwealth Readiness Complex, a central hub to coordinate responses to cybersecurity threats and other public safety emergencies. Officials have not said who is behind the attacks, nor confirmed whether any money was stolen or how many residents' personal information may have been exposed.",
]

congo_paras = [
    "<strong>Kinshasa, Dec 31 (SocialNews.XYZ)</strong> -- The government of the Democratic Republic of Congo and a coalition of rebel groups agreed on Thursday to a one-month humanitarian pause in the fighting in the country's east, opening a window to deliver aid to areas where intensifying clashes have displaced hundreds of thousands of people in recent weeks.",
    "The government and the Front for the Refoundation of the Nation, known as the FRN, announced the agreement in a joint statement. The pause takes effect at 22:00 local time on Thursday and runs for one month, renewable by agreement of both sides. During the pause, the parties and their allies will cease hostilities on all active fronts and facilitate humanitarian access and the free movement of people and their goods in the affected areas.",
    "Priority areas for aid delivery are Minembwe, the Hauts Plateaux, Kabunambo and the Ruzizi Plain, with additional routes through Masisi-Walikale, Hombo Sud-Itebero and Shabunda, across North Kivu and South Kivu provinces. The aid plan was drawn up in meetings of the Ceasefire Oversight and Verification Mechanism since November 24, and the pause will be monitored by the Expanded Joint Verification Mechanism Plus under the mandate of the agreement signed in Doha on October 14, 2025. The statement was also issued with Qatar, the United States, Togo as the African Union mediator, Switzerland and the African Union, and the parties will name focal points to coordinate with the United Nations humanitarian office.",
    "The pause matters because the fighting has been choking off relief in one of the world's worst humanitarian crises. The agreement says the parties will ensure the safe, rapid and unimpeded delivery of assistance, and it comes as the conflict has also hampered efforts to contain an Ebola outbreak that has killed more than 7,000 people since May. North Kivu is one of the two major hot spots of that outbreak, and aid groups have described journeys that should take hours stretching into days -- one delivery that arrived on December 27 took five days to reach its destination.",
    "There are limits to the deal. Ituri province, which accounts for the most Ebola cases and fatalities, is not covered by the agreement. The pause is a humanitarian arrangement, not a peace settlement, and it will be implemented with respect for the sovereignty of the Democratic Republic of Congo, its constitution and its laws, according to the statement. Government spokesperson Patrick Muyaya said the pause would be implemented with the country's sovereignty intact. Reuters described the rebels as Rwanda-backed, and whether the guns stay silent for the full month -- and whether the pause is extended -- will be the first test of a mechanism built to keep aid moving while the wider conflict remains unresolved.",
]

item1 = make_item(VA_TITLE, ['Top', 'Technology'], [TECH, MAIN],
                  '#Virginia #Cyberattack #Spanberger #Cybersecurity #AI #socialnewsxyz',
                  VA_IMG, va_paras)
item2 = make_item(CONGO_TITLE, ['Top', 'International'], [MAIN],
                  '#Congo #DRC #HumanitarianPause #Africa #Ebola #socialnewsxyz',
                  CONGO_IMG, congo_paras)

with open('missing.xml', encoding='utf-8') as f:
    text = f.read()

drops = ['Delta Electronics founder Bruce Cheng dies at 92',
         'Nigerian singer Seyi Vibez surrenders to police after deadly Lagos concert rampage']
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
for t in (VA_TITLE, CONGO_TITLE):
    assert t not in seen['titles'], 'duplicate seen title: %s' % t
    seen['titles'].append(t)
seen['count'] = len(seen['titles'])
with open('seen-titles.json', 'w', encoding='utf-8') as f:
    json.dump(seen, f, indent=2, ensure_ascii=False)
    f.write('\n')

# Step 5a: delete dropped stories' images + metadata.
for p in ['images/delta-cheng-legacy-2026.jpg',
          'images/media-generation-delta-cheng-legacy-2026-1798745704.json',
          'images/seyi-vibez-lagos-concert-2026.jpg',
          'images/media-generation-seyi-vibez-lagos-concert-2026-1798745712.json']:
    if os.path.exists(p):
        os.remove(p)
        print('deleted', p)

print('new count in seen-titles:', seen['count'])
print('done')
