#!/usr/bin/env python3
"""Feed refresh 2026-12-30 06:23 ET.
Adds:
  1. Twelve Indians lured by Thailand job offers say they are held in a
     Myanmar cyber-scam compound and appeal for rescue (NDTV/Inshorts,
     Dec 30) — two site searches (Myanmar Indians; cyber scam Thailand)
     found no post on this story; seen-titles clean. Claims framed as
     alleged/unverified, per the reports. AI illustration (river border
     + fenced compound, no people, no fake documentary).
  2. Death toll rises to eight in Leverkusen building blast as police
     suspect resident deliberately caused explosion (Reuters, Dec 30) —
     follow-up development: site posts 7975079/7975153 cover the collapse
     itself (Dec 28-29) but predate the deliberate-blast suspicion and the
     toll rising to 8. Real site photo from gallery 7975153.
Rejected (gap-check): F-16 Tucson collision (site post 7977271); Pranav V
World Rapid chess win (site post 7975918); Nipah Telangana (WHO notice
Dec 19, fails 24h freshness; site has Dec 27 Nipah post); California
storm emergency expansion (proclamation Dec 24, fails 24h; site post
7977433 covers the storms); UN $37bn aid appeal (site post 7962474,
Dec 23); Wyoming emergency, Mongolia enthronement, Gemini code theft,
Kashmir avalanches, Taiz stories (all in seen-titles.json); ISS cooling
repair (same story as seen-titles spacewalk item); Leverkusen collapse
itself (site posts; only the follow-up development is added).
Drops for cap 10 (oldest by pubDate): Jazan tanker projectile;
Kailua-Kona brush fire. Deletes both repo images (no metadata files).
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
    "https://news-api.apple.com/sections/8238371c-d4eb-31f3-bd29-fbda9131437a",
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
        e = ET.SubElement(it, "applesection"); e.text = f" {s} "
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

thailand_title = ("Twelve Indians lured by Thailand job offers say they are "
                  "held in Myanmar cyber-scam compound and appeal for rescue")
thailand_paras = [
 "<strong>Bengaluru, Dec 30 (SocialNews.XYZ)</strong> -- Twelve Indians who say they were lured to Thailand by online job offers promising salaries of up to Rs 1.5 lakh a month have appealed for rescue, saying they were instead taken across the border into Myanmar and forced to work in a cyber-scam compound. In a video message released on Wednesday, one of them appealed to Prime Minister Narendra Modi and Karnataka Chief Minister D.K. Shivakumar to bring the group home safely.",
 "Shivakumar, a resident of Rajarajeshwari Nagar in Bengaluru, says he left for Thailand on November 19 after receiving what he now believes was a fake offer letter for a data entry or sales job. After clearing immigration in Thailand, he says the group was handed over to people linked to a scam operation near the Thailand-Myanmar border. They were then taken across a river into Myawaddy in Myanmar, first kept in a room in a military-controlled area and later locked in a shed-like structure inside a guarded compound, according to his account.",
 "Inside the compound, Shivakumar alleges, the captives were forced to run online scams targeting people in the United States, including fraudulent investment schemes and cryptocurrency-related fraud, and conversations in which captives posed as women. He says workdays ran to nearly 15 hours, their mobile phones and passports were confiscated, and refusal brought beatings, confinement and threats.",
 "When he asked to return home, Shivakumar says he was told to pay Rs 10 lakh, and when he could not pay he was held for three days without food. A larger demand of Rs 15 lakh for each captive's release was also reported in the account. He further claimed that more than 300 Indians in total, including young men and women, many of them from Karnataka, were trapped at the facility, but that larger figure has not been confirmed.",
 "The claims have not been independently verified, and no rescue or official government response had been reported in the account published on Wednesday. The case follows a pattern Indian authorities have repeatedly warned about, in which overseas job advertisements are used to trap Indians in scam compounds across Southeast Asia. What happens next turns on whether the authorities can verify the group's account and trace the compound, and on how quickly the Centre and the Karnataka government act on the video appeal.",
]

leverkusen_title = ("Death toll rises to eight in Leverkusen building blast as "
                    "police suspect resident deliberately caused explosion")
leverkusen_paras = [
 "<strong>Leverkusen, Dec 30 (SocialNews.XYZ)</strong> -- The death toll from the explosion that brought down a residential building in the western German city of Leverkusen has risen to eight, after the body of the last person reported missing was recovered from the site on Wednesday. Prosecutors and police say the blast may have been deliberately caused by a resident of the building.",
 "The fatal explosion struck in the early hours of Monday, December 28, collapsing a four-storey residential building in the Alkenrath district on Maria-Terwiel-Strasse. Police received a report at about 3:33 a.m. local time that the multi-family building had partly collapsed after reports of explosion sounds. Rescue teams worked through the rubble for two days, and the toll climbed from two dead in the first hours to seven on Wednesday morning, with one person still missing, before the final body was found.",
 "Authorities said they were investigating a 56-year-old resident of the building on suspicion of causing a fatal explosion. The suspect was seriously injured in the collapse and remains in hospital, where his condition has prevented investigators from questioning him. He has not been named, and prosecutors have given no motive.",
 "Investigators searched the suspect's car and are examining electronic devices recovered from the rubble, including mobile phones and a tablet believed to belong to him. They are also examining video footage that may show a glow of fire inside the building shortly before the collapse, but said the exact cause and possible motive remained unclear.",
 "The deliberate-blast theory is an initial suspicion at this stage, not a proven cause, and any motive claims circulating online should be treated with caution until prosecutors publish evidence. The investigation now turns on what the recovered devices and footage show, and on whether the injured suspect can be questioned once his condition allows.",
]

new_items = [
    make_item(thailand_title, ["Top", "National"],
              "#Thailand #Myanmar #CyberFraud",
              "https://agk4444.github.io/socialnews-missing-articles/images/indians-held-hostage-myanmar-scam-compound-2026.jpg",
              thailand_paras),
    make_item(leverkusen_title, ["Top", "World"],
              "#Leverkusen #Germany #Explosion",
              "https://s3.socialnews.xyz/wp-content/uploads/2026/12/29/20261229001-scaled.jpg?v=1798522302",
              leverkusen_paras),
]

for it in reversed(new_items):
    channel.insert(0, it)
    print("ADDED:", it.findtext("title").strip())
dropped = []
while len(channel.findall("item")) > 10:
    it = channel.findall("item")[-1]
    channel.remove(it)
    dropped.append(it)
    print("DROPPED:", it.findtext("title").strip())

# Delete dropped repo images + metadata (only if no remaining item uses them).
live_descs = " ".join((i.findtext("description") or "") for i in channel.findall("item"))
for it in dropped:
    desc = it.findtext("description") or ""
    m = re.search(r"agk4444\.github\.io/socialnews-missing-articles/images/([\w\-]+\.jpg)", desc)
    if m:
        slug = m.group(1)
        if slug not in live_descs:
            for path in [f"images/{slug}"] + \
                       [f"images/{f}" for f in os.listdir("images") if f.startswith("media-generation-") and slug.replace(".jpg", "") in f]:
                if os.path.exists(path):
                    os.remove(path)
                    print("DELETED FILE:", path)
            for f in os.listdir("."):
                if f.startswith("media-generation-") and slug.replace(".jpg", "") in f:
                    os.remove(f)
                    print("DELETED FILE:", f)

tree.write("missing.xml", encoding="utf-8", xml_declaration=True)

# seen-titles.json
with open("seen-titles.json") as f:
    seen = json.load(f)
for title in (thailand_title, leverkusen_title):
    if title not in seen["titles"]:
        seen["titles"].append(title)
        seen["count"] += 1
with open("seen-titles.json", "w") as f:
    json.dump(seen, f, indent=2, ensure_ascii=False)
    f.write("\n")
print("seen-titles count:", seen["count"])

# Verify.
t2 = ET.parse("missing.xml")
n = len(t2.getroot().findall(".//item"))
print("items:", n)
assert n == 10, n
