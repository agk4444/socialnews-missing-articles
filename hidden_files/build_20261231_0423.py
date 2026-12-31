#!/usr/bin/env python3
"""Feed refresh 2026-12-31 04:23 ET.
Adds:
  1. Trump ends AGOA duty-free access for South Africa and Rwanda
     from Jan 1, 2027 (proclamation signed Dec 30, Reuters Dec 31)
     — site searches ("AGOA", "Rwanda", "South Africa trade
     benefits") found no post on the termination; seen-titles clean
     (only a Dec 9 AGOA-uncertainty post). Real site photo: featured
     image of that Dec 9 AGOA post, verified HTTP 200.
  2. Al Jazeera cameraman Eltayib Hassan killed in drone strike on
     Al-Rabwa hotel in Gedaref, Sudan (Dec 31, Reuters/Al Jazeera/
     BBC) — site searches ("Gedaref", "Al Jazeera journalist
     killed") found only Dec 25/28 Gedaref fighting posts, nothing
     on the cameraman; seen-titles clean. Real site photo: featured
     image of the Dec 28 UN-relief-chief Gedaref post, verified
     HTTP 200.
Rejected (gap-check): Google Gemini code theft (seen-titles);
  Ukraine truce / POW swap (seen-titles); Hormuz tanker fires
  (site post Dec 30, "six tankers ablaze"); Snap settlement (site
  post Dec 30 on the screen-time limit, same settlement); copper
  tariff (site post Dec 31 01:28); Nipah Telangana deaths (site
  covered the outbreak extensively incl. Dec 30 easing post);
  Trump-Putin call (site posts Dec 30); Feijoo nomination (Dec 29,
  fails 24h freshness); Delimitation Commission (site posts Dec 31);
  SpiceJet extension (seen-titles); Varanasi teaser (not dropped
  yet — only New Year's Eve rumours); Rose Parade postponement /
  Fed minutes (dropped from feed Dec 31 02:23, already imported).
Re-verified live items: all 10 published within the last ~6h,
  still accurate, no corrections/withdrawals.
Drops for cap 10 (oldest by pubDate): Epstein Zorro Ranch report
  (03:29:56 GMT) and US measles near 10,000 (03:29:56 GMT).
  Epstein uses a repo image + metadata file (deleted below);
  measles uses a real site (S3) photo — no repo files to delete.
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

# Top + Business and Top + International map to Main only.
APPLE = [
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
    g.set("isPermaLink", "false")  # schema: existing items carry isPermaLink="false"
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

agoa_title = ("Trump ends duty-free AGOA access for South Africa and "
              "Rwanda from January 1")
agoa_paras = [
 "<strong>Washington, Dec 31 (SocialNews.XYZ)</strong> -- President Donald Trump has signed a proclamation ending duty-free access to the United States market for South Africa and Rwanda under the African Growth and Opportunity Act (AGOA), the White House said on Wednesday, removing the two countries from Washington's flagship trade preference programme for sub-Saharan Africa with effect from January 1, 2027.",
 "The proclamation terminates the designations of Rwanda and South Africa as beneficiary sub-Saharan African countries under the programme. From January 1, goods from both countries that entered the United States duty-free under AGOA will pay normal American tariff rates, plus any other duties that apply to them. South Africa is the largest AGOA beneficiary and has held the preference since the programme began in 2000; Rwanda had already lost duty-free treatment for apparel in 2018 and now loses the rest of its benefits.",
 "The proclamation itself gives no country-specific reasons for the removal. The reasons came on November 2, when the Office of the United States Trade Representative announced that Trump had notified Congress and the two governments of his intent to terminate both countries after an annual interagency review of AGOA eligibility. For South Africa, the review cited barriers to American trade and investment, corruption, and threats to American national security and foreign policy interests. For Rwanda, the cited concerns were wider: trade and investment barriers, rule of law, political pluralism, internationally recognised worker rights, human rights, and threats to national security and foreign policy interests. Trade Representative Jamieson Greer said at the time that Trump had found both governments were engaging in practices inconsistent with the programme's eligibility criteria.",
 "The removal had been expected in Pretoria. South African President Cyril Ramaphosa said in October that the country should prepare to lose its AGOA benefits, as the bilateral relationship with Washington deteriorated. No new statement from Pretoria or Kigali on the signed proclamation had appeared when the news was reported, and the proclamation was posted by the White House late on Wednesday evening, Eastern time.",
 "The same proclamation keeps the programme alive for every other beneficiary. It writes into the tariff schedule the extension Congress enacted in the Continuing Appropriations and Extensions Act, 2027, keeping AGOA duty-free treatment, the regional apparel programme and the third-country fabric programme in force through December 31, 2028. AGOA authorises duty-free treatment for products beyond those covered by the generalised system of preferences, including textile and apparel products, so the practical change at the border is immediate: from January 1, importers of South African and Rwandan goods lose the AGOA claim and pay ordinary rates, while the programme itself survives the removal of its largest user.",
]

sudan_title = ("Al Jazeera cameraman killed in drone strike on hotel in "
               "Sudan's Gedaref as three die")
sudan_paras = [
 "<strong>Gedaref, Dec 31 (SocialNews.XYZ)</strong> -- An Al Jazeera cameraman was killed early on Thursday when drones struck the hotel where he was staying in Gedaref, a city in eastern Sudan near the Ethiopian border, the Qatari broadcaster said. The Sudan Doctors Network said three people were killed and 18 injured, including a child, in the attack on the Al-Rabwa Hotel, the city's largest hotel.",
 "Al Jazeera identified the cameraman as Eltayib Hassan, also spelled Al-Tayeb Hassan. The network said a first drone hit his room, and that colleagues tried to move him to safety before a second drone struck the room and killed him. Other rooms occupied by Al Jazeera staff were damaged, along with the broadcaster's vehicles, and further explosions were reported across the city. Al Jazeera said Hassan was the 25th journalist working for the network to be killed in the line of duty since it began broadcasting in 1996, and it condemned the attack, saying attacks on journalists threaten media freedom and the public's right to access information.",
 "Responsibility for the strike has not been independently established, and the paramilitary Rapid Support Forces (RSF) has not commented. Sudanese military sources told Al Jazeera the drones belonged to the RSF and had crossed the border from Ethiopia to attack sites in Gedaref, though the broadcaster itself said it was unclear who launched them or where they came from. The Sudanese army says it is fighting RSF units that have entered Sudan from Ethiopian territory.",
 "Gedaref has seen a rapid deterioration in security in recent days. The Sudanese army said on Christmas Day that RSF fighters had crossed from Ethiopia in a dawn attack on the city, and four people were killed in drone strikes in eastern Sudan that day. On Sunday, Sudan declared Ethiopia an aggressor state and recalled its envoy as border fighting displaced thousands, and the United Nations relief chief voiced alarm at the civilian toll of the cross-border fighting in Gedaref. Gedaref is the capital of Gedaref state, about 350 kilometres (215 miles) from Khartoum.",
 "The killing underlines how the war between Sudan's army and the RSF is spreading beyond the country's centre to its eastern borderlands, and how it is now drawing in Ethiopia as well. For the journalists covering it, the danger is direct: Hassan was targeted in his own room, in a hotel full of civilians, in a city that until days ago was far from the front lines. The attack is likely to sharpen the diplomatic crisis between Khartoum and Addis Ababa, with Sudan already accusing Ethiopia of permitting the incursions across their nearly 750-kilometre border.",
]

agoa = make_item(
    agoa_title, ["Top", "Business"],
    "#AGOA #SouthAfrica #Rwanda #Trade #Tariffs",
    "https://s3.socialnews.xyz/wp-content/uploads/2026/12/10/202612104041252.jpg?v=1796871626",
    agoa_paras)
sudan = make_item(
    sudan_title, ["Top", "International"],
    "#Sudan #Gedaref #AlJazeera #RSF #Journalists",
    "https://s3.socialnews.xyz/wp-content/uploads/2026/12/29/202612294064855.jpg?v=1798516808",
    sudan_paras)

channel.insert(0, sudan)
channel.insert(0, agoa)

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
for t in (agoa_title, sudan_title):
    if t not in seen["titles"]:
        seen["titles"].append(t)
seen["count"] = len(seen["titles"])
json.dump(seen, open("seen-titles.json", "w"), indent=2, ensure_ascii=False)
open("seen-titles.json", "a").write("\n")

tree.write("missing.xml", encoding="utf-8", xml_declaration=True)
print("items now:", len(channel.findall("item")))
print("seen count:", seen["count"])
print("pubDate used:", PUB)
for t, paras in ((agoa_title, agoa_paras), (sudan_title, sudan_paras)):
    words = sum(len(re.sub(r"<[^>]+>", "", p).split()) for p in paras)
    print("words:", t[:40], words)
