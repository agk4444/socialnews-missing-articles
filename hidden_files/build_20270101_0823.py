#!/usr/bin/env python3
"""Feed refresh 2027-01-01 08:23 ET: add China vows countermeasures over US
law banning Chinese cars + Binance Wallet suspends Relay services; drop
Tencent AI overhaul + Roberts year-end report (10-item cap).

Gap-check summary (this run):
- REJECTED (already on site): Gurez/Kashmir avalanche (site has Jan 1 posts,
  toll 36 + follow-ups), Anthropic/Sift audit (site has Jan 1 'Anthropic
  apologises after two privacy incidents' post covering both incidents),
  California storm / Rose Parade (site has Dec 30-31 postponement posts).
- ADDED: China retaliation vow (site searches 'China retaliate Chinese cars',
  'Chinese cars', 'China countermeasures' found only the Dec 31 signing post
  and a Dec 25 chip-bill post -- the Jan 1 retaliation vow is a new
  development not covered; not in seen-titles as a retaliation story),
  Binance Wallet/Relay suspension (site searches 'Binance Wallet Relay',
  'Binance Relay security incident' + broad 'Binance' found nothing on the
  Jan 1 incident; not in seen-titles).
- CONSIDERED, not added (cap 2): Russia kills six in New Year ceasefire
  violation (missing from site, but cap reached).
- TRENDS checked: Google Trends Jan 1 -- sports, New Year searches, Chemist
  Warehouse breach (4,300 customers, small), Nancy Mace ethics report,
  Altadena EF0 tornado -- nothing else major/newsworthy.
- Images: real site photo for China (featured image of the Dec 31 car-ban
  signing post, s3 URL, HTTP 200); AI illustration generated for Binance
  (images/binance-wallet-relay-suspension-2027.jpg, verified visually).
- $10.9M Relay figure is ZachXBT's unconfirmed estimate, framed as such;
  Relay has not confirmed it.
"""
import json, os, re, time, uuid
from email.utils import formatdate

REPO = os.path.expanduser('~/workspace/socialnews-missing-articles')
os.chdir(REPO)

CHINA_TITLE = "China vows countermeasures over US law banning Chinese cars until 2042"
BINANCE_TITLE = "Binance Wallet suspends Relay cross-chain services after security incident"

CHINA_IMG = 'https://s3.socialnews.xyz/wp-content/uploads/2026/12/10/202612104041357.jpg'
BINANCE_IMG = 'https://agk4444.github.io/socialnews-missing-articles/images/binance-wallet-relay-suspension-2027.jpg'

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

china_paras = [
    "<strong>Beijing, Jan 1 (SocialNews.XYZ)</strong> -- China vowed on Friday to retaliate against a new United States law banning Chinese-linked cars from the American market until at least 2042, escalating a dispute over legislation backed by major US automakers.",
    "China \"firmly opposed\" the legislation, signed by US President Donald Trump on Wednesday, and would \"resolutely take countermeasures to firmly safeguard national sovereignty, security, and development interests\", a commerce ministry spokesperson said. The spokesperson said China would announce the measures \"in due course\", without saying what form they might take.",
    "The law, the Connected Vehicle Security Act of 2026, prohibits the import, manufacture, sale, resale and introduction into interstate commerce of connected passenger vehicles, along with related software and vehicle connectivity hardware, linked to China, Russia, Iran and North Korea. The core ban takes effect on January 1, 2027, and runs for 15 years from enactment, with the Commerce Department empowered to extend it indefinitely -- potentially shutting Chinese automakers out of the world's most profitable car market for a generation. Separate restrictions on Chinese heavy-duty trucks and buses run through 2032.",
    "The bill reached the president's desk after a bipartisan run through Congress. It was introduced in May 2026 by Republican Representative John Moolenaar of Michigan and Democratic Representative Debbie Dingell of Michigan, and won final House approval by 405 votes to 7 on December 17, after the Senate cleared an amended version by unanimous consent the day before. It was presented to the president on December 22. US lawmakers said the law is needed to protect American jobs and national security, and US automakers have strongly backed it, saying Chinese competitors could capture significant market share and threaten American manufacturing jobs.",
    "Beijing had already pushed back before the law was signed: China summoned General Motors and other US automakers last month over their support for the legislation, saying such action could undermine bilateral trade ties. China, the world's largest car market, increasingly relies on vehicle exports as domestic competition intensifies. Critics of the US law said it will deny American consumers access to affordable electric vehicles as US automakers scale back EV models.",
    "What happens next turns on the countermeasures Beijing announces. The car dispute lands in an already tense trade week: Washington also raised tariffs on Canadian passenger vehicles and auto parts to 35 per cent, drawing sharp condemnation from Ottawa. Any Chinese response aimed at US automakers, which sell heavily in China, would widen a confrontation that has already run through chips, tariffs and export controls.",
]

binance_paras = [
    "<strong>Jan 1 (SocialNews.XYZ)</strong> -- Binance Wallet said on Friday it had suspended a service provided by third-party Relay Protocol following a security incident that prompted Relay to halt operations across all supported blockchains, in the first major crypto security incident of 2027.",
    "Binance Wallet, the cryptocurrency wallet service of crypto exchange Binance, said its cross-chain bridge service had suspended the route provided by Relay and blacklisted the affected contracts, preventing users from granting new approvals to them. Relay Protocol enables users to transfer and swap cryptocurrencies between different blockchain networks.",
    "Relay paused swaps and bridges across every supported chain on Friday, with live checks of its public chains list showing all 59 listed networks disabled. Relay confirmed the incident in a post on X at 09:00 UTC, saying its services remained paused across all supported chains while it investigated, that it had taken additional precautionary measures, and that no user funds were at risk. Its status page later moved the incident to \"identified\", saying the team had found the source of the incident and was working on a fix, but it gave no timeline for service to resume.",
    "The scale of the loss is still unconfirmed. On-chain investigator ZachXBT flagged a suspected exploit of about $10.9 million on EVM-compatible chains in a Telegram alert at 08:25 UTC, pointing to two wallet addresses as suspected destinations for the drained funds. Relay has not confirmed that figure, disclosed what funds were drained, or said how the incident happened. Binance said the funds lost in the incident were held in Relay's custodial contracts, adding that it had not found any losses among users of Binance Wallet's cross-chain bridge service. As a security precaution, Binance advised users who had previously granted approvals to the protocol to review and revoke them through Binance Wallet's approval management.",
    "The incident arrives hours after crypto closed its worst year on record for security breaches, with hacks hitting a record $10 billion in 2026. Cross-chain bridges have long been among the weakest points in crypto infrastructure, because they rely on solvers or relayers -- third-party operators that front liquidity to settle transactions on the destination chain before reconciling on-chain -- and several large bridge exploits have drained hundreds of millions of dollars in past years. Binance noted that for cross-chain bridges officially announced as its partners, its $1 Million Cross-Chain Bridge Protection Program provides an additional layer of protection in the event of a security incident.",
    "For now, Relay users face a full outage with no restart date: the protocol says it will share further updates as more information becomes available, while Binance says it will continue to monitor the situation closely. The open questions are how much was actually taken, whose money it was, and whether Relay's claim that no user funds are at risk holds up once a full accounting is published.",
]

item1 = make_item(CHINA_TITLE, ['Top', 'Business'], [MAIN],
                  '#China #ChineseCars #TradeWar #Trump #Tariffs #socialnewsxyz',
                  CHINA_IMG, china_paras)
item2 = make_item(BINANCE_TITLE, ['Top', 'Business'], [MAIN],
                  '#Binance #Crypto #Relay #Security #socialnewsxyz',
                  BINANCE_IMG, binance_paras)

with open('missing.xml', encoding='utf-8') as f:
    text = f.read()

drops = ['Tencent orders all core businesses to rebuild around AI in 2027',
         'Chief Justice Roberts urges mutual respect among branches in year-end report']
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
for t in (CHINA_TITLE, BINANCE_TITLE):
    assert t not in seen['titles'], 'duplicate seen title: %s' % t
    seen['titles'].append(t)
seen['count'] = len(seen['titles'])
with open('seen-titles.json', 'w', encoding='utf-8') as f:
    json.dump(seen, f, indent=2, ensure_ascii=False)
    f.write('\n')

# Step 5a: delete dropped stories' images + metadata (China item uses a site
# photo, so no repo file applies to it).
for p in ['images/tencent-ai-overhaul-2027.jpg',
          'images/roberts-year-end-report-2026.jpg',
          'media-generation-tencent-ai-overhaul-2027-1798781635.json',
          'media-generation-roberts-year-end-report-2026-1798781665.json',
          'images/media-generation-tencent-ai-overhaul-2027-0-637a1c6f-255c-4d8c-9ec2-fdd811804f47.jpg',
          'images/media-generation-roberts-year-end-report-2026-0-67e28217-3cc2-47b2-bcfa-7490012cee22.jpg']:
    if os.path.exists(p):
        os.remove(p)
        print('deleted', p)
    else:
        print('not present', p)

print('new count in seen-titles:', seen['count'])
print('done')
