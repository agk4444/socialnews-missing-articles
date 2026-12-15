# SocialNews Missing Articles

RSS 2.0 feed of major news stories missing from socialnews.xyz, in the same schema as the IANS import feed (`feed/ians.xml`). Served via GitHub Pages at https://agk4444.github.io/socialnews-missing-articles/missing.xml

- Test file only for now — the production generator + schedule are still being set up.
- Each item carries the `<!-- sn-feed:missing -->` marker and a `param=missing-<uuid>` guid, which the auto featured-image plugin (`sn-auto-featured-image.php`) detects.
