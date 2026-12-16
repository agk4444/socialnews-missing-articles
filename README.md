# SocialNews Missing Articles

RSS 2.0 feed of major news stories missing from socialnews.xyz, in the same schema as the IANS import feed (`feed/ians.xml`). Served via GitHub Pages at https://agk4444.github.io/socialnews-missing-articles/missing.xml

- Test file only for now — the production generator + schedule are still being set up.
- Each item carries a `param=missing-<uuid>` guid, which the auto featured-image plugin (`sn-auto-featured-image.php`) detects.

## Feed rules
- Stories are rewritten in our own words, never the source's copy.
- Images are AI-generated illustrations hosted here in `images/` — no hotlinked source photos.
- IANS wire stories are excluded: the site already imports the IANS feed directly, and most Telugu sites republish IANS copy, so those stories are not "missing".
- Currency: candidates must be fresh (published within the last 24 hours at generation time). Every regeneration re-verifies live items — still accurate, not superseded, corrected or withdrawn — and drops stale ones. Unconfirmed items (e.g. single-source reports) are re-checked each run and updated or dropped if the source confirms or denies them.
- Source line: every item ends with "Source: AI Generated" — never credit the outlet the facts came from.
- Author: every item uses `<author>25</author>` (not 1 like the IANS feed).
- Schedule: regenerated HOURLY by an automated job (set up Dec 15, 2026, Gopi's call). Each run: find fresh major stories missing from the site, add AT MOST 2 new items, re-verify live items (drop any stale/superseded/corrected/withdrawn), drop items older than 24h, and keep only the LAST 10 items (newest by pubDate). Commit + push ONLY when the file actually changed; a run that finds nothing new does nothing. Report to Gopi only when stories were added or items dropped.
