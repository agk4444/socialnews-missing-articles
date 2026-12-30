#!/usr/bin/env python3
"""Feed refresh 2026-12-30 07:23 ET.
Adds:
  1. Former US ambassador Victor Rocha stripped of American citizenship
     after decades spying for Cuba (DOJ, Dec 29) — four site searches
     (Rocha; Victor Rocha citizenship; ambassador spying Cuba; stripped
     citizenship) found no site post; seen-titles clean. AI illustration
     (federal courthouse + scales of justice, no person, no text).
  2. Sole survivor of Nigeria XEJet crash dies, taking death toll to five
     as airline grounds flights (Dec 30) — follow-up development: site post
     7977106 covers the crash itself (four dead, co-pilot survives) but
     predates the survivor's death and the flight suspension. Real site
     photo from 7977106.
Rejected (gap-check): Hormuz Indian sailor killed (site posts 7975718,
7975206 cover MV Ocean Freedom/Fernando fully); Davis-Warriors trade,
NK crypto $7.4bn, Anthropic device-check, Gaza 75,000, Kashmir avalanches,
Serbia Saicic win, Paraguay floods, Zamfara 18, Sikh temple shooting,
Mozambique beheadings, Cuba severs ties, Sudan/Ethiopia, Beirut blasts,
Mocha toll update, Owerri crash itself, Hawaii brush fire (all in
seen-titles.json); Indian space startups $350m (ISpA note Dec 16, fails
24h freshness); Cardinals Ossenfort (seen-titles). Chicago budget, Jagan
discharge pleas, Telangana drought aid, Japan executions, Harry Potter
premiere record survived gap-check but were not picked (2-slot cap).
Drops for cap 10 (oldest by pubDate): Kim Jong Un Cuba statement
(site S3 photo, no repo file); South Korea zero foreign adoptions
(tied 07:31:34 GMT with Shiffrin; stable sort dropped it first).
Deletes South Korea repo image (no metadata file existed).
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

rocha_title = ("Former US ambassador Victor Rocha stripped of American "
               "citizenship after decades spying for Cuba")
rocha_paras = [
 "<strong>Washington, Dec 30 (SocialNews.XYZ)</strong> -- Former United States ambassador Victor Manuel Rocha has been stripped of his American citizenship, closing a civil case against one of the highest-ranking American officials ever convicted of spying for Cuba. The Justice Department said on Tuesday that a federal judge in Miami had entered a judgment revoking the naturalization Rocha obtained in 1978, nearly half a century ago.",
 "US District Judge Kathleen M. Williams signed a consent judgment on December 23, and the order was entered on the docket of the Southern District of Florida on Monday, December 28. It cancels Rocha's naturalization retroactively to September 17, 1978, the day the Colombian-born diplomat took his citizenship oath, and permanently bars him from claiming any rights or benefits under that citizenship. Within 21 days of the order, he must surrender his naturalization certificate, all valid or expired American passports and passport cards, enhanced driver's licences and any other documents evidencing his citizenship. An in-person compliance hearing has been set for January 22, 2027.",
 "Rocha, 76, admitted in April 2024 that he had secretly supported Cuba's clandestine intelligence-gathering mission against the United States by serving as a covert agent of its intelligence services, beginning in or around 1973, five years before he became a naturalized citizen. In his response to the denaturalization case, his legal team contended that he did not formally agree to work for Havana until 1979, months after taking his oath, but he consented to losing his citizenship. Federal prosecutors charged him in 2023 with offences tied to spying for Cuba and passport fraud, and a judge sentenced him to 15 years in prison in April 2024 after he pleaded guilty to acting as an illegal agent of a foreign government and defrauding the United States.",
 "Rocha rose through the ranks of the American government while covertly serving Havana, eventually becoming ambassador to Bolivia during the administrations of Bill Clinton and George W. Bush. Prosecutors said he had boasted to an undercover FBI agent that his spy work on behalf of Havana was \"more than a grand slam\" against the American \"enemy\". The Justice Department filed its civil denaturalization action in May 2026, alleging that Rocha had made multiple false representations under penalty of perjury when he applied for citizenship, including about his belief in the Constitution and the American form of government. The court revoked his naturalization on the finding that the representation was untrue.",
 "\"Rocha obtained American citizenship through lies while he dedicated his life to advancing the scourge of Communism and secretly worked to undermine the United States -- which had generously welcomed him -- in favor of his true master, the Republic of Cuba,\" said Jonathan D. Guynn, the acting assistant attorney general for the Justice Department's Civil Division. South Florida acting US Attorney Yara Lorenzo Klukas said the revocation sent a clear message that those who obtain American citizenship through lies and deception will be held accountable, no matter how many years have passed. The ruling comes as Washington's confrontation with Havana has escalated sharply, with the judgment entered on the same day the United States carried out military strikes on a naval shipyard in the Cuban capital.",
]
xejet_title = ("Sole survivor of Nigeria XEJet crash dies in hospital, taking "
              "death toll to five as airline grounds flights")
xejet_paras = [
 "<strong>Lagos, Dec 30 (SocialNews.XYZ)</strong> -- The sole survivor of the XEJet plane crash near Owerri in south-eastern Nigeria has died in hospital, bringing the death toll to five -- everyone who was on board the aircraft. First Officer Benita Ndoms, the co-pilot, died at about 2 a.m. on Wednesday at the Federal Medical Centre in Owerri, where she had been in intensive care since being pulled from the wreckage on Monday night.",
 "Nigeria's Minister of Aviation and Aerospace Development, Festus Keyamo, announced her death on Wednesday morning during an appearance on Channels Television's Sunrise Daily programme. He said Ndoms had suffered extensive burns, covering about 95 per cent of her body, and that doctors had been working to save her life. The Federal Government had arranged an air ambulance to move her to Abuja for advanced treatment, but she died before the transfer could take place.",
 "The Embraer ERJ-145 aircraft, registration 5N-BZN, operated by Nigerian airline XEJet, was flying from the capital, Abuja, to Owerri on Monday night, December 28, when it crashed at Afiogu Village while approaching Sam Mbakwe International Cargo Airport. It had requested landing clearance from Owerri air traffic control at about 9:53 p.m. The aircraft was carrying five crew members and was due to pick up passengers in Owerri. The four others on board who died at the scene were Captain Sergiy Sharayevskyy, a Ukrainian national, cabin crew members Amina Abu and Goodness Victoria Uzowuihe, and flight engineer Okousun Erie-Queensley Okweriata.",
 "XEJet has suspended all scheduled flights from Wednesday, December 30, and voluntarily withdrawn its Embraer ERJ-145 and Bombardier CRJ-200 aircraft from service to allow a comprehensive review of its operations, systems and procedures. In a statement signed by Group Chief Executive Officer Emmanuel Ayuba Iza, the airline said the decision was voluntary and precautionary and had not been prompted by a directive from the Nigerian Civil Aviation Authority, although the regulator had been consulted. Scheduled flights will resume only after the review is completed and cleared through the appropriate safety and regulatory channels.",
 "The Nigerian Safety Investigation Bureau has opened an investigation and recovered the aircraft's flight recorder, known as the black box, from the wreckage. Investigators will examine the wreckage, air traffic control communications, flight and maintenance records and weather information, as well as interviewing witnesses, and a preliminary report is expected within 30 days. The cause of the crash has not yet been established.",
]

rocha = make_item(
    rocha_title, ["Top", "World"],
    "#VictorRocha #Cuba #Espionage #USA #Denaturalization",
    "https://agk4444.github.io/socialnews-missing-articles/images/rocha-citizenship-revoked-2026.jpg",
    rocha_paras)
xejet = make_item(
    xejet_title, ["Top", "World"],
    "#XEJet #Nigeria #Owerri #PlaneCrash #Aviation",
    "https://s3.socialnews.xyz/wp-content/uploads/2026/12/29/xejet-owerri-plane-crash-2026.jpg",
    xejet_paras)

channel.insert(0, xejet)
channel.insert(0, rocha)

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

# seen-titles.json: append new titles, bump count.
seen = json.load(open("seen-titles.json"))
for t in (rocha_title, xejet_title):
    if t not in seen["titles"]:
        seen["titles"].append(t)
seen["count"] = len(seen["titles"])
json.dump(seen, open("seen-titles.json", "w"), indent=2, ensure_ascii=False)
open("seen-titles.json", "a").write("\n")

tree.write("missing.xml", encoding="utf-8", xml_declaration=True)
print("items now:", len(channel.findall("item")))
print("seen count:", seen["count"])
