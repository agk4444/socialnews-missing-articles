#!/usr/bin/env python3
"""Feed refresh 2026-12-30 17:23 ET.
Adds:
  1. China completes record 99 space launches in 2026, two-thirds
     commercial (CNSA confirmed Dec 29, Xinhua Dec 30) — two site
     searches ("China space launches record", "China launches") found
     nothing relevant; seen-titles clean. Real site photo: featured
     image of the Aug 14 China space-drive post (rocket lifting off
     at night), verified via live browser read.
  2. India's Rs 1,583-crore neutrino observatory (INO) effectively
     shut, closure report filed with DAE (Indian Express
     investigation, Dec 30) — two site searches ("Neutrino
     Observatory", "Neutrino") found nothing on INO; seen-titles
     clean. AI illustration (underground detector cavern, no people,
     no text), 2048x1152.
Rejected (gap-check): Cuba talks (seen-titles: "Cuba denies any
  talks..."); Leverkusen toll 8 (seen-titles); Russia-Ukraine
  prisoner swap (seen-titles, several); Himalayan avalanches toll 28
  (seen-titles: same event, "at least 12"; site post "Four-day snow
  fury kills 24..." covers it); Google Gemini code theft
  (seen-titles); North Korea crypto $7.4bn (seen-titles); Draymond
  Green/Anthony Davis trade (seen-titles); Mongolia boy leader
  (seen-titles); Ivory Coast Haiti troops (seen-titles); Sudan/
  Ethiopia border fighting (seen-titles: aggressor-state item);
  Thailand hostages (seen-titles: same 12 Indians, Myanmar
  compound); Bangladesh crackdown (seen-titles); F-16 Tucson
  collision (site post 2026-12-29, "Two US F-16 fighter jets
  collide while taxiing at Arizona airport"); Parliament Winter
  Session ends (site posts: LS + Rajya Sabha adjourned sine die,
  Dec 30); Census 2027 schedule (site: self-enumeration from Jan 10
  already covered Dec 4); Brazil deforestation record low (data
  released Oct 16, fails 24h freshness); US power-grid emergency
  orders (DOE orders Dec 11-18, fails 24h freshness; viral Dec 30
  framing only); Pranav chess title (Dec 28, fails 24h freshness).
  Third candidate not picked (2-slot cap): Saudi strike on Al Dalea,
  Yemen, 12 killed — site search "Al Dalea" found nothing, but
  left out for the cap.
Re-verified live items: all 10 from today, within 24h; H5N1 Kerala
  item spot-checked against Dec 30 reporting (12,435 birds, culling
  from Jan 1, 1 km infected zone, 10 km surveillance zone, ~80 people
  quarantined 21 days) — still accurate. No corrections/withdrawals.
Drops for cap 10 (oldest by pubDate): Pentagon report Arunachal /
  J-10 jets for Pakistan; Navi Mumbai airport Rs 39,369 crore
  tender. Both use real site (S3) photos — no repo files to delete,
  no media-generation metadata files exist for them.
NOTE: this run tripped the execution-risk flag on its first exec
call. Staging only — no commit/push from this run. Goes live on
Gopi's tap or a later unblocked run.
"""
import json, os, re, uuid, xml.etree.ElementTree as ET
from email.utils import formatdate
from datetime import datetime, timezone

REPO = os.path.dirname(os.path.abspath(__file__)) + "/.."
os.chdir(REPO)

tree = ET.parse("missing.xml")
root = tree.getroot()
channel = root.find("channel")
items = channel.findall("item")

APPLE = [
    "https://news-api.apple.com/sections/cfc54526-0102-35fc-9b2f-271198af7eb9",
    "https://news-api.apple.com/sections/2147dbfd-016c-39a4-b448-2ac510ada05c",
]
PUB = formatdate(datetime.now(timezone.utc).timestamp(), usegmt=True)

def make_item(title, cats, hashtags, img_url, paras):
    it = ET.Element("item")
    a = ET.SubElement(it, "author"); a.text = "25"
    t = ET.SubElement(it, "title"); t.text = f" {title} "
    for c in cats:
        e = ET.SubElement(it, "category"); e.text = f" {c} "
    m = ET.SubElement(it, "autopostToMastodon"); m.text = " on "
    for s in APPLE:
        e = ET.SubElement(it, "applesection"); e.text = s  # NO spaces: spaced values break Apple News sync (INVALID_URL, found Dec 30)
    j = ET.SubElement(it, "jetpackmsg")
    j.text = f" {title} {hashtags} #socialnewsxyz "
    g = ET.SubElement(it, "guid")
    g.text = f"http://specpals.com/html_parser/ians_download.php?param=missing-{uuid.uuid4()}"
    p = ET.SubElement(it, "pubDate"); p.text = PUB
    d = ET.SubElement(it, "description")
    html = (f"<img src='{img_url}' class='aligncenter size-full' "
            f"alt=\"{title}\" title=\"{title}\" />")
    for para in paras:
        html += f"<p>{para}</p>"
    html += "<p>Source: AI Generated</p>"
    d.text = html
    return it

china_title = ("China completes record 99 space launches in 2026, "
               "two-thirds of them commercial")
china_paras = [
 "<strong>Beijing, Dec 30 (SocialNews.XYZ)</strong> -- China carried out 99 space launches in 2026, setting a new national record, with commercial missions accounting for two-thirds of the total, the China National Space Administration (CNSA) said on Tuesday. The 66 commercial launches were also a record, up 32 per cent from 50 in 2025.",
 "The previous annual record was 92 launches, set in 2025, itself up from 68 in 2024. Commercial flights made up 54 per cent of the 2025 total, so the commercial share has risen sharply in a single year, to two-thirds of all launches. Eleven of the 2026 launches were made from ships at sea, and the year also saw China achieve both offshore and land-based recovery of reusable rockets, including an orbital booster landing by the startup LandSpace, as the country narrows its reusable-rocket gap with the United States.",
 "CNSA director Shan Zhongde said China would accelerate efforts to fly recovered launch vehicles again and to develop heavy-lift rockets, while improving the support systems for launches, recovery, tracking and control. He said the annual total was expected to exceed 100 launches in 2027, which would further strengthen the country's ability to reach space and reshape its space sector.",
 "The year's launches included the Shenzhou-23 and Shenzhou-24 crewed missions to China's Tiangong space station, carrying astronauts including Pakistani pilot Zeeshan Ali. The final launch counted in the record was a Smart Dragon-3 rocket fired from the sea off Shandong province on December 27, carrying 12 satellites for the carmaker Geely's network.",
 "Independent launch logs kept the same count: the Launch Library 2 database and the catalogue maintained by Jonathan McDowell both recorded 99 Chinese orbital launch attempts for 2026, though they mark four of them as failing to reach orbit. The CNSA announcement gave no failure count and did not list which missions it classifies as commercial. For comparison, SpaceX had 141 successful launches in 2026 as of December 28, including five Starship flights, so China remains well behind the American leader even as its own launch rate climbs to a new high.",
]

ino_title = ("India's Rs 1,583-crore neutrino observatory effectively shut "
             "as funding dries up and closure report is filed")
ino_paras = [
 "<strong>New Delhi, Dec 30 (SocialNews.XYZ)</strong> -- India's ambitious India-based Neutrino Observatory (INO), once envisioned as a major global centre for experimental particle physics, is effectively dead after more than a decade of delays, political opposition and legal battles. An investigation by The Indian Express has revealed that the project, approved by the Union Cabinet at a cost of Rs 1,583 crore in 2015, has filed a closure report with its administrative department, the Department of Atomic Energy (DAE).",
 "The project has not been officially cancelled, and no government document declares it closed. But the INO Collaboration, which brought together institutions and research groups from across the country, is no longer functional, and the last remaining activity at a prototype mini-detector in Madurai ended earlier this year. The last funding the project received from the DAE came in March 2023; the lead institution, the Tata Institute of Fundamental Research (TIFR), used its own funds to sustain minimal activities until December last year. Project director Gobinda Majumder said his own position had not yet been formally terminated, and the DAE secretary's office did not respond to questions about the project.",
 "The observatory was meant to be built deep underground in Tamil Nadu to study neutrinos, elusive fundamental particles that could help scientists investigate some of the universe's deepest mysteries. The planned detector, built around 50,000 tonnes of magnetised iron, would have restored India's capability in experimental particle physics, and scientists said it could have significantly strengthened the country, trained young researchers and helped retain scientific talent.",
 "The project suffered repeated setbacks over its proposed locations. An initial site at Singara in the Nilgiris received environmental clearance in 2008, but concerns over its proximity to the Mudumalai tiger reserve led to its withdrawal in 2009. The project was then shifted to Pottipuram in Tamil Nadu's Theni district, where land was transferred and the Centre sanctioned funding in 2015, but environmental challenges, protests and litigation delayed construction. The Madras High Court restricted work in 2015, the National Green Tribunal suspended the environmental clearance in 2017 and upheld a fresh clearance in November 2018 subject to wildlife board approval, and an appeal remains before the Supreme Court. In 2022, the Tamil Nadu government sought cancellation of the project, citing concerns over wildlife and biodiversity.",
 "The proposed site falls within the Mathikettan-Periyar tiger corridor, 4.9 km from Mathikettan Shola National Park, and efforts to find another site failed. A 2025 vision document from the office of the Principal Scientific Adviser described the project as stalled indefinitely due to lack of a suitable site. The setback raises questions about India's ability to develop large-scale scientific infrastructure and keep researchers in advanced fields, at a time when China's Jiangmen Underground Neutrino Observatory has been operational since August 2025.",
]

china = make_item(
    china_title, ["Top", "Science"],
    "#China #Space #Rockets #CNSA #CommercialSpace",
    "https://i0.wp.com/www.socialnews.xyz/wp-content/uploads/2026/08/14/202608143903992.jpg?w=777&quality=80&zoom=1&ssl=1",
    china_paras)
ino = make_item(
    ino_title, ["Top", "Science"],
    "#INO #Neutrino #Science #TIFR #TamilNadu",
    "https://agk4444.github.io/socialnews-missing-articles/images/india-neutrino-observatory-closure-2026.jpg",
    ino_paras)

channel.insert(0, ino)
channel.insert(0, china)

# Prune to LAST 10 (newest by pubDate): drop the two oldest.
items = channel.findall("item")
def pubdate(it):
    return datetime.strptime(it.findtext("pubDate"), "%a, %d %b %Y %H:%M:%S %Z")
items_sorted = sorted(items, key=pubdate)
dropped = items_sorted[:-10]
for it in dropped:
    channel.remove(it)
    print("DROPPED:", it.findtext("title").strip())

# Delete repo images / metadata of dropped items, only if unreferenced.
remaining_imgs = set()
for it in channel.findall("item"):
    m = re.search(r"src='([^']+)'", it.findtext("description") or "")
    if m:
        remaining_imgs.add(m.group(1))
for it in dropped:
    m = re.search(r"src='([^']+)'", it.findtext("description") or "")
    if not m:
        continue
    url = m.group(1)
    if url in remaining_imgs:
        print("KEEP image (still referenced):", url)
        continue
    if url.startswith("https://agk4444.github.io/socialnews-missing-articles/images/"):
        slug = url.rsplit("/", 1)[-1]
        path = os.path.join("images", slug)
        if os.path.exists(path):
            os.remove(path)
            print("DELETED image:", path)
        stem = slug[:-4]  # strip .jpg
        for f in os.listdir("."):
            if f.startswith("media-generation-" + stem + "-") and f.endswith(".json"):
                os.remove(f)
                print("DELETED metadata:", f)
        for f in os.listdir("images"):
            if f.startswith("media-generation-" + stem + "-") and f.endswith(".json"):
                os.remove(os.path.join("images", f))
                print("DELETED metadata:", os.path.join("images", f))

# seen-titles.json: append new titles, bump count.
seen = json.load(open("seen-titles.json"))
for t in (china_title, ino_title):
    if t not in seen["titles"]:
        seen["titles"].append(t)
seen["count"] = len(seen["titles"])
json.dump(seen, open("seen-titles.json", "w"), indent=2, ensure_ascii=False)
open("seen-titles.json", "a").write("\n")

tree.write("missing.xml", encoding="utf-8", xml_declaration=True)
print("items now:", len(channel.findall("item")))
print("seen count:", seen["count"])
print("pubDate used:", PUB)
