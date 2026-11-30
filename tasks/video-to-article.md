# Every reel becomes an article on mygamerfeed.com (Tyler, Nov 30)

Tyler: "I think every video we make should become a blog post, and that would really start to fill out the site." and "Every blog page should point towards our store as well." and "Put the merch push under the second paragraph every time."

First one built: /pages/fortnite-infinite-what-you-keep (source in articles/fortnite-infinite.html). Copy its structure.

## When
Build the article the same day the reel is scheduled in Buffer, so the caption and pinned comment can point to it from the first minute. Settings, fix and before-you-play reels first; they are what people search for.

## Structure (fixed order)
1. Crumb (Home / Guides), colored tag for the game, h1 written the way people search ("X: what you keep and what you lose", "N settings to change first"), dek, "Updated <date> · N min read".
2. Two short intro paragraphs (plain `<p>`). No more, no fewer.
3. MERCH BLOCK, directly under the second paragraph, every time (the `.mm` block): heading tied to the topic, one line, "Shop the merch" button to /collections/all, and four product cards. The hoodie is always first (latte, centered embroidery). Pick the other three to fit the topic. Use current product links and w:720 images from /collections/all (old homepage products like blowing-on-it-fixes-everything no longer exist). This is the only merch block on the page.
4. Quick answer box (`.ans`): the whole reel in 2 to 4 sentences.
5. Official art (figure with "Image: <Publisher>" caption). Same press rules as QA_REEL rule 9: publisher press pages and official news posts only, never YouTube rips or other creators' footage. Store the web copies in assets/web/<slug>/ (1400 px, JPEG 82) and link the raw.githubusercontent.com URL by commit hash or main.
6. The steps (`ol.steps`) and any keep/lose or compare blocks (`.two`).
7. The YouTube Short embedded once it is live (youtube.com/embed/<id>, 9:16 wrapper).
8. FAQ (`details`) with 4 or 5 questions people actually type, each answered in one or two sentences.
9. Sources line linking every primary source, then "More guides".
10. JSON-LD: Article, FAQPage and BreadcrumbList (see the Fortnite page).

Times always in Central first with Eastern in parentheses. No em dashes. Never "we haven't played". Every fact checked against the primary source and linked.

## How to publish (Fourthwall)
- Site design > Pages > ... on the newest article > Duplicate page. Open the copy.
- Custom code section: load the HTML into admin localStorage (fetch it from raw.githubusercontent.com by commit hash), then run `__fix_fn` (in admin localStorage) with a function that keeps the shared `.mga` CSS up to the first `</style>` and replaces everything after it with the new article. Set `window.__noSave=false` so it saves.
- Page settings: title (Title Case, matches h1), slug (short, keyword first), meta description (one sentence with the answer), social sharing image (the key art). Click Save while the change is pending, then reload page settings to confirm it stuck.
- Check the live page at desktop and at 375 px wide: merch block under paragraph 2, nothing overflowing, every image loads.
- Send Tyler the link for approval with SendUserMessage. After he approves (or on posting days when he has already approved the reel), add a card for it to /pages/guides and the homepage "This week" bar.

## Point the reel at it
- Caption, last line before hashtags: "Full checklist: mygamerfeed.com" (TikTok and Instagram captions do not make links clickable; say the domain, the bio link handles the click).
- YouTube description: the full article URL on its own line (YouTube links are clickable). Remember no < or > in YouTube descriptions.
- Pinned comment on every platform: one line with the answer people ask most, then "Full breakdown at mygamerfeed.com".
- Never put the CTA in the video itself (QA_REEL rule 7).
