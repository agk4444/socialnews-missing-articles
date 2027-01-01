#!/usr/bin/env python3
"""Feed refresh 2027-01-01 07:23 ET: add OpenAI 55 AI-written maths
manuscripts + Cuba signals possible structured dialogue; drop Zeldin UN
ambassador + Trump Cuba Communist Control Act memo (10-item cap).

Gap-check summary (this run):
- REJECTED (already on site): Gurez avalanche (site has 65-killed story +
  follow-ups), Pakistan 23/45 clashes (site has Noshki 18-soldiers post from
  earlier feed item), Russia-Ukraine 700 prisoner swap (same event as agreed
  swap in seen-titles), Chinese car ban (in seen-titles), Sudan Al Jazeera
  cameraman (in seen-titles), Canada 35% car tariffs (in seen-titles),
  Ocmulgee national park (in seen-titles), Zoho breach (site has Dec 30 post),
  Delhi UCC (site has Dec 31 + Jan 1 panel posts), LA/Altadena tornado (site
  has Jan 1 00:04 post), Rose Parade postponement (site has 3 posts),
  Iran strikes 'not imminent' (site has Dec 31 23:34 post), Anthropic/Sift
  (site has Jan 1 06:21 IANS apology post covering both incidents incl. Sift
  title sharing), Virginia cyber emergency (in feed earlier, dropped for cap).
- ADDED: OpenAI manuscripts (site searches 'OpenAI manuscripts Riemann' +
  'OpenAI 55 manuscripts' found only the Dec 21 Birch story / nothing; not in
  seen-titles), Cuba dialogue signal (site searches 'Cuba dialogue' +
  'Cossio structured dialogue' found only the Dec 30 denial post; AP
  interview Jan 1 is a new development, not in seen-titles).
- Images: real site photos for both (Birch maths illustration; Havana
  Cuban-flag rally photo from the Dec 30 Cuba post) -- no AI generation.
"""
import json, os, re, time, uuid
from email.utils import formatdate

REPO = os.path.expanduser('~/workspace/socialnews-missing-articles')
os.chdir(REPO)

OPENAI_TITLE = "OpenAI posts 55 AI-written maths manuscripts claiming solutions to Navier-Stokes, Riemann and cosmic censorship"
CUBA_TITLE = "Cuba signals possible structured dialogue with US after American strikes"

OPENAI_IMG = 'https://s3.socialnews.xyz/wp-content/uploads/2026/12/21/openai-birch-swinnerton-dyer.jpg'
CUBA_IMG = 'https://s3.socialnews.xyz/wp-content/uploads/2026/12/31/202612314067368.jpg'

TECH = 'https://news-api.apple.com/sections/c8364921-0dce-3c18-89d2-3bf4dbf35aff'
POLITICS = 'https://news-api.apple.com/sections/6c512cc2-c133-3885-aae4-736e9769a054'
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

openai_paras = [
    "<strong>San Francisco, Jan 1 (SocialNews.XYZ)</strong> -- OpenAI has posted 55 new manuscripts written by an artificial intelligence model to its public mathematics repository on GitHub, claiming solutions to some of the most famous open problems in mathematics -- including the Navier-Stokes equations, the Riemann hypothesis and the failure of cosmic censorship -- while warning that none of the claimed proofs has been independently verified.",
    "The manuscripts were added on December 31 in a single update to the openai/math repository, merged at 22:34 UTC, adding more than 22 million lines across 94,055 files, including computer code in the Lean proof language. They were written by an unnamed internal OpenAI model, and the update was announced by OpenAI researcher Dan Roberts in a short post on X. The repository now holds 821 manuscripts in all, written by the company's unreleased model.",
    "The papers fall into four groups. Five papers claim a stable finite-time blowup for the unforced three-dimensional Navier-Stokes equations at every positive viscosity -- the equations that describe how fluids move, and one of the Clay Millennium Prize problems. OpenAI's model announced a proof of a related result in September 2026, but that version needed a smooth external force driving the fluid; the new papers claim the breakdown happens with no force at all, and that it is stable, so small changes to the starting flow do not prevent it.",
    "The largest group, 39 papers, introduces what OpenAI calls an arithmetic tensor curve and claims it yields the Grand Riemann Hypothesis and the Generalised Ramanujan Conjecture for a broad class of mathematical objects, along with a central form of Langlands reciprocity, which connects number theory and analysis. Six more papers claim that both the weak and strong forms of Roger Penrose's cosmic censorship conjectures -- which say the singularities inside black holes stay hidden -- can fail in a vacuum. The final five papers revisit Newton's gravity, claiming that with six or more bodies some can fly infinitely far in finite time, and linking that survival to a halting probability.",
    "OpenAI itself describes the collection as raw research data rather than polished academic papers, and warns that some of the unformalised results could have issues. Of the 55 new manuscripts, 27 have Lean formalisations, but as of January 1 no outside mathematician had publicly confirmed any of the new proofs, and none has been peer-reviewed. Lean checks that a formal proof proves a formal statement; it does not check that the statement matches the paper, so the translation from manuscript to code is itself an open risk. The repository has had errors before: in October, OpenAI withdrew three papers, one with a sign mistake in a calculation and two that relied on its result.",
    "The December 31 batch is the third time this month OpenAI's repository has targeted a Clay Millennium Prize problem, after a claimed proof of the extended Riemann hypothesis on December 12 and of the Birch and Swinnerton-Dyer conjecture on December 19. One viral claim circulating with the release needs a date fix: the repository does say the chromatic number of the plane is seven, which would settle the Hadwiger-Nelson problem, but that manuscript is from December 9 and is not part of this batch. What happens now is verification -- mathematicians will work through the papers and the Lean code, a process that could take months, and until then the 55 manuscripts are claims, not settled mathematics.",
]

cuba_paras = [
    "<strong>Havana, Jan 1 (SocialNews.XYZ)</strong> -- Cuba has signalled it is open to a structured dialogue with the United States, its deputy foreign minister said on Thursday, the first hint of diplomacy since American warplanes struck a naval shipyard in Havana on Monday.",
    "Carlos Fernandez de Cossio, Cuba's deputy foreign minister, told The Associated Press in an exclusive interview that there is the possibility of a structured, serious and responsible dialogue with Washington. He stressed that the United States would have to be willing to engage and to respect Cuba and international law. His comments are the clearest sign yet from Havana that it wants a diplomatic way out of the confrontation, days after the island severed its remaining diplomatic ties with Washington.",
    "The interview came as Cuba put soldiers and armoured vehicles on the streets of Havana in an increased, though limited, military presence. Soldiers patrolled the streets and military vehicles were stationed at key locations such as the Museum of the Revolution and Revolution Square, an uncommon sight outside military parades. The Associated Press described the deployment as limited, while witnesses cited by other agencies reported anti-aircraft guns, soldiers and armoured vehicles at several strategic points in the capital on December 31.",
    "The United States escalated its pressure campaign on Cuba on Monday, launching predawn airstrikes on a naval shipyard in the capital. President Donald Trump claimed, without evidence, that the strikes targeted a missile and drone programme posing a direct threat to the American homeland, and one person was injured. The strikes were the most significant known military action against Cuba since the 1961 US-backed Bay of Pigs invasion. Cuba responded by severing remaining diplomatic ties, ordering American diplomats out of Havana and accusing Washington of violating international law. President Miguel Diaz-Canel called the attack an international crime, and Cossio called Monday's strikes a brutal act of aggression and called for their international condemnation.",
    "Cuba has denied that it has any offensive weapons that pose a threat to the United States. Trump told NBC News on Thursday that his administration was working to get Americans stranded in Cuba out, without giving details, while the US Embassy in Havana told Americans to consider leaving the island. The next steps for evacuating embassy staff are unclear, and Cossio said he was unaware of any plans by the US government to send a military plane to evacuate embassy personnel. Havana's airport remains open and some flights have resumed, though the Federal Aviation Administration has kept its ban on US flights over eastern Cuba, near Guantanamo, until Friday afternoon.",
    "What happens next turns on whether Washington takes up the offer. The White House has formally notified Congress of Monday's strikes, and House Democrats are preparing war-powers measures to constrain further military action, with an initial vote expected on January 5. Trump said he was briefed on Israeli intelligence that Cuban drones could potentially target his Mar-a-Lago resort, but he downplayed the threat, and two US officials told CBS News the CIA had judged that Cuban drones could not reach the United States. The confrontation follows months of mounting pressure, including an energy embargo that has brought prolonged blackouts and shortages of food and medicine. On the island itself, life has continued with relative normality, with workplaces open and residents preparing their traditional New Year's Eve dinners -- and with the electricity on in most houses, itself a cause for celebration after a year of power cuts lasting 30 hours or more.",
]

item1 = make_item(OPENAI_TITLE, ['Top', 'Technology'], [TECH, MAIN],
                  '#OpenAI #Maths #NavierStokes #Riemann #AI #socialnewsxyz',
                  OPENAI_IMG, openai_paras)
item2 = make_item(CUBA_TITLE, ['Top', 'Politics'], [POLITICS, MAIN],
                  '#Cuba #Dialogue #Havana #Trump #DiazCanel #socialnewsxyz',
                  CUBA_IMG, cuba_paras)

with open('missing.xml', encoding='utf-8') as f:
    text = f.read()

drops = ['Trump names EPA chief Lee Zeldin acting US ambassador to the UN',
         'Trump invokes Cold War-era Communist Control Act in new front against Cuba']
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
for t in (OPENAI_TITLE, CUBA_TITLE):
    assert t not in seen['titles'], 'duplicate seen title: %s' % t
    seen['titles'].append(t)
seen['count'] = len(seen['titles'])
with open('seen-titles.json', 'w', encoding='utf-8') as f:
    json.dump(seen, f, indent=2, ensure_ascii=False)
    f.write('\n')

# Step 5a: delete dropped Zeldin image + metadata (Cuba item used a site
# photo, so no repo file applies to it).
for p in ['images/zeldin-acting-un-ambassador-2026.jpg',
          'images/media-generation-zeldin-acting-un-ambassador-2026-1798774113.json']:
    if os.path.exists(p):
        os.remove(p)
        print('deleted', p)

print('new count in seen-titles:', seen['count'])
print('done')
