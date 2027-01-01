# Facebook Page (facebook.com/mygamerfeed), set up Nov 30

Page: My Gamer Feed, id 61596810372939, asset_id 1419055811298798. Not linked to Instagram (no auto-share). Tyler approved posting here himself ("Go for it", Nov 30; chat set to auto-approve).

## PRIMARY ROUTE (Dec 18): vidIQ Facebook Pages publishing
Tyler linked the Page in vidIQ on Dec 18 (platformAccountId 1419055811298798, canPublish true). Facebook posts are free (only X costs credits). STANDING APPROVAL (Tyler, Dec 18: "This approval covers future Facebook posts of reels that have passed QA. I approve."): publish QA-passed reels without asking each time.
1. vidiq_video_upload(url=raw GitHub URL of reels/<slug>.mp4) gives uploadId. No size cap issue, no shrinking needed.
2. vidiq_social_post_draft_create: media [{type:video,id:uploadId}], text = IG caption with "Our free gamer gift guide is at the link in our bio." replaced by the QA_REEL rule 5 UTM line "Free gamer gift guide: https://mygamerfeed.com/pages/gamer-gift-guide?utm_source=facebook&utm_medium=social&utm_campaign=<reel-slug>" (from Jan 1; posts scheduled before that use "at mygamerfeed.com"), destinations [{platform:FACEBOOK_PAGES, platformAccountId:"1419055811298798", publishAt:"<ISO with -06:00>"}].
3. vidiq_social_post_publish(postId, revision). Decline the paid captions/pause-removal offers (reels already have on-screen text; VO edits are final).
4. Log the postId here. Check vidiq_social_post_status after the time passes.

## Old route (fallback): Claude in Chrome, signed in as Tyler, acting as the Page
1. Shrink the reel under 3.5 MB (Chrome upload cap is 3.8 MB): tools/fbenc.sh in.mp4 out.mp4 (2-pass x264, SSIM ~0.98+).
2. Put it on the Mac: device_commit_files to ~/mygamerfeed/facebook/<name>.mp4, then device_stage_files that Mac path. Only the staged /mnt/user-data/uploads/mygamerfeed/facebook/<name>.mp4 path is accepted by file_upload.
3. Open https://business.facebook.com/latest/reels_composer?asset_id=1419055811298798. Run this in the page first so Add Video doesn't open a native picker:
   HTMLInputElement.prototype.click hook that appends the file input to document.body instead of clicking it.
   Click Add Video, find "file input", file_upload the staged path.
4. Caption = the IG caption with "at the link in our bio" changed to "at mygamerfeed.com". Press Escape / click away to close the hashtag menu.
5. Next, Next, Schedule. Date picker: click date, ">" for next month, pick day. Time: click the hour segment and type, then click the minute segment and type (typing straight through does not advance).
6. Wait for the "Reel scheduled" box. Confirm the copyright check said "safe to publish".

## Rules
- STORIES (Tyler, Dec 1: "keep stories rolling on FB"): "Always share stories" is ON for the Page (set Dec 1 in the reel composer's Share to > Facebook story toggle). Every reel auto-shares to the Story when it publishes; confirm the toggle shows on in each composer. Stories cap video at 30 s, so for days with no reel under 30 s, post one story by hand at business.facebook.com/latest/story_composer?asset_id=1419055811298798 with a swipe-up link to https://mygamerfeed.com. Leave "Allow your story to be shared as a reel" OFF (it would duplicate the reel).
- QA GATE (Tyler, Dec 1: "Why do they not have any game assets? ... How did they pass QA without it?"): every reel that goes to Facebook passes the full QA_REEL.md check AND the independent reviewer first, back catalog included. Being approved on another platform is not a pass. Anything built before Nov 30 (glow-only, old poses, Black Friday end card) gets rebuilt with official art before it goes up. Use the latest version (v2 etc.), never an older render.
- CONTENT MONETIZATION CHALLENGE (Tyler joined Nov 30, 10:33 PM CT): 1,000,000 views on new posts in 30 days, ends about Dec 30. Every new reel goes to Facebook, plus 3 evergreen back-catalog reels a day while the catalog lasts. Report total Facebook views vs. the pace needed (about 33K/day) in the morning report.
- Same times as the Instagram post for new reels. Back catalog: 3 evergreen reels a day, spaced out (e.g. 9 AM, 3 PM, 9 PM CT). Never time-stamped ones (countdowns, launch-day, Black Friday, review-date news). Listen to the VO, not just the caption: the PS5 settings reel says "before GTA 6 drops", so it's out.
- Log each scheduled reel in the morning report's Facebook line.

## Scheduled
- Dec 1 12:30 PM CT: GTA 6 how to lose the cops
- Dec 1 6:30 PM CT: Ocarina 5 things
- Dec 1 ~4:45 PM CT: Fortnite Infinite, posted now (still current until the Dec 5 event). First try was lost: I left the page while "Reel processing" showed. For Share now, stay on the composer about 60s before navigating.
- Dec 1 8:00 PM CT: 3 GTA 6 settings you missed (v2, Rockstar art, reviewer PASS). The glow v1 was pulled to Drafts.
- Switch 2 storage fix: pulled to Drafts. v2 is held because the only Nintendo art on hand is the Zelda-edition Switch 2 (it reads as a Triforce). It needs real Switch 2 hardware press shots first.
- Dec 1 ~5:55 PM CT: Story, GTA 6 settings v2 with a swipe-up link to mygamerfeed.com.
- Dec 2 9:00 AM CT: Switch 2 storage fix v2 (Nintendo hardware art, reviewer PASS), auto-shared to Story.
- Fortnite: v1 (glow) was moved to trash at 5:15 PM; v2 (Epic art) went live about 5:16 PM.
- Dec 1 lesson: I only scheduled 2 on day one. Daily target from Dec 2: every new reel + 3 back-catalog = 4 to 5 a day. Fill tomorrow's slots by 8 AM.
- Upload fallback: if Claude in Chrome is offline, the built-in browser can't upload (no file_upload, CSP blocks fetch). Wait for Chrome.
- Dec 2 3:00 PM CT: PS5 controller battery fix (Sony art, reviewer PASS)
- Dec 2 7:00 PM CT: Switch 2 battery fix v2 (Nintendo art, reviewer PASS after 4 rounds)
- Dec 2 back-catalog note: the Nov reels (Ocarina 1998 vs 2026, boss rematch, GOTY, 52 million, BYP ep03) all fail the current rules (no cover/mascot, blurred art, NEXT teasers, Subscribe end cards). They need a rebuild before Facebook.
- Dec 1 to 2 result: Fortnite Infinite v2 hit 20.8K views, 41 follows, 49 saves in under a day. Fortnite is the focus (Tyler, Dec 2).
- Dec 2 5:38 PM CT: Fortnite Gold Jonesy (Tyler VO, Epic art, reviewer PASS on YT cut; FB/TT/IG cut ends on Follow pickup whose soft F onset is in the raw recording). Shared now, Story on. Also live on YouTube, Instagram, TikTok via Buffer.
- CAPTION DROP BUG (Dec 2): twice the first reel composed after opening the composer lost its description even though the box showed the text before Next. After every share or schedule, open Posts & reels (Published or Scheduled) and confirm the row title is the caption, not "Your reel". If blank: row "..." > Manage post (press Right to open submenu) > Edit reel > type caption > Next > Share/Schedule.
- Date field: click it, then JS document.activeElement.select() before typing (cmd/ctrl+a doesn't select). AM/PM: click it and press Up.
- Dec 3 10:00 AM CT: Fortnite Before Saturday (scheduled, caption verified). Dec 4 10:00 AM CT: Fortnite Crew changes (scheduled, caption verified). Scheduled reels can't auto-share to Story.
- PENDING Dec 3 evening (~5:30 PM CT): Tyler approved deleting the Dec 2 Gold Jonesy FB reel (49 views, caption missing first 20 min) and reposting the NEW render reels/fb/2026-12-03-fortnite-gold-jonesy-v2-fb.mp4 (new cover/hook, different file hash) with the Jonesy caption. Verify caption in Published list after.

## Thu Dec 3 (afternoon)
- 12:45 PM: Gold skin poll graphic published (photo post, caption verified).
- Locker graphic scheduled Thu Dec 3 3:00 PM (caption verified in Scheduled).
- Gold Jonesy v2 reel scheduled Thu Dec 3 5:30 PM. Caption dropped again on scheduling ("Your reel"); fixed via Edit reel, verified.
- Dec 2 5:38 PM Jonesy reel moved to trash (recoverable 30 days). 5:15 PM reminder task disabled (work done early).

## Fri Dec 18 (vidIQ route, all scheduled)
- 1:00 PM GOTY 8 awards: dd7b21b3-451c-4c49-a146-59af9ec3679a
- 3:00 PM Zelda art direction: 993f5039-c435-4c4c-a877-d6ad2ee1e6d3
- 5:30 PM Pokemon GO Raid Day: 68d1b6ea-09ea-454b-bf18-1a120fec67d4
- 7:30 PM Switch 2 deal: 8c56e212-f39c-4df8-a6eb-428fd90a0ae5
- Fri Dec 18 check: GOTY (facebook.com/reel/1196048353379754) and Zelda (facebook.com/reel/1164006453165371) posted OK.

## Sat Dec 19 (vidIQ)
- 9:00 AM Steam Winter Sale: 64a3164c-ceb4-485b-80bf-bc93f8e55cdb
- 12:00 PM GTA 6 Online release: dd2fb4f0-9a3b-4144-bdeb-611160427289
- Fri Dec 18 5:30 PM Raid Day posted OK (facebook.com/reel/1186230560651200).
- Dec 18 3:30 PM: Tyler flagged low FB views (GOTY 22 at 2.5 h, Zelda 0 at 26 min). Plan: judge at 24 h; if voiced reels are under a few hundred views, A/B one native Chrome post vs one vidIQ post.

## Sun Dec 20 / Mon Dec 21 (vidIQ)
- Sun 12:00 PM Ocarina Mario easter egg: 7ec6a82c-6349-406f-9cb9-c64a5756d61d
- Mon 12:00 PM GTA 6 fast travel: 1b4b64ab-79a0-4ba9-a5e5-72e21561f5df
- Fri Dec 18 7:30 PM Switch 2 posted OK (facebook.com/reel/1830550431334189).
- Tue Dec 22 12:00 PM Niko in GTA 6: 6ee4c02d-36d8-4834-a17d-34ac75b8b57c
- Dec 18 7:30 PM FB insights (Business Suite): avg play time 3 to 8 s on every reel; Dec 6 Infinite recap 800 views, Dec 5 timezones 1,428; Dec 7 to 8 reels ~300. Today's at hours: Zelda 153, GOTY 79, Raid Day 44. vidIQ posts DO auto-share to Story.
- Wed Dec 23 12:00 PM Simpsons Hit and Run: f676db3c-a8d8-4d6a-806d-4dcca19a73a4
- Sat Dec 19 9:00 AM Steam posted OK (facebook.com/reel/1936058904060909).
- Thu Dec 24 12:00 PM Witcher 4: cb5c5456-7961-4600-9d2b-c10f4762d952
- Sat Dec 19 12:00 PM GTA Online posted OK (facebook.com/reel/1164254342877280).
- Fri Dec 25 12:00 PM GTA 6 platinum: 4b905c78-62e5-4ac1-9ea4-3ffbd6fe9395
- 24 h check (Sat 12:50 PM): FB Raid Day 211 views (5s avg), Switch 2 71 (3s), Steam 41 at 4 h (2s). In line with the native early-Dec posts (~300 total, 4-5s avg), so vidIQ is not the problem; no A/B needed. TT 24 h: Zelda 1,156 views 14.5s 6.4% full 29 comments; GOTY 430 6.2s 3.6%; Switch 408 6.4s 1.2%.
- Sat Dec 26 12:00 PM PoE2 free: 652ca475-5d4a-4a91-9b1b-0e05b38162a0 (all 13 voiced reels now on FB)
- Sun Dec 20 12:00 PM Ocarina easter egg posted OK (facebook.com/reel/1163512869814643). Mon Dec 21 AM: 205 views, 5s avg.
- Mon Dec 21 7:00 PM Switch 2 system transfer (back catalog, backups.md QA-PASSED): 35c3d0c1-df8f-4a1b-b699-ddbcc053c12c
- Wed Dec 23 7:00 PM PS4 to PS5 transfer (back catalog, backups.md QA-PASSED, Christmas wording fits): 9e843363-1eb1-4c3e-bc1a-801fde3a00cb

- Dec 25: DualSense first setup (backup, QA PASS) scheduled via vidIQ Sun Dec 27 12:00 PM, postId 3f2faa9a-1e49-4a32-b0a6-fbcd56390c93. IG/TT get it Mon Dec 28.
- Dec 26: FB Mon Dec 28 gap. Drafted Xbox storage fix (QA-passed backup, never on FB) in vidIQ, postId 0c705467-49d6-41e9-a878-2c0dd776f6df, revision 832df0af, planned Mon Dec 28 12:00 PM. Publish was blocked by auto mode; waiting on Tyler's OK.
- Dec 28 8:27 PM: Tyler approved. Xbox storage fix moved to Tue Dec 29 12:00 PM and published (scheduled) via vidIQ, postId 0c705467-49d6-41e9-a878-2c0dd776f6df.
- Dec 29 5:45 PM: Virtual Game Cards via vidIQ Wed Dec 30 12:00 PM, postId 57e449cc-0934-4c48-8bbb-e9d3ff43f3dd. Xbox controller first setup via vidIQ Thu Dec 31 12:00 PM, postId 792514ba-57ff-415d-99f2-d5d8519326fc.
- Dec 29 7:00 PM (Tyler: "we can't keep dropping the ball"): FB filled through Sun Jan 3 via vidIQ, noon each: Fri Jan 1 Switch 2 stick drift (13f46d6b-3be5-428f-9155-59896584ed9c), Sat Jan 2 PS5 3D audio (f057729e-5693-48a4-b800-c116eb3f1bab), Sun Jan 3 PS5 controller rest mode charging (4ce9914d-ded2-43c3-a0d4-fd439f0991cd). Skipped parental controls (gift/Christmas caption wording). No unused FB backups left except parental controls (needs caption rewrite).
- Dec 30: Switch 2 Pro Controller via vidIQ Mon Jan 4 12:00 PM, postId 00ad7c43-6b1e-4fc6-9b7c-fac20e06c7fd.
- Dec 31: Switch 2 GameShare via vidIQ Tue Jan 5 12:00 PM, postId 51b30af7-6646-4a41-aeb2-b1b8580e9ba4.
- Dec 31: PS5 Remote Play via vidIQ Wed Jan 6 12:00 PM, postId 99b23a11-7157-4ec3-91f1-5772f5919f99.
- Dec 31: Switch 2 screenshots to phone via vidIQ Thu Jan 7 12:00 PM, postId 79428974-adfb-4db8-816d-62b288be7629.
- Jan 1: Xbox Quick Resume via vidIQ Fri Jan 8 12:00 PM, postId 8d2e2d6a-06cd-4c4e-b398-cf5b4310edb2.
- Jan 1: PS5 Safe Mode via vidIQ Sat Jan 9 12:00 PM, postId cc86d58c-1e71-4927-af11-c40e7656be3c (first with UTM gift-guide link).
