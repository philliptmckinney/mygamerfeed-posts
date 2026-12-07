# Reel QA: independent reviewer pass

Every reel gets this check from a fresh reviewer agent before it is scheduled in Buffer.
The reviewer gets only the finished MP4, the script, the caption, the titles and the source links.
It does not see how the reel was built, so it is not grading its own work.

## Voiceover edit QA (before any edit goes to Tyler)

Run `python3 tools/qa_vo.py <bounce.wav> pieces.json <bounce words.json>` on every edit, then transcribe the edited file and read it against the script.
- Every cut edge is quiet (below -45 dB) or is a deliberate mid-phrase join that has been checked by transcript.
- No cut lands inside a word. No word or partial word repeats across a join (the "and f, and for once" error).
- Every scripted line and every ad-lib Tyler added is present, unless he approved cutting it. Never drop his ad-libs to save time without asking.
- The transcript of the edit reads as the script, in order, with nothing clipped at either end.
- Run `python3 tools/qa_repeats.py <edit.wav> <whisper model dir>`: it transcribes every phrase on its own, so false starts and restarts ("Rob, Rob Nelson told IGN", a sentence started twice) can't hide inside a full-file transcript. Listen-check anything it flags. Full-file transcription alone missed two false starts on Nov 6.
- Pitch and speed match the raw recording: the Logic bounce has the same duration as the raw file, and a frame-by-frame pitch comparison of raw vs bounce gives a ratio of 1.00 (a sample-rate mismatch shows up as about 0.92 or 1.09).
- A fresh reviewer agent reads the raw phrase-by-phrase transcript next to the edit transcript and lists every spoken note Tyler gave ("don't use that", "redo this one", "not reading that"), checks each is obeyed, and flags any comparison or metaphor line still in the edit, including lines without the word "like" ("that's Warzone through a screen door"). Tyler's Nov 6 note: "We need to quit doing these little comparison things."
- Breaths and pacing (Tyler, Nov 6): every edit goes through `tools/tighten.py` (drops breaths and room tone between phrases, pauses 0.16 s, 0.24 s at section breaks), then `tools/qa_compare.py BEFORE AFTER MODEL` (word-for-word transcript match, so no word or word ending is clipped, plus a scan for leftover breaths) and `qa_repeats.py` again. Zero LOUD-EDGE flags, or each one checked. Then run `tools/breath_tails_cut.py IN OUT` (before the reel is built; removes the start of the next breath that tighten.py's 150 ms tail can keep, Tyler caught these Nov 10) or `tools/breath_tails.py IN OUT` (after the reel is built; mutes them in place so picture timing does not move), and run qa_compare.py again. Pick the cleanest take of a line, not just the last one, when the last one has stops and restarts inside it.
Only send the edit once this passes. If it flags something, fix it and run it again first.

## Recording rhythm (agreed Nov 5)

- One weekly batch session, normally Monday (Tyler flags exceptions), covers the next 7 days of evergreen scripts: countdown episodes, stories, explainers, long-form. Tyler says the script number before each one.
- Daily carousels carry the day's news with no voiceover.
- Breaking news gets a short script (about 30 seconds) sent to Tyler the same day, recorded in about 5 minutes on the Wireless GO 2. Only for news worth it, about 2 or 3 a week.
- Freshness check: before any batched script posts, re-verify its facts against current news. If something changed, adjust the caption and on-screen text, flag it to Tyler, or swap in another script. Never post a stale "today" or "just announced" line.

## Script voice (Tyler, Nov 6)

No "It's like..." comparison or metaphor lines in scripts (Tyler: they "scream AI"). Keep only the share line on scripts where it fits; Tyler cut it on Day 13. Skip hard-to-pronounce weapon or item names when a plain description works.

## Carousel look (Tyler, Nov 5)

Evergreen carousels (rankings, checklists, this-vs-that) lead with the game's own branding: full-bleed official art, the game's palette and type feel (tools/render_themed.py, themes zelda and gta). @mygamerfeed is a small accent: the handle pill and the mascot on the last slide only. Keep all text above y 1200 and left of x 940 on 1080x1350 slides.

## Cover frame (Tyler, Nov 11)

Every reel opens with a 0.2 s cover frame built for the profile grid (`tools/cover.py`): the reel's own sharp opening art, a big two-line headline near the top, one stamp, and the mascot pose matched to the hook (shocked for warnings and myth busts, thinking for questions and mysteries, laughing for lighter wins). Keep the headline, stamp and mascot inside the TikTok grid crop (y 240 to 1680) and the safe zones, and never cover the headline or credit with the mascot. Never mirror the mascot (the cap text flips). Never use the shocked_b pose: its cap is cut off at the top. The whole cap, outline included, must show; use shocked_a for shocked hooks. Set Buffer thumbnailOffset 0 on TikTok and Instagram posts.

## What the reviewer checks

1. Length: under 58 seconds (YouTube blocks claimed Shorts over 60 seconds worldwide).
2. Audio:
   - Voice is Tyler's bounce, untouched, with no clipped starts or ends.
   - Music bed has no gaps, drops or loops (RMS check every 0.5 seconds across the whole bed).
   - Music sits under the voice and rises on the end card only.
   - Track has not been claimed before on our channel (see the claimed-track list below).
3. Picture: frames at every scene change plus 1 second in.
   - No cut-off, overlapping or misspelled text.
   - Cover frame is the first frame; the end card reads "Subscribe so you don't miss Day N" where it applies.
   - End card (Nov 18): names the next episode when it is known ("Next: ...") and carries "Follow so you're not
     the last one to know." Never "you heard it here first" or other claims we can't back up.
   - Voiceless text posts (Nov 19): a yellow CTA box on screen the whole time, "SUBSCRIBE SO YOU'RE NOT THE LAST
     ONE TO KNOW" on YouTube and "FOLLOW SO..." on TikTok and Instagram, plus the same line in the caption.
   - Footage labeled 1998 or N64 is Tyler's real capture; everything else is official press material.
4. Facts: every number, name, date and quote on screen, in the voice, caption and title matches an opened source.
   Labels are honest (CONFIRMED, REPORTED, UNCONFIRMED). "Rockstar says" only for official Rockstar statements;
   preview-visit claims are "Rockstar told preview visitors."
5. Text rules: no em dashes anywhere, proper capitalization, at most 5 hashtags, YouTube title under 60 characters,
   TikTok caption opens with the search phrase.
   Link CTA (Dec 3, replaces the Nov 24 gear line): one specific offer, not "gear worth grabbing".
   Current offer: the free gamer gift guide, https://mygamerfeed.com/pages/gamer-gift-guide
   - Facebook: clickable UTM link in the caption:
     "Free gamer gift guide: https://mygamerfeed.com/pages/gamer-gift-guide?utm_source=facebook&utm_medium=social&utm_campaign=<reel-slug>"
   - Instagram: "Our free gamer gift guide is at the link in our bio." (bio link carries utm_source=instagram&utm_campaign=bio)
   - YouTube: "Our free gamer gift guide is linked on our channel page." (Shorts description links are not clickable)
   - TikTok: no link line at all. TikTok won't allow a bio link on this account yet, and a bare domain gets no clicks.
     Add the Instagram-style line back once TikTok allows a bio link.
   Facebook graphics carry the same UTM line, with the graphic's slug as the campaign.
6. Countdown episodes: day number is correct for the posting date, and the tease line matches the next episode.
7. Retention (from the Nov 3 Instagram insights on the Zelda lengths reel: half of viewers gone by 6 seconds, flat middle, drop at the end card):
   - The payoff number or headline is on screen in the first second, not after an intro.
   - 2-second check (added Nov 18; the PS5 settings reel lost 60.4% in the first 2 seconds): by 2.0 s the viewer
     knows the topic and why it matters to them, from the voice AND the on-screen text. The first frame's text matches
     the hook Tyler chose from the script's hook options. Fail it if the first 2 seconds are setup, a logo or a pause.
   - Data reels reach the chart within 3 seconds.
   - Retention audit rules (Nov 28, approved by Tyler; from Studio retention on 14 YouTube Shorts and 7 TikToks):
     a. Frame 1 already shows the hook text, over motion (mascot pose change or game footage). No slam-in delay:
        TikTok viewers leave at 0:01 to 0:02 on every reel, before a slammed headline finishes landing.
     b. Hook straight into point 1 with no reset or re-title. YouTube loses 25 to 35% at seconds 4 to 8 on news-style
        reels; the reels that went straight into the first point (patch, Switch 2 settings) lost about 10%.
     c. End on the payoff, then a short spoken subscribe prompt (Tyler, Nov 30: "Yes prompt at the end"). Keep it to one
        line under 2 seconds right after the payoff ("Subscribe" on YouTube, "Follow" on TikTok and Instagram). Still no
        merch card or end card. Watch completion on the first few and report it. Earlier finding: About half the remaining viewers left the moment "Subscribe for..." appeared, and the Black Friday merch
        card took retention from 37% to 9% in 3 seconds. Save one tip or fact for the last line as the payoff.
     d. The follow ask, gear line and store link live in the caption and a pinned comment only.
     This replaces the Nov 26 in-video merch CTA rule and the combined question/follow card. The Cyber Monday reel
     (Nov 30) was built before this rule and keeps its merch card.
8. Safe zones: no text or pills in the top 260 px (Instagram back arrow and + button, TikTok top bar) or the bottom 420 px and right 140 px (captions and action buttons).
   One source credit only.

9. Visuals and the mascot (Tyler, Nov 30: "You need to be pulling any content that would be helpful... game footage or whatever would be helpful for retention." and "you cut the hat off of the avatar again"):
   0. Cover frame (Tyler, Nov 30, after the grid showed 100 to 150 views on the five glow-background covers vs 1K+ on covers with game footage): the cover is ALWAYS official game art full-bleed behind the title and mascot. The builder refuses to render without it.
   a. Every reel shows the actual game. Before building, pull official media from the publisher (press site, the official news post, the store page) into ~/mygamerfeed/press/<game>/ and the repo's assets/press/<game>/, and put it on screen in every scene that talks about the game (scene "bg", mode "full" for the hook, "card" under text). A reel built only on the glow background fails QA.
   b. Every still or clip carries an on-screen credit for its owner ("IMAGE: EPIC GAMES", "FOOTAGE: NINTENDO"). Editorial use only. Never YouTube rips or other creators' footage. If the publisher only has a trailer on YouTube, use the stills from its press page.
   c. Default poses (Nov 30): assets/poses/mgf_pose_merch_{shocked,laughing,thinking,point}_cutout.png, the mascot in our own latte @mygamerfeed hoodie (centered text) and MGF snapback. Use pose names merch_shocked, merch_laughing, merch_thinking, merch_point. Their bottom edge is a flat cut at the waist, so place them with the bottom on or below the frame edge (cover does this automatically; for img items set y so y + h >= 1920). The mascot's hat is never cut. Use only the poses in assets/poses (crowns rebuilt Nov 30 by tools/poses/fix_hat_crown.py; the cropped originals are in assets/poses/orig and are never used). The reviewer checks the top of the cap on the cover and on every frame the mascot appears: a flat top edge or a cap touching the frame edge or another element fails.
   e. Every reel ships with its article on mygamerfeed.com (tasks/video-to-article.md): merch block under the second paragraph, caption and pinned comment point to mygamerfeed.com, YouTube description has the article URL.
   d. The builder stops with OVERFLOW if a text or pill sprite runs off the frame; shorten the line, never ship it.

## Output

PASS, or a numbered list of fixes with timestamps. Fix, re-render, and re-run the check before scheduling.

## Claimed-track list (do not use on YouTube)

- Ghost Beatz, "Daybreak" (claimed Nov 2 on the Hum Short)

## Buffer YouTube limit (Nov 21)

The free plan allows 3 YouTube posts in any rolling 24 hours (updated Dec 7: 3 went through on Dec 4 and Dec 6 to 7; the 4th fails), not per calendar day. Before scheduling a YouTube post, count the YouTube posts in the 24 hours before it. Leave at least 15 minutes past the 24-hour mark.

Rule: every channel gets at least one post per local calendar day. After scheduling a batch, set a check-in about 15 minutes after each post time. Each check-in confirms the post was sent on YouTube, Instagram and TikTok, and fixes any error the same day.

## TikTok replies (Nov 21)

TikTok Studio's comment list doesn't always show 'View 1 reply' under comments we answered. Don't read a missing count as a removed reply. Check the video in the TikTok app before assuming anything was filtered. Still space replies a little rather than firing them back to back.

- Comment sweeps: also check YouTube Studio's comment inbox (Unresponded). Buffer Community can lag and missed YouTube comments on Nov 24.
- VO cuts: check each cut end for a word tail (a consonant release up to ~0.25s after the dip). On Nov 24 "performance" and "remake" were clipped at a mid-word dip. Every cut end needs silence after it, not just at it.

## Game mix (Dec 4, Tyler: "Every post has been Fortnite for days. We just look like a Fortnite channel right now.")
- In any rolling 7 days, no single game or franchise in more than 2 of every 5 posts (count Buffer reels and Facebook posts together).
- Never 2 days in a row where every post is the same game. One big event day (a live event, a launch, a showcase) may break this for that day only.
- When a game is driving growth, keep it to its best 1 post a day and fill the rest with other games, industry news (The Game Awards, sales, console updates) and evergreen settings tips.
- Before scheduling anything, check the last 7 days in Buffer and the Facebook Scheduled list against this rule. If a post would break it, swap in a different topic and say so in the report.


## YouTube daily limit (Dec 5)
Never schedule more than 3 YouTube Shorts in any rolling 24 hours. On Dec 5 Buffer refused the 4th and 5th with "The daily posting limit for this channel has been reached" and nobody noticed. Check the last 24 hours of sent YouTube posts before scheduling.

## Calm text (Dec 6)
Tyler: "Quit moving the text so much. It's way too much movement to be able to read." build_reel.py now defaults to calm mode: text and images fade in and sit still (no bob, wobble, slam, slide, camera punch or flash), and the background drift is slowed. Do not set "calm": false.

## Memes (Dec 7)
Tyler: "We need to get those memes going." 2 to 3 memes a week, built from the niche scan's trending moments and official art only (no leaks, no other creators' clips, no movie/TV meme images). Tyler's own gameplay captures are allowed.
Format per meme: Instagram gets a 2-slide carousel (setup, then punchline on the swipe). TikTok, YouTube and Facebook get a 6 to 8 second still-reel version (punchline appears after a beat), because Facebook photo posts get a fraction of reel reach and TikTok carousels through Buffer caused the November media-delay duplicates. Calm text, QA, then show Tyler in the main chat before scheduling.
