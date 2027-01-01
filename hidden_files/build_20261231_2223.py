#!/usr/bin/env python3
"""Feed refresh 2026-12-31 22:23 ET: add Zeldin acting UN ambassador +
Martinelli Panama sentencing; drop Noshki attack + NYT Iran civilians
(10-item cap)."""
import json, os, re, time, uuid
from email.utils import formatdate

REPO = os.path.expanduser('~/workspace/socialnews-missing-articles')
os.chdir(REPO)

ZELDIN_TITLE = "Trump names EPA chief Lee Zeldin acting US ambassador to the UN"
MART_TITLE = "Panama sentences ex-president Martinelli to 10 years in prison in Odebrecht case"

ZELDIN_IMG = 'https://agk4444.github.io/socialnews-missing-articles/images/zeldin-acting-un-ambassador-2026.jpg'
MART_IMG = 'https://agk4444.github.io/socialnews-missing-articles/images/martinelli-panama-sentencing-2026.jpg'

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

zeldin_paras = [
    "<strong>Washington, Dec 31 (SocialNews.XYZ)</strong> -- President Donald Trump announced on Thursday that Environmental Protection Agency Administrator Lee Zeldin will also serve as the acting United States ambassador to the United Nations, effective immediately, while continuing to lead the EPA.",
    "Trump made the announcement in a post on Truth Social, writing that Zeldin, in addition to his role as EPA administrator, where he is doing a fantastic job, will be the acting United States ambassador to the United Nations. Zeldin, 46, a former Republican congressman from New York and an Iraq War veteran, was sworn in as the 17th EPA administrator in January 2025. He said on social media that he was deeply humbled and honoured by the president's confidence in him to serve in both roles.",
    "Zeldin replaces Michael Waltz, who served as ambassador to the United Nations since September 2025 and leaves the post to become White House press secretary on January 1, the third person to hold that job in Trump's second term. Trump wrote that Zeldin will not only advocate for peace and stability across the globe, but will ensure that America is given credit for bringing peace through strength.",
    "The ambassador's post normally requires Senate confirmation, but Zeldin can serve in the acting role because he was already confirmed by the Senate for his EPA job. Under the Federal Vacancies Reform Act, his time in the acting role would be limited to 210 days unless Trump formally nominates him for the post. Trump did not say whether he intends to nominate a permanent replacement for Waltz.",
    "The appointment continues a pattern in Trump's second administration of giving cabinet-level officials more than one job at a time. It also lands at a difficult moment for the world body, which is facing one of the deepest crises since its founding: member states failed to agree on a successor to Secretary-General Antonio Guterres, who departs at the end of the year, leaving the organisation to enter 2027 under a caretaker chief for the first time in its history.",
    "What comes next turns on whether Trump puts Zeldin's name forward for the permanent post or keeps him as a caretaker envoy while he runs the EPA. Either way, Zeldin will have to juggle two demanding portfolios at once: leading the federal environmental agency at home while representing the United States at an institution whose funding and authority Washington has spent much of the year questioning.",
]

mart_paras = [
    "<strong>Panama City, Dec 31 (SocialNews.XYZ)</strong> -- A Panamanian court has convicted former President Ricardo Martinelli of money laundering and sentenced him to 10 years in prison over millions of dollars in bribes paid by Brazilian construction giant Odebrecht to secure public works contracts in the country.",
    "Martinelli, 74, who served as president from 2009 to 2014, was also fined 11.2 million dollars. Ten others were convicted and sentenced alongside him, including four former ministers, with prison terms ranging from 53 months and 10 days to 128 months. Eleven other defendants were acquitted. Panama's judiciary announced the ruling in a statement on Wednesday.",
    "The case centred on payments Odebrecht made between 2010 and 2014 to secure major public works contracts, according to prosecutors. Martinelli was accused of facilitating contracts benefiting the Brazilian construction giant and laundering money from the bribes. Three other defendants will face a separate trial before Panama's Supreme Court of Justice because of the immunity they enjoy as members of the Central American Parliament, and no trial date has been set.",
    "Martinelli will not go to prison, however. He followed the trial from Colombia, where he was granted asylum in May 2025, and his lawyer told reporters the next step would be an appeal and that his asylum would shield him from extradition. He was already sentenced to more than 10 years in prison in 2023 for money laundering in connection with the 2010 purchase of a newspaper publishing company, in a separate case.",
    "The Odebrecht affair is one of the largest corruption scandals in Latin American history. The Brazilian company admitted in 2016 to paying hundreds of millions of dollars in bribes across the region to win infrastructure contracts, and its disclosures have brought down presidents, ministers and business leaders in a dozen countries. In Panama, the case has dragged on for years through appeals, delays and political fights, and the sentencing is the most significant verdict yet against a former head of state in the affair.",
    "Whether the sentence ever catches up with Martinelli now depends on the appeal and on Colombia's willingness to keep sheltering him. For Panama, the verdict closes one chapter of a scandal that has shadowed its politics for a decade, but the separate Supreme Court trial and the long appeal process mean the Odebrecht saga is not over yet.",
]

item1 = make_item(ZELDIN_TITLE, ['Top', 'Politics'], [POLITICS, MAIN],
                  '#Zeldin #UN #Trump #EPA #Waltz #socialnewsxyz',
                  ZELDIN_IMG, zeldin_paras)
item2 = make_item(MART_TITLE, ['Top', 'International'], [MAIN],
                  '#Martinelli #Panama #Odebrecht #Corruption #socialnewsxyz',
                  MART_IMG, mart_paras)

with open('missing.xml', encoding='utf-8') as f:
    text = f.read()

drops = ['Militants kill 18 Pakistani soldiers in drone attack on border post in Balochistan',
         'Israeli strikes killed at least 400 civilians in Iran, nine-month Times investigation finds']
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
for t in (ZELDIN_TITLE, MART_TITLE):
    assert t not in seen['titles'], 'duplicate seen title: %s' % t
    seen['titles'].append(t)
seen['count'] = len(seen['titles'])
with open('seen-titles.json', 'w', encoding='utf-8') as f:
    json.dump(seen, f, indent=2, ensure_ascii=False)
    f.write('\n')

# Step 5a: delete dropped stories' images + metadata.
for p in ['images/noshki-pakistan-border-attack-2026.jpg',
          'images/media-generation-noshki-pakistan-border-attack-2026-1798756314.json',
          'images/nyt-iran-civilian-strikes-2026.jpg',
          'images/media-generation-nyt-iran-civilian-strikes-2026-1798756320.json']:
    if os.path.exists(p):
        os.remove(p)
        print('deleted', p)

print('new count in seen-titles:', seen['count'])
print('done')
