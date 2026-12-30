# SocialNews Missing Articles

RSS 2.0 feed of major news stories missing from socialnews.xyz, in the same schema as the IANS import feed (`feed/ians.xml`). Served via GitHub Pages at https://agk4444.github.io/socialnews-missing-articles/missing.xml

Live since Dec 15, 2026. Regenerated HOURLY by an automated job (cron `missing-articles-feed-hourly-refresh`). Each run adds at most 2 fresh stories, re-verifies live items, drops items older than 24h, and keeps the LAST 10 items (newest by pubDate). Commit + push only when the file actually changed; a run that finds nothing new does nothing. The run reports to the site owner only when stories were added or dropped.

## Sources

- Wires, national, Telugu, sports, business, world news. Candidates must have been published within the last 24 hours.
- Trending topics on social media (added Dec 16, 2026): X/Twitter trends (US + India), Reddit popular/news, YouTube trending, Google Trends. A trending topic qualifies only if it is genuinely major/newsworthy — no memes or low-value viral fluff. Rumors and unconfirmed buzz are framed honestly as unconfirmed reports, never presented as fact. Social-trend candidates count toward the same max 2 new stories per run.
- IANS wire stories are EXCLUDED: the site already imports the IANS feed directly, and most Telugu sites republish IANS copy, so those stories are not "missing".

## Gap-check (before adding anything)

FIRST, every candidate is checked against `seen-titles.json` in this repo — every title the feed has ever carried (85 titles as of Dec 17, 2026, from the full git history of `missing.xml`). A candidate matching any title there — same event, even under a different headline — is already on socialnews.xyz: it was imported as a site post when it was in the feed. Reject it; no site search needed. This check cannot time out, unlike a site search. When a story is added, its title is appended to `seen-titles.json` (and `count` bumped) in the same commit.

Surviving candidates are then checked against socialnews.xyz with TARGETED searches for the exact story. One broad query is not enough. A story already on the site under a slightly different headline is a duplicate, not a new story — near-identical titles from earlier feed items must be rejected. A "nothing found" search result is not trusted on its own: re-run it once with different keywords (a broader query, e.g. just the place or the person's name) before concluding the story is missing — a too-specific query can return zero hits while the story is on the site. (Dec 16–17, 2026 lessons: five re-add duplicates in about a day — Zelensky step-down (site post 7939897), Iraq militia-disband (7942885), Canada CSIS/Iran shootings (7943474), Carroll appeal (7942794), Hyderabad Metro L&T exit (7941852) — each had to be pulled from the feed before import. The Hyderabad case also showed a too-specific site search returning zero hits while a broader "Hyderabad Metro" query found the post immediately.) "Not in the current feed" does NOT mean missing from the site: a story that was in the feed earlier today and was dropped for the cap was almost certainly already imported as a site post — never re-add such a story without first confirming the site does NOT have it.

## Writing rules

- Stories are REWRITTEN in our own words — new headline, fresh structure, never the source's copy. Facts only, no invented details. Length target (Dec 18 call): aim for ~350 words of body text per story (items ran ~140-300 words, avg ~220, before this). The extra length must be real material from the source reporting — background, context, why it matters, what's next — never padding or invented detail. If the source facts only support a shorter piece, write the shorter piece; do not pad to hit the target.
- Every item ends with exactly "Source: AI Generated" — never credit the outlet the facts came from.
- Author is `<author>25</author>` on every item (not 1 like the IANS feed).
- No HTML comment markers anywhere in descriptions — the importer drops descriptions that start with one. Detection is via the guid only.

## Images

- **Default (Gopi's Dec 17 call): when a suitable on-topic photo already exists on socialnews.xyz, use that real photo instead of AI art.** Pick the photo at generation time, before import — swapping the image after import never reaches an already-imported draft. Only generate an AI illustration when no good site photo exists.
- AI illustrations, when used: one AI-GENERATED illustrative image per story, hosted here in `images/` — no hotlinked source photos, no real-person likeness, no fake documentary photos of real events/people.
- All feed images are horizontal/landscape (16:9).
- When a story is dropped from the feed, its image file in `images/` (and its media-generation metadata file, if any) is deleted too, so the repo does not accumulate orphans — but only when no remaining item references that image.
- Movie review images are poster graphics with the rating and other text baked in — movie title, tagline and star rating as text on the image, same mood/palette/composition as the official poster style, original AI art only, no actor likeness. (Standing pattern since Dec 16, 2026, modelled on the Sardar 2 poster.)

## Movie reviews

- Reviews are written as the site's own critic review with a star rating (Kerub-style), not a critic-consensus roundup. The rating goes in round brackets in the title, e.g. "(Rating: 3.0)".
- Review items carry the "Reviews" category — category NAME is "Reviews", slug is "movie-reviews" (the two differ; the archive URL is /category/movies/movie-reviews/).
- A rewritten review goes in as a SEPARATE new item with a fresh guid. The importer never updates existing posts, so editing an item in place does nothing.

## As-is pieces (user-supplied, author 23)

When the site owner sends a document (usually a docx) to add as-is: publish it unchanged — no rewrite, no "Source: AI Generated" line, `<author>23</author>`.

- **Hyperlinks (Dec 23, 2026 lesson):** a docx hyperlink is `<w:hyperlink r:id="...">` with the URL in `word/_rels/document.xml.rels` — NOT a `w:instrText` HYPERLINK field, and `python-docx paragraph.text` silently drops hyperlink markup. Walk each paragraph's runs + `w:hyperlink` elements, resolve `r:id` through document.xml.rels, and emit `<a href="...">anchor</a>` for linked runs. The cafeteria guide shipped without its only link; the Chennai guide the same day proved the fix.
- **Numbered lists (Dec 26, 2026 lesson):** never carry numbered-list lines as separate `<p>` paragraphs with literal "1. "/"2. " prefixes — the importer turns each into its own single-item list and strips the number, so every item renders as "1." on the site. Emit one `<ol>` with all the `<li>` items for a contiguous list (still inside the one escaped text node), or drop the number prefix.
- **Headings (Dec 26, 2026 lesson):** section headings render as plain paragraphs — the site does not bold them — so wrap every heading line in `<strong>…</strong>`.
- **Image:** use the docx's embedded photo when one exists; otherwise generate an AI illustration (or use a suitable real site photo). No hotlinked source photos.
- **Meta (Dec 30, 2026):** when the document carries "Meta title:" / "Meta description:" lines, leave them OUT of the body and carry them as plain `<seoTitle>` / `<seoDescription>` sibling elements on the `<item>` (after `<pubDate>`), so the feed-pull field mapping can send them to Yoast `_yoast_wpseo_title` / `_yoast_wpseo_metadesc`. Only emit the elements when the document actually has meta lines — items without them import fine and Yoast falls back to its defaults. The field-mapping rows in wp-admin are still the step that makes the feed values land on the post; the importer never updates an already-imported post, so meta added to a live feed item does not reach its site post.
- **Google Docs source (Dec 30, 2026):** a shared Google Doc link can be fetched without the Docs connector via the `export?format=docx` URL, then parsed exactly like a docx (hyperlinks via `word/_rels/document.xml.rels`, embedded photo via `word/media/`, lists via `numPr` in document.xml — check `numbering.xml` for bullet vs decimal before choosing `<ul>` vs `<ol>`).
- **Verify before reporting complete:** check the rendered numbering and headings on the live site post, not just the feed XML. Do NOT re-edit a live feed item to fix a missed link or formatting slip — the importer never updates imported posts.

## Item schema

Each new item follows the existing items exactly: `<author>25</author>`; 2-3 categories; autopostToMastodon on; two applesection entries with these exact values and NO spaces inside the tags — `<applesection>https://news-api.apple.com/sections/8238371c-d4eb-31f3-bd29-fbda9131437a</applesection>` (Movies) then `<applesection>https://news-api.apple.com/sections/2147dbfd-016c-39a4-b448-2ac510ada05c</applesection>` (Main) — never copy them from an older item, whose values carried a leading and trailing space; Apple rejects section URLs with surrounding whitespace as INVALID_URL, which silently blocked Apple News sync for every post carrying them (found Dec 30, 2026); jetpackmsg (title + hashtags + #socialnewsxyz); fresh UUID guid `http://specpals.com/html_parser/ians_download.php?param=missing-<uuid4>`; pubDate current (RFC 2822); description MUST be ONE fully-escaped text node — escaped `<img>` tag first (class='aligncenter size-full', alt/title = item title) pointing at `https://agk4444.github.io/socialnews-missing-articles/images/<slug>.jpg` (or the real site photo's URL when the photo default applies), then escaped `<p>` body paragraphs, ending with escaped `<p>Source: AI Generated</p>`. NO literal child elements inside any `<description>` — never append `<p>` subelements; with ElementTree, set `desc.text` to the full HTML string and remove any `<p>` children. Verify before every push: the XML parses AND `grep -c '<p>' missing.xml` is 0 AND every description contains its body text as escaped `&lt;p&gt;`.

(Dec 17, 2026 lesson: the 06:23 run wrote descriptions as mixed content — escaped `<img>` text followed by literal `<p>` children. The WordPress importer only picks up text nodes, so all 9 posts imported from that format went live with ONLY the photo and "Source: AI Generated", no body text — France, NK crypto, Hormuz, Mulberry, Italy, BoE, Lutnick, Epstein override, ECB. The feed was reformatted to single escaped text nodes, and the auto featured-image plugin v1.3.8 repairs the blank posts in place from the live feed.)

## Downstream: how items go live on the site

- The site's `feed_pull` importer pulls this feed every ~10 minutes, so a story goes live within ~15 minutes of a regeneration. It imports as drafts, dedups by guid (stored as post meta `fp_guid`), and NEVER updates an existing post — a changed item needs a fresh guid to re-import, and a deleted post's guid stays on a deleted-guids list, so re-adding also needs a fresh guid.
- The auto featured-image plugin (`sn-auto-featured-image.php`, v1.3.8, missing-feed only) sweeps every 5 minutes: it sideloads the first content image as the post thumbnail, rewrites the inline `<img>` in the post content to the site's own copy, publishes the draft once it has a featured image, and (since 1.3.8) restores the body text of blank-imported posts from the live feed.
- This repo touches nothing on the WordPress site directly. No secrets live here.
