#!/usr/bin/env python3
"""Feed refresh 2026-12-30 05:23 ET.
Adds:
  1. Bangladesh launches nationwide security crackdown after Hasina's failed
     return leaves at least 17 dead (Reuters, Dec 30) — site post 7977830
     covers the unrest/office demolition but NOT the crackdown/Army deployment.
     Real site photo from 7977830 (same unrest).
  2. Security forces bust underground Maoist arms factory in Andhra Pradesh's
     Polavaram forests (PTI, Dec 30) — two site searches found no Polavaram
     post. AI illustration (no real-person likeness, no fake documentary).
Rejected (gap-check): Mozambique beheadings (site post 7972571, IANS);
UNSC emergency meeting on Cuba (site posts 7977446, 7977153, 7977594);
Gemini code theft, Gaza 75,000 toll, Cuba severs ties, Serbia Saicic win,
NK crypto $7.4bn, Kashmir avalanches, Zamfara 18, Owerri crash, Beirut
blasts, Sudan/Ethiopia, Paraguay floods, Sikh temple shooting, Mocha strike,
Leverkusen collapse, Iran tanker blasts (all in seen-titles.json);
Telangana delimitation resolution (site post 7977578); Indian space startups
$350m (ISpA note is Dec 16, fails 24h freshness).
Drops for cap 10 (oldest by pubDate): FAA narrows Cuba airspace ban;
Singapore Pools breach. Deletes Singapore Pools repo image + metadata
(FAA item used a site S3 photo, no repo file).
"""
import json, os, uuid, xml.etree.ElementTree as ET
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

bangladesh_title = ("Bangladesh launches nationwide security crackdown after "
                    "Hasina's failed return leaves at least 17 dead")
bangladesh_paras = [
 "<strong>Dhaka, Dec 30 (SocialNews.XYZ)</strong> -- Bangladesh has launched a nationwide security operation involving the army, police and intelligence agencies after ousted Prime Minister Sheikh Hasina's failed attempt to return from India sparked deadly violence across the country, raising fears of a wider crackdown on her party and its supporters.",
 "Home Minister Salahuddin Ahmed announced the operation late on Tuesday, saying it was aimed at eliminating \"terrorism\" and would take effect immediately. \"The army has been deployed in several districts as part of the joint operation,\" he told reporters. \"A nationwide joint operation to uproot terrorism will continue from this very moment.\" The army, police, Border Guard Bangladesh, the Special Response Battalion and intelligence agencies will carry out the campaign together, with troops already deployed in five districts, including Gopalganj and surrounding areas.",
 "The announcement followed clashes that killed at least 17 people and injured nearly 200 across the country on Monday, the day Hasina tried to return. Nearly 30 people have been killed this month in clashes involving Hasina supporters, security forces and rival political groups. At least nine people were killed on Monday near a bridge linking Gopalganj and neighbouring Narail district, where security forces blocked Hasina supporters heading towards the Benapole border crossing with India, hospital authorities said.",
 "Hasina attempted to cross the border at Benapole on Monday but was escorted back by Indian security forces as machete-wielding crowds approached from Bangladesh. The Awami League had called a 48-hour shutdown for December 29 and 30 to protest against what it called attempts to prevent her return and the reported shooting of party activists by law enforcement personnel near the Kalna Bridge in Narail. Gopalganj remained paralysed on Wednesday, with road links to 11 districts in the southwestern region disrupted.",
 "The operation will focus on restoring law and order, recovering illegal firearms and explosives, including improvised explosive devices, and arresting those involved in the violence, Ahmed said. The crackdown risks deepening political divisions in Bangladesh, where the activities of Hasina's Awami League remain banned but the party retains a support base. Bangladesh has repeatedly sought Hasina's extradition from India but opposes her voluntary return, fearing it could allow her to portray herself as a political martyr. New Delhi said on Tuesday that extradition requires \"careful processing at multiple levels, including judicial\", and that Hasina had made a voluntary decision to return to her country.",
 "Hasina, who ruled Bangladesh for 20 years in total, fled to India in August 2024 after a deadly uprising against her government. A Bangladesh court sentenced her to death in absentia in November 2025 for crimes against humanity linked to a crackdown on protesters that the United Nations said killed more than 1,400 people. What happens next turns on whether the joint operation restores calm or fuels further confrontation, and whether Hasina, who has vowed to try again, makes another attempt to return.",
]

maoist_title = ("Security forces bust underground Maoist arms factory in "
                 "Andhra Pradesh's Polavaram forests")
maoist_paras = [
 "<strong>Polavaram, Dec 30 (SocialNews.XYZ)</strong> -- Security forces have unearthed a secret underground arms and ammunition manufacturing unit run by the outlawed Communist Party of India (Maoist) in the forests of Polavaram district in Andhra Pradesh, seizing a haul estimated at roughly three truckloads of weapons, explosives and manufacturing equipment.",
 "A joint operation by the Central Reserve Police Force (CRPF), the Polavaram district police and the CRPF's CoBRA unit on Tuesday uncovered a Barrel Grenade Launcher (BGL) shell manufacturing unit and an ammunition workshop on Karriguttalu Hills, near Chintur village, at the tri-junction of Andhra Pradesh, Chhattisgarh and Telangana. The operation was based on intelligence inputs from the Andhra Pradesh State Intelligence Bureau. The facility was hidden in a bunker about 15 feet below the ground.",
 "The teams recovered 490 BGL shell bases and 490 BGL shell bodies, along with 148 kg of copper sheets, 13 heavy iron sheets used for making shell bases and fins, nipple rods, striker rods, cartridges, launcher barrels, a grenade launcher, rocket launchers and 15 live shells, among other raw material. \"We have busted a Maoist arms and ammunition manufacturing unit in the forest area and seized weapons, live shells and equipment used for manufacturing ammunition,\" Polavaram Superintendent of Police K. Chakravarthi said at a joint press conference.",
 "Police said the unit belonged to the technical, research and development wing of the People's Liberation Guerrilla Army (PLGA) Battalion of the CPI (Maoist), once headed by Madvi Hidma, who was killed in an encounter in Andhra Pradesh in November 2025. The recovery indicated that the Maoists were preparing to manufacture BGL weapons, shells and rocket launchers locally to sustain their guerrilla operations, the SP said, adding that the site was an organised facility for making and assembling ammunition rather than merely storing it.",
 "The seizure is the second major recovery in the region in as many months: 670 live BGL shells were seized in the same area in November. Security forces are continuing surveillance and intelligence operations in the border areas and working to identify and dismantle the Maoist insurgency's logistical and weapons-manufacturing networks. The bust disrupts a major supply source for the insurgents at a time when the government has vowed to end left-wing extremism in the country, and investigators are now tracing how the raw material reached the forest workshop and who else was involved in running it.",
]

new_items = [
    make_item(bangladesh_title, ["Top", "World"],
              "#Bangladesh #SheikhHasina #Dhaka",
              "https://s3.socialnews.xyz/wp-content/uploads/2026/12/30/202612304066587.jpg?v=1798619446",
              bangladesh_paras),
    make_item(maoist_title, ["Top", "National"],
              "#Maoist #AndhraPradesh #Polavaram",
              "https://agk4444.github.io/socialnews-missing-articles/images/maoist-arms-factory-polavaram-2026.jpg",
              maoist_paras),
]

# Drop from the end of the file (feed is newest-first, so the tail is the
# oldest) until only 10 remain. Positional, not pubDate-sorted: two items
# can share a pubDate second and a sort would drop the wrong one.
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
    import re
    m = re.search(r"agk4444\.github\.io/socialnews-missing-articles/images/([\w\-]+\.jpg)", desc)
    if m:
        slug = m.group(1)
        if slug not in live_descs:
            for path in [f"images/{slug}"] + \
                       [f"images/{f}" for f in os.listdir("images") if f.startswith("media-generation-") and slug.replace(".jpg", "") in f]:
                if os.path.exists(path):
                    os.remove(path)
                    print("DELETED FILE:", path)

tree.write("missing.xml", encoding="utf-8", xml_declaration=True)

# seen-titles.json
with open("seen-titles.json") as f:
    seen = json.load(f)
for title in (bangladesh_title, maoist_title):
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
