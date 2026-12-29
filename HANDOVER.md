################################################################################
## !!! NO SOURCES — EVER (BOBOS 21 Dec 2026: «عدم ذكر اي مصادر نهائيا») !!!
Never name ANY source anywhere on the site — Arabic or English, title, banner (cardspec h1/sub), facts, body, links:
no news sites or papers (يلا كورة، في الجول، مصراوي، اليوم السابع، الأهرام، كووورة، foreign sites/papers/TV), and no
«مصدر لـ...» / «بحسب موقع...» / «وفق ما نشره...» / «نقل موقع...» / "told Yalla Kora" / "according to the website".
Allowed: «مصدر في الأهلي/الزمالك/الاتحاد»، «مصدر مطلع»، or a named person's own statement (coach, player, official, club channel).
qa.py now BLOCKS publishing if a story dated 21 Dec 2026 or later names a source. Fix the text, never bypass the gate.
################################################################################
## YOUTUBE = FULLY AUTOMATIC, HANDS OFF (BOBOS 22 Dec 23:44 Cairo: «انا قولتلك اليوتيوب اوتوماتيك ما تنزلش حاجه بأيدك»)
News reels: nothing by hand in YouTube Studio any more, no video and no cover. This REPLACES the older "set the Shorts cover by hand"
notes below and in the run text. Only read the reels run log ("uploaded", "thumbnail set") and report a failure in one line.
Note: the log said "thumbnail set" for the 22 Dec evening Short, but Studio still showed a video frame; the automatic cover needs a check in code.
################################################################################
> **136K PAGE (facebook.com/Kora247.OnlineEGY) CLEAR-OUT, BOBOS order 23 Dec:** all old posts/reels before 23 Dec 2026 were moved to the page's Recycle bin (kept 30 days, restorable). Keep the profile picture, the cover and every Kora247 post from 23 Dec on. DONE 23 Dec 20:05 Cairo: feed, photos, albums and reels show only Kora247 content. 8 "shared a Page" entries (June-July 2020) remain in the activity log only, do not show in the feed, and can only be deleted for good (needs BOBOS's yes). Do not restore anything.

## METRICOOL = TIKTOK ONLY, LAST VIDEO OF THE DAY ONLY (BOBOS 23 Dec 15:53 Cairo: «ما تستخدمش ميتريكول غير مع تيك توك في فيديو اخر اليوم فقط»)
Use Metricool only for TikTok and only for the EVENING reel. Morning, noon and match-day reels are NOT posted through Metricool any more.
This REPLACES every older line that says "TikTok = Metricool, all reels". Reason: the plan allows 20 posts a month (11 used on 23 Dec).
# HANDOVER — read this FIRST, every session (written Sun 20 Dec 2026, 23:00 Cairo)

From the main account to the BACKUP account (Mon–Thu runs). BOBOS (site owner) asked for this file so the backup account
does NOT undo or change anything added on Fri–Sun, and follows every new rule. Everything here is BOBOS's own instruction
unless marked "tech". When this file and an older line in CLAUDE.md disagree, THIS FILE WINS (newer). Never remove a rule
here; add your own dated section at the bottom when you change something, so the main account can follow on Friday.

## !!! YOUTUBE SINCE 22 Dec 16:00: VIDEO UPLOAD IS AUTOMATIC, THE SHORT'S COVER IS SET BY HAND (BOBOS) !!!
reels.yml uploads every news reel by itself (Short + 16:9). NEVER upload a news reel by hand. After every reel, and after the stories, set the Short's
cover in YouTube Studio on the Kora247 channel with cover-latest.jpg from branch reels (steps: "SHORTS COVER" note below). BACKUP news runs check it too.
If cover-latest.jpg is missing or shows another slot/day: tools/reel/cover.py. The old order below is ONLY for hand-made videos.

## !!! YOUTUBE: THE COVER GOES ON DURING THE UPLOAD (BOBOS 22 Dec 2026, both accounts, MAIN and BACKUP) !!!
Never publish a reel first and put its cover on later. Order for EVERY Short:
1. Make the cover BEFORE you open YouTube: `python3 tools/reel/cover.py morning|noon|evening|matchday YYYY-MM-DD out.jpg` (kora247-site), look at it.
2. Upload the video. In the SAME upload window, step "Details": title, description, then Thumbnail > file input > the cover. Check that it shows.
3. Only then Next > Next > Next > Public > Publish.
4. Keep the daily cover allowance (about 10 in 24 hours) for the NEW reels: old videos get covers only after the evening reel is done, and never more than 5 a day.
5. If YouTube still refuses the cover ("One-time verification needed"): publish the reel on time, tell BOBOS at once in one line, and put the cover on as soon as YouTube takes it. The verification is his alone: never do it.

## 1. Do not touch (tech — built 18–20 Dec, all working)
- Site look: unchanged rule from 18 Dec still applies (no redesign, no restyle).
- `tools/push_live.py` `pname()` — player names in goal / man-of-the-match / line-up posts come out in ARABIC
  (squad list first, then transliteration). Don't revert to English names.
- `tools/lineup_banner.py` — line-up drawing: last rows stop before the halfway line, unknown players transliterated,
  one-letter initials dropped. Line-up story = text + drawing from the OFFICIAL API line-up (never from screenshots or
  "expected" line-ups; a wrong drawing — Debes instead of Dari — went out on 20 Dec and had to be corrected).
- `gen/build.py` story `images=[[src,alt]]` (inline pictures inside a story). `gen/live.py` / `gen/tables_big.py`: in
  English mode team names stay English, in Arabic stay Arabic (no mixing). Green live dot: tables page = all 8 leagues,
  home page = Egyptian league only (shows only while a team is playing — absence when nothing is live is NOT a bug).
- Reels (`tools/reel/`):
  - `reel.html` `scoreLR()` — with two crests the HOME crest is on the RIGHT, so the home goals must sit on the right.
    A wrong-way score (looked like "Raja 3-1 Ahly") was posted on 20 Dec. CHECK EVERY FRAME WITH A SCORE before posting.
  - `make_reel.render()` mixes `assets/sounds/outro-kora247.mp3` into the last ~4 s of EVERY reel — the Kora247
    identity sound («هوية»). Any hand-made video must end with it too. Never remove it.
  - End line «تابعنا للمزيد من الأخبار», clock tick + bell on match-day reels — keep.
  - Evening reel = «حصيلة اليوم» (whole day, 5 stories). Morning + noon reels → ALSO go to YouTube + TikTok (BOBOS 21 Dec 2026: ALL reels go to all four).
    Evening + match-day reels → all four (Facebook, Instagram, YouTube, TikTok).
- Instagram posts AUTOMATICALLY (free, Graph API, secret IG_TOKEN, `ig_post.py`). Facebook automatic. Don't change.
- Workflows (tech): `match.yml` (full match data — read the JOB LOG, artifacts can't be downloaded from our sessions),
  `post_reel.yml` (post one ready mp4 + mp4.json caption from branch `reels` to Facebook + Instagram).

## 2. Editorial rules (BOBOS, 20 Dec) — apply to EVERY story
- The site has a PERSONALITY: our opinion, praise and CRITICISM for ANY team or person — Ahly is criticised as hard as
  Zamalek, Pyramids, the national team, the federation, referees, pros. No favourites.
- The opinion is WOVEN INTO FLOWING TEXT: NO sub-headings, NO sections, NO «رأينا» / «تقييمات» blocks, NO ratings lists.
  One continuous article where the verdict is clear from the words. (BOBOS rejected the sectioned version.)
- Facts first and accurate; criticise performance/decisions/numbers, never insult people; no unproven accusations.
- Pure announcements (times, channels, squad lists) stay plain.
- POST-MATCH ANALYSIS: after EVERY Ahly / Zamalek match (and big Egyptian matches) publish a full analysis as hero right
  after the final whistle — long flowing article with our opinion and criticism. Data: `match.yml` job log + yallakora /
  filgoal live pages. BOBOS may dictate the headline — use it exactly.
- **THE HERO CHANGES EVERY HOUR (BOBOS 21 Dec 2026, both accounts): every news run picks the strongest NEW Ahly/Zamalek story
  of THAT run and publishes it with hero=True, so it leads the home page. Never finish a run with the old hero still on top.**
- Hero is always Ahly or Zamalek. Headlines = hooks in formal Arabic. Spell «أشرف بن شرقي / بن شرقي» as TWO words.
- One fun post per big Ahly/Zamalek match (like the «coffee break» joke) — SHOW BOBOS FIRST, never post it alone.

## 3. Videos / YouTube (BOBOS, 20 Dec)
- Goal now = REACH: «اي حد بيفر في اليوتيوب يلاقينا في وشه». EVERY reel goes to the Kora247 YouTube channel as a Short.
- Until the YouTube API audit is approved: upload BY HAND in Claude in Chrome. MAIN account = BOBOS's Mac Chrome.
  BACKUP account = BOBOS's LAPTOP Chrome (BOBOS 20 Dec: «هو على اللاب مش الماك») — the backup uses the laptop, never the
  Mac. Check `list_connected_browsers` and pick the laptop. The Google account
  opens on BOBOS's personal channel — SWITCH ACCOUNT to «Kora247 @kora247online» first. NEVER upload to the BOBOS channel.
  file_upload limit 3.8 MB → re-encode to 720x1280 ~600–900k. Title "... | Kora247 #Shorts", "not made for kids", Public.
  If your session has no browser access, tell BOBOS in one line instead of skipping silently.
- Metricool connector must be connected to the Kora247 Metricool account (brand blogId 9075302); if it says
  "Access denied to blog 9075302" it is connected to the wrong Metricool account → BOBOS reconnects it. Meanwhile do the TikTok post by hand: app.metricool.com in Claude in Chrome (laptop, already signed in; Planning → Create post, brand Kora247.Online blogId 9075302 userId 7237068). Never use brand 8722535 (BOBOS personal). Check the planner first: the evening reel is often already posted automatically (21 Dec check: TikTok + YouTube had all 20 Dec reels).
- Metricool (free plan, 20 posts/month) is now ONLY for TikTok (evening reel + match-day reels), blogId 9075302,
  provider tiktok, tiktokData.title required; check getScheduledPosts first. BOBOS refused paid plans.
- Facebook/Instagram posts other than the automatic news reels/stories need BOBOS's approval (except daily news).

## 3b. BACKUP schedule — automatic, no approvals (BOBOS 20 Dec, corrected same evening)
BOBOS: the backup runs INSIDE its main chat with him, the chat named «kora247.online الاحتياطي» — exactly like the main
account runs inside its own chat. Runs that fire inside that chat need no approvals from BOBOS.
- Use send_later ONLY, from inside the chat «kora247.online الاحتياطي» (send_later delivers back into the SAME chat).
  Do NOT use create_trigger / recurring scheduled tasks (those start fresh sessions that wait for approvals).
- Each run, at the end: schedule the next one with send_later, same name "Kora247 hourly news (backup)" and the same
  text: hourly at :40, 08:40–23:40 Cairo, Monday–Thursday. After Thu 23:40 → schedule Monday 08:40 (Fri–Sun = MAIN).
  Keep ONE chain only: before scheduling, check there is no other pending Kora247 reminder (list_triggers), never two.
- Mon 21 Dec: if nothing is scheduled yet, BOBOS starts the chain by writing in that chat; the run then schedules itself.
- The run's text must say "read HANDOVER.md first" and include YouTube uploads by hand. Reel STORIES are NOT part of the news run: the three laptop story tasks (see 4b) post them every day, Fri–Sun included — the run must not post stories itself (avoids doubles).
- In Claude in Chrome on the laptop: youtube.com, studio.youtube.com, facebook.com, business.facebook.com = "Always allow".

## 4. Coming up this week (for the backup runs)
- Wed 23 Dec: Zamalek v Talaea El Gaish 8 pm (Suez Canal Authority stadium) → post-match analysis (hero).
  Same evening Smouha v Pyramids 8 pm; Saudi Super Cup final Al Nassr v Al Ahli (Kuwait).
- Thu 24 Dec: Ceramica Cleopatra v Al Ahly 8 pm (Arab Contractors stadium) → post-match analysis (hero).
  Our preview already argued Ahly must show a clear attacking idea, not wait for the 89th minute (Raja game). Stay consistent.
- Confederation Cup Group A after 3 rounds: Ahly 9, Primeiro de Agosto 6, Raja 1, ASKO Kara 1.
- Deportivo v Real Madrid (Sun 20 Dec, 22:00) result — published in the 23:40 run if available; if not, publish it.
- API-Football renewal before 15 Jan 2027; Facebook token renewal ~Feb 2027.

## 4b. Reel stories — who posts them (corrected 20 Dec, 23:55)
The real reason no story went out on Sun 20 Dec was a bug: latest.json "made" was stuck on 19 Dec, so the story tasks
thought every reel was old. Fixed in reels.yml (made + slots now written on every reel).
The BACKUP's three scheduled story tasks on the laptop (since 25 Dec 2026, BOBOS: ~25 min AFTER the reel is out: 11:43, 16:43, 00:11 Cairo + the 10:12 match-day one; the 00:11 task posts the evening reel that carries the previous day's date) post the
reel stories EVERY DAY, Fri–Sun included. Keep them running. The MAIN account does NOT post stories (avoids doubles).
Indexing task (00:15) stays too.

## 5. Changes log (add yours below, dated)
- 22 Dec (BOBOS): COVERS ON EVERY PLATFORM, AUTOMATIC FROM NOW ON («خليها اوتوماتيك لبعد كده»). The cover is the one in BOBOS's look
  (tools/reel/cover.py: أخبار الصباح / أخبار الظهيرة / حصيلة اليوم + date; matchday has its own).
  * Facebook: automatic. make_reel.py / matchday.py make the cover and, after the reel is published, set it with
    POST /{video_id}/thumbnails (is_preferred). Look in the reels run log for "facebook cover set". If it shows only
    "facebook cover try ... error" lines, Facebook refused it for reels: tell BOBOS, then set it by hand on the reel (Edit > Thumbnail).
  * Instagram: automatic. ig_post.py sends cover_url = cover-latest.jpg of the same commit on branch reels (log: "ig_post ... cover").
  * YouTube: 16:9 video automatic (thumbnails.set). Shorts: still the browser step in "SHORTS COVER" above.
  * TikTok: TikTok takes no cover image, only a frame of the video. So reels.yml also makes a TikTok copy that starts with the cover
    for half a second: branch reels, file tiktok-latest.mp4 (match days: tiktok-matchday-<club>.mp4).
    Whoever posts TikTok (backup, through Metricool in Chrome) uploads THAT file, NOT reel-latest.mp4, and picks the cover frame at 0 s
    (the very first frame). Never post reel-latest.mp4 to TikTok again.
- 22 Dec (BOBOS): SHORTS COVER = A BROWSER STEP AFTER EVERY REEL. YouTube's API accepts a Shorts thumbnail but does NOT show it
  (it only works on the 16:9 video). So whoever posts the reel stories (the BACKUP's story tasks, every day) ALSO sets the Short's
  cover right after: git fetch origin reels && git show origin/reels:cover-latest.jpg > /home/claude/cover-latest.jpg (made by
  reels.yml with tools/reel/cover.py: «أخبار الصباح/الظهيرة/حصيلة اليوم/يوم المباراة» + the day) → Chrome (signed in to YouTube,
  Kora247 channel) → studio.youtube.com/channel/UCsv1RhnAf-cs-GUhIXGAWvQ/videos/short → open the newest Short → Thumbnail: put
  the jpg into the hidden file input (file_upload) → wait ~5 s → Save. Check the Shorts list: every Short shows its cover.
  Done by hand once on 22 Dec for the noon Short (sDfGxQ0Wrj0).
- 22 Dec (BOBOS): YOUTUBE IS NOW AUTOMATIC. Secrets YT_CLIENT_ID / YT_CLIENT_SECRET / YT_REFRESH_TOKEN are set and tested
  (workflow yt_check.yml → "YT_OK"). reels.yml → tools/reel/yt_post.py uploads EVERY reel TWICE: as a Short (vertical, #Shorts)
  AND as a normal 16:9 video (the vertical one centered on a blurred copy), so both Shorts and long-form count towards monetisation.
  From now on: DO NOT upload reels to YouTube by hand and DO NOT use Metricool for YouTube (double posts). Hand-made videos
  (summaries, cartoons, tributes) are NOT automatic: upload them by hand as BOTH a Short and a 16:9 video.
  Covers are automatic too: tools/reel/cover.py («أخبار الصباح» + the day, BOBOS look) on the Short and, centred on a blur, on the 16:9 video.
  Kora247 channel is phone-verified (22 Dec morning), so custom covers work.
  First automatic run: the noon reel of 22 Dec. If a video lands on the BOBOS channel instead of Kora247, the refresh token was
  made with the wrong account: tell BOBOS to make a new one (OAuth Playground, choose the Kora247 channel).
- 22 Dec: Google said no audit is needed for public uploads (100/day free) → request withdrawn. OAuth app «Kora247 Shorts Uploader» created and set In production (project kora247-youtube). reels.yml now uploads every reel to YouTube by itself (tools/reel/yt_post.py) once BOBOS adds secrets YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN. When a reels run log shows "uploaded: https://youtube.com/shorts/...", STOP uploading reels to YouTube by hand (would double-post).
- 22 Dec: YouTube API audit form SUBMITTED (project kora247-youtube 16141779882, videos.insert only, default quota). Wait for Google's email to ehabelmetwaly@gmail.com. After approval: create the OAuth client + consent screen, then secrets YT_CLIENT_ID/SECRET/REFRESH_TOKEN for tools/reel/yt_upload.py.
- 21 Dec: menu tab «فيديوهات» → videos.html (index_base.html nav + icon). Story field video="<archive id>" shows an archived video inside a story (build.py). Posters now from second 8.
- 21 Dec: VIDEO ARCHIVE (BOBOS: keep every video on the site for Google). Every reel is kept for good on branch `videos` (append-only,
  never force-push it) and gets its own page videos/<id>.html (+ videos.html, sitemap, VideoObject). reels.yml does it automatically via
  tools/reel/archive.py → videos/videos.json on main → gen/videos.py builds the pages. Hand-made videos (summaries, cartoons):
  run `python3 tools/reel/archive.py FILE.mp4 YYYY-MM-DD-name META.json` in kora247-site (META = {title, caption, items:[{id,title}]}),
  then publish.sh. Never archive a video with a mistake in it. Home video share buttons now link to that video's page.
- 21 Dec: home-page news video now has a vertical share rail (native share, Facebook, WhatsApp, Messenger, X, Telegram, copy link) — app.py _reelshare(). BOBOS asked; do not remove.
- 20 Dec (main): everything above.
- 21 Dec (backup): 4b confirmed by BOBOS (story tasks stay, daily incl. Fri–Sun; main posts no stories). 3b: news run no longer posts stories itself. Metricool: Chrome fallback added. Metricool connector in the backup chat is linked to the wrong account (only brand 8722535 visible) → use Chrome web UI.
- 21 Dec (backup): BOBOS corrected — morning/noon reels ALSO go to YouTube + TikTok (Metricool). Backup uploads them by hand each run.
- 21 Dec (backup): BOBOS ordered the Mohamed Mounir death story to LEAD the noon reel. make_reel.py now pins any story whose id contains 'mounir' first (21 Dec only). MAIN must publish the story (id mohamed-mounir-king-dies-72-farewell) BEFORE 16:00 Cairo.
- 21 Dec (backup): removed the «رأينا»/«Our view» label from all 21 Dec stories (rule §2: opinion woven into flowing text, no label). Backup must NOT write «رأينا» or «Our view»; put the verdict inside the text («والواضح أن...», direct criticism/praise).
- 21 Dec (backup): Kora247 AD video (7 slides, 23 s, reel look + 24/7 clock) ordered and approved by BOBOS; posted on Facebook + Instagram (reel + story), YouTube, TikTok. Do NOT post it again without his order. Sources in gen/ad/ (ad copies of reel.html/make_reel.py; site tools/reel untouched). post_reel.yml has a new input story=yes (tools/reel/story_post.py) = Story on Facebook + Instagram.
- 21 Dec (backup): BOBOS: hand-made videos / ads he approves for «everywhere» must ALSO go to his personal Facebook profile as a STORY (reel → Share → Your story), like every reel.
- 21 Dec (backup): BOBOS: ONLY ads need his approval before posting. News reels (morning, noon, evening, match-day) post straight away, never ask him.
- 21 Dec (backup): BOBOS: the hero changes with every hourly run, picked from that run's new stories (see §2). Applies to MAIN and BACKUP.
- 21 Dec (backup) → MAIN: BOBOS's iPhone widget «مباريات Kora247» (artifact 73ZaZ934ZbYDDkSZLVRF9W) went blank white. The artifact is on the MAIN account (backup gets "not found"), so MAIN must fix it.
  Found: kora-live answers at 23:20 with source:"site", ts:null, and no "names" key (the fallback shape) — check that widget.js survives ts:null / missing names (Text({date:null}), names[x]); max 8 Images; a proper «مفيش ماتشات» state. Not confirmed as the cause: the code was not readable here.
  Then add lockScreen (rectangular, circular, inline) for Al Ahly in English: "Al Ahly SC" / plane or house icon + opponent / "Thu 24 Dec, 6:00 PM" in the phone's own time zone; score + minute when live; FT after.
  Data: tools/fetch_live.py now writes "next" into live/data.json: {id, ts (unix seconds), date, time, status, league, venue, home, away, opponent, is_home, checked}. Today's match with its score is in "fixtures" ("Al Ahly"), "next" is only the coming one. If "next" is missing, read errors.next / errors.next_by_date.
- 22 Dec (backup): the note above to MAIN on the iPhone widget is DONE, nothing to repair: BOBOS had a NEW widget made on the BACKUP account (artifact GQ3QRBAAL1Ntb9eXvodwXK, copy of the code in gen/widget/). It has the Home Screen sizes, a "no matches" state and the Al Ahly Lock Screen sizes. live/data.json now also has "crests" {API team name: slug}. The kora-live function seemed to stand still on an old copy ("updated" 21 Dec 23:10, source "site"): the widget takes the newer of the two files. Worth a look by MAIN (live.html uses it too).
- 22 Dec: YOUTUBE COVERS (approved by BOBOS, channel phone-verified): EVERY new Short gets its cover DURING the upload (rule at the top of this file), also on MAIN days: `python3 tools/reel/cover.py morning|noon|evening|matchday YYYY-MM-DD out.jpg` in kora247-site (other videos: "line 1/line 2" and a date), then YouTube Studio > the Short > Details > file input under Thumbnail > wait 5 s > Save ("Changes saved").
  - LIMIT: YouTube took 10 covers in one day, then asked for "One-time verification" (advanced features; only BOBOS can do that). New reels come first.
  - Done 22 Dec 00:50 Cairo: all 10 news and match Shorts of 19-21 Dec. The "21 December 2026" Short (Mounir) keeps its own picture.
  - STILL TO DO when the limit is back (23 Dec 01:00 Cairo on), keeping 4 a day for new reels: 1) the ad au4v5VjwaPE: "كل الكورة/24 على 7" "كل الأخبار وكل النتائج"; 2) redo the 10 with the newer layout (the "follow us" line is cut off in the channel grid): Z9yE1SWYwHc evening 21, YUpKc954HPY noon 21, G9ls3qK7c-w morning 21, WKhWI0M9aEw evening 20, VCn-ruimkv8 noon 20, gYaJkAzmwAs morning 20, MVvsxUeV29M matchday 20, -KvhTRg9WCY "أهداف/المباراة" 20, LnUa_R7N1xI "ملخص/المباراة" 20, 20PEEhnROgQ "أخبار/المساء" 19.
- 22 Dec (BOBOS): write «صرّح الإعلامي فلان بأن», never «قال الإعلامي» (qa.py blocks it). When BOBOS sends a video and says who speaks, name that person, still without the channel or programme.
- 22 Dec (BOBOS): share buttons on the home-page video stand OUTSIDE the video frame (beside it from 480px, in a row under it on phones), never on its text. app.py _reelbox.
- 22 Dec (backup): morning Short PbrH-a3hBRc is on YouTube + TikTok, WITHOUT its cover (daily cover limit). Do it first after 23 Dec 01:00: cover.py morning 2026-12-22. **DONE 22 Dec 14:55 Cairo: BOBOS verified the channel (advanced features approved) and the cover is on PbrH-a3hBRc.**
- 22 Dec (BOBOS): LEAGUE PAGE IS LIVE NOW. tools/fetch_live.py writes live/data.json "egypt_round" (current round of league 233: every
  match with date/time/status/minute/score; every 30 min, every 3 min while one is on). gen/egypt_live.py draws it on league.html
  (مباريات الجولة N, grouped by day: time → green light + minute + score → «انتهت»), the full table (league.html + table.html,
  from egypt_table) and the home sidebar (top 4 + the round list); assets/egypt-live.js redraws all of it every minute from
  /live/data.json. The old hand-typed R11 list and the table image on those pages are gone: never hand-type fixtures again.
  Home strip under the menu = today's top matches (build.py _pick_live), live the same way.
- 22 Dec (BOBOS, corrected the same evening): NAV BUTTONS = HIS OWN BUTTON IMAGES, used as they are, never redrawn.
  gen/navbtn/<name>-red.webp = normal (red, gold frame), <name>-black.webp = pressed / the page you are on.
  build.py copies them to assets/navbtn; CSS block "HIS OWN button images" in index_base.html. Do not change without BOBOS.
- 22 Dec 18:10 (BACKUP): publish.sh now retries the push to main up to 3 times (pull --rebase, our built pages win) when the live job or the other account pushed meanwhile; look for "PUSH FAILED" in the log. club_logos/flag-syria.png is WRONG (2 stars, must be 3): use clubs=[] for Syria until BOBOS sends a correct one. TikTok uploads = tiktok-latest.mp4 only.
- 22 Dec (BOBOS): Christmas snow (canvas #k-snow, inline script right after </header> in index_base.html) falls around the logo on every page. Real six-armed flakes + small dots, only in the banner above the buttons. It switches itself OFF on 8 Jan 2027 (BOBOS), no action needed.
- 27 Dec (BOBOS: «نفذ»): LIVE SKY. The header background on every page is a moving sky that matches the VISITOR's weather (gen/sky.js -> assets/sky.js, WebGL, no loop; weather + wind + sunrise/sunset from app.js, cache k247-wx 30 min). It moves even with the phone's Reduce Motion (he saw it frozen), only the lightning flash is softer then. No weather / no WebGL = old plain header. Dark look dims it (.72). Christmas snow REMOVED on BOBOS's order (27 Dec 15:25 UK): snow falls only when the visitor's weather is snow. Sample artifact: gen/sky_sample.
- 27 Dec (BOBOS: «الزرار القديم ده», the share-picture button): the class .b3d everywhere (not the menu) = his red and gold button (assets/btn/red.webp as border-image, index_base.html). A new red button only needs class="b3d". n3d = the light button (story links under an article, international tabs, goal sound): BOBOS saw them and said LEAVE THEM AS THEY ARE (15:38 UK).
- 27 Dec 15:43 UK: BOBOS made new red images for league / cup / league-cup (the old ones showed my repair); in gen/navbtn, ?v=4. league-black.webp still shows a repair under the letters: asked him for a black one.
- 27 Dec 15:56 UK: "send it to a friend" under the green WhatsApp button = his yellow images (gen/share-ar.webp, share-en.webp), same size as the green one.
- 27 Dec 16:07 UK (BOBOS): on wide screens the language button stands in the last column of the menu, level with the button above it; "back" stays next to Today's matches (index_base.html, grid of 230 px columns).
- 27 Dec 16:18 UK (BOBOS): MENU SPACING RULE: the same gap between ALL button rows and the same height in a row (54 px, gap 10; he measures it by eye and dislikes any difference). Block at the end of the style in index_base.html. livew-*.webp = Today's matches made wider for wide screens. New tables-red.webp (league table icon, not the calendar); tables-black, tables-red-en, tables-black-en still have the calendar: asked him for them.
- 27 Dec 16:22 UK (BOBOS): the pulsing light on a playing team's crest must be a full circle: the cell has overflow visible (td default cut it square); smaller on phones so it does not cover the name (egypt_live.py, tables_big.py, live.py).
- 27 Dec (BOBOS): the LOGO VIDEOS under the social bar are REMOVED from all pages (app.py TABVID=['index']). Do not bring them back. The home page keeps the daily news reel and the WhatsApp ad.
- 27 Dec (BOBOS: snow not visible on white, "like ❄️"): white look = blue emoji-like flakes, dark look = white flakes as before (index_base.html). Same count and speed.
- 23 Dec (BOBOS): snow made lighter and slower (max 28 flakes instead of 70, about 40% of the old speed). Keep it so.
- 22 Dec 21:05 (BACKUP): publish.sh commits the built site BEFORE pulling main (no autostash any more) and refuses to push conflict marks. A stash conflict put "<<<<<<<" lines on the home and league pages for a few minutes at 20:58; fixed at once.
- !!! 22 Dec 21:25 (BACKUP → MAIN): the conflict marks came back on the home page at 21:19 with "Christmas snow", because that push used the OLD publish.sh. ALWAYS `git pull` branch source first and use its new publish.sh. After every push to main: `git grep -lE '^(<<<<<<< |>>>>>>> )' origin/main` must print nothing.
- 22 Dec (BOBOS): English nav buttons = his English images (navbtn/<name>-red-en.webp normal, <name>-black-en.webp pressed/current, back-red-en.webp), switched by html[lang=en].
- 22 Dec (BOBOS): other buttons = his images too (navbtn/x-<sound|mute|table|national|more|fixtures>-<ar|en>.webp, class kx kx-<name>). app.py now checks 'id="k247-reel"'/'id="k247-tabvid"' (a CSS mention of the id used to stop the video box from being added).
- 23 Dec (BOBOS): ONE look for every table site-wide (global CSS block 'ONE look for EVERY table' in index_base.html): compact, name next to rank, striped rows + red hover, sign-safe numbers. Never give a table its own different style.
- 23 Dec (BOBOS): league tabs on tables.html = his images (navbtn/lg-<key>-<ar|en>.webp, class lgb); open league shown dark (no black version supplied).
- 23 Dec (BOBOS): red pills = his pill image (gen/pill-wide.png, pill-short.png; short when the text is short): news banner tag (cards.py .tag / .tag.short, cards_en follows) and video pills (tools/reel reel.html/matchday.html .pill, cover.html #d).
- 23 Dec (BOBOS, "one template, symmetry, English = mirror of Arabic"):
  * Every table box: same fixed width min(100%,720px), centred; standings tables (header has نقاط/Pts) get class "std" from a small
    script in index_base and use fixed columns (# 44px, numbers 50px, team = the rest) -> switching league changes only the data.
  * English mode: lang.js now flips every [dir="rtl"] (the whole page wrapper was stuck in rtl) -> news cards, strips, grids mirror.
    CSS swaps heading bars/padding and crest margins to the other side in English. Scores follow the page direction (home goals next
    to the home team in both languages). egypt-live.js + the home live strip speak English in English mode.
  * League tab buttons in 4 columns (4+4).
- 23 Dec: card grids use class cgc (fixed card width, rows centred); league-cup groups 2x2 (class grid2); boxes of standings tables follow their column count.
- 23 Dec: English mode translations added for tags, notes, legal/app pages, video texts (i18n_en.py STR.update blocks at the end); video pages use the story's CURRENT title (an old title still named a source). Nav images versioned ?v=3 (bump it when an image changes).
- 23 Dec: Shorts open on the cover for 0.5 s (yt_post.py uses tiktok_copy.sh). Shorts custom cover still needs the Studio step (API can't): BOBOS asked for it to be automatic; a scheduled task for it was blocked by auto mode pending his OK. Refresh button moved to bottom-left (was covering the top line). Mobile standings boxes full width.

- 2026-12-23: mobile (<600px) standings tables all identical: table.std fixed layout, # 24px, numbers 31px, last two 36px, team = rest; EN headers Won/Draw/Lost -> W/D/L on mobile. Same x/width on every league tab, AR and EN.

- 2026-12-23: SECOND FACEBOOK PAGE — the old 26K page renamed "Kora247 Online" (facebook.com/kora247.online.eg, id 1533671636883651) gets the same automatic posts: news photo posts (state live/fbnews-<id>.json, first run only seeds), goal/lineup posts (push_live.fb_send), reels incl. matchday (make_reel.fb_reel). All through tools/fbpages.py + repo secret FACEBOOK_PAGE_TOKEN_2 (owner adds it himself; no token = page skipped; a token of the main page is refused to avoid double posts). Stories are NOT sent there. Renew with the main token (~Feb 2027).
- 2026-12-23: WhatsApp bot prep — tools/wa_text.py (run in live.yml) writes live/wa.json: today's matches, 8 league tables, last 3 news as ready Arabic texts. Supabase function kora-wa still to build; owner is getting numbers (Meta portfolio Bob Media Productions is unverified and already has 2 numbers → use another portfolio or verify).
- 2026-12-23: THIRD FACEBOOK PAGE + STAGGER — old فرحة page (110776003991053, now "Kora247Online", 136K, already monetised) gets the same posts via FACEBOOK_PAGE_TOKEN_3. Extra pages post a few minutes after the main page (fbpages.STAGGER=300 s: 2nd page +5, 3rd +10): news via extra_wait, goals via /tmp queue (fbpages.enqueue/run_queue in fetch_live), reels sleep between pages. Owner goal: the pages that bring engagement + earnings continue. Weekly comparison: .github/workflows/fb_weekly.yml (Mon 07:10 UTC) -> live/fbweekly.json; scheduled task "Kora247 weekly Facebook pages report" (Mon 09:37 Cairo) messages BOBOS. Page insight metrics come back EMPTY with current tokens (add read_insights at the Feb 2027 token renewal); post-level reactions/comments/shares work. BOBOS FM must never post on the old فرحة page again (rule at top of bobosfm-site CLAUDE.md).
- 2026-12-23: WHATSAPP BOT READY (waiting for the owner's numbers) — Supabase project jhgowslwawyoiqevhivz, edge function kora-wa (source copy: supabase/kora-wa/index.ts, verify_jwt off, checks X-Hub-Signature-256). Answers from https://kora247.online/live/wa.json (tools/wa_text.py). Interactive list menu (matches, news, 8 league tables) + typed numbers 1-10 (Arabic digits too). Limit 6 replies per sender per Cairo day via table kora_wa_usage + rpc kora_wa_hit (sender stored as HMAC hash, rows >2 days deleted); last allowed reply carries a note; over the limit = silence. Reply goes out from the receiving number (multi-number ready). Secrets the OWNER sets: KORA_WA_VERIFY_TOKEN, KORA_WA_APP_SECRET, KORA_WA_TOKEN (optional KORA_WA_TOKEN_<phone_id>, KORA_WA_SALT). Webhook URL https://jhgowslwawyoiqevhivz.supabase.co/functions/v1/kora-wa (subscribe "messages"). Do NOT touch the Pets4Pals function whatsapp-webhook. Portfolio Bob Media Productions is unverified and full (2 numbers) → use another portfolio of the owner.

## WHATSAPP BOT NUMBERS (23 Dec 2026 evening)
- Live and answering (function kora-wa v9): +447348548385 and +447348548384 (BobToons, app Kora247 Bot 2355726755367991, token KORA_WA_TOKEN, secret KORA_WA_APP_SECRET), +447541303581 (Kayan Media House, app Kora247 Bot 2 1664891131784377, KORA_WA_TOKEN_2 / KORA_WA_APP_SECRET_2).
- kora-wa now tries every KORA_WA_TOKEN[_2.._9] per number and accepts every KORA_WA_APP_SECRET[_2.._9]; verify token = KORA_WA_VERIFY_TOKEN (fallback TOKEN_WA_VERIFY_TOKEN). It accepts Arabic or English digits (RTL marks stripped).
- Numbers added through the new-style app console stay PENDING: register them with function kora-wa-setup (add phone_id:waba_id to ALLOW, call ?phone=<id>); the two-step pin is kept in table kora_wa_numbers.
- Meta blocked code requests on BOBOS's account for 27 h (too many tries). Waiting: 07541303580, 07522741503..508. Pokanda app Kora247 Bot 3 (1842298586886440) created, terms accepted, rest of setup pending. Reminder set for 24 Dec 22:00 UK.
- 2026-12-24: WHATSAPP AD v2 (green button, 24 s; sources gen/wa_ad/) posted by MAIN on BOBOS's order: reel+story on the 3 Kora247 pages and his personal profile, story on Really ?, BOBOS Official, BOBOS FM, Instagram reel, YouTube Short + 16:9. TikTok = BOBOS himself. Do NOT post it again without his order. Home page has a FIXED card for it under the social icons (app.py WACARD, assets/wa-ad.mp4/.jpg): do not remove.
  post_reel.yml now: own covers (<name>-cover.jpg, <name>-cover-wide.jpg on branch reels), story=facebook (3 pages), pages=facebook (no Instagram), youtube=yes (tools/reel/yt_ad.py).
- 2026-12-24: akhbar.html is noindex on purpose: never request its indexing.
- 2026-12-24: DAILY REELS (morning, noon, evening) now = 6 stories (3.84 s each) + a 7.2 s WhatsApp bit («ما تنساش... تعرف أهم الأخبار على واتساب», phone + green button, headlines from the same reel) + the usual end, ~35 s. BOBOS approved. make_reel.pick(): max 2 per club first; a short window is filled from the last 26 h with stories not in an earlier reel (videos/videos.json). Match-day reel unchanged.
- 2026-12-24: YouTube copies of every reel (Short + 16:9) now end with a red «اشترك في القناة» button instead of «تابعنا للمزيد» (yt_post.subscribe). Facebook/Instagram unchanged.
- 2026-12-24: WEEKLY LONG VIDEO «حصيلة الأسبوع» (every Thursday, YouTube, 16:9, newspaper look): gen/weekly/ (week.html engine, make_week.py, week-YYYY-MM-DD.py = the week's slides, facts only from our published stories). APPROVED by BOBOS 24 Dec: published every Thursday 22:30 Cairo (after the night's match, with fresh result/table), everywhere like the reels; the video itself says «كل خميس 10:30 مساءً بتوقيت القاهرة». MAIN account does it.
  Steps: week-DATE.py (slides) + voice-DATE.py (BOBOS reads it, one recording per part, None = slide without voice) -> voice.py -> make_week.py week.py out.mp4 [voicedir] -> social.py out.mp4 "date" outdir -> push weekly* files as one commit on branch reels -> dispatch weekly.yml (sha, parts; never re-run all parts, that double-posts). Cached frames in cache/ make a re-render ~4 min (cold ~8).
- 2026-12-24: WhatsApp bot sends league tables as PICTURES (BOBOS approved): tools/table_img.py + pictures() in tools/wa_text.py -> live/wa/<league>-<hash>.jpg, drawn only when a table changes; wa.json carries img+cap, text stays as the fallback. kora-wa v12.
- 2026-12-24: LIVE TABLES (BOBOS): kora247-site/tools/live_tables.py. From kick-off both teams show +1 played and `live: w/l/d` (crest pulses green winning / red losing / grey level on home, league, table, tables, live and the WhatsApp picture); points, goals and rank follow the live score like FotMob; abandoned/cancelled match = all of it disappears; the result stays until API-Football's table has it. data.json: egypt_table (with live changes), egypt_raw (API), tables_live (other leagues). State live/kick.json. pulse.js removed.

## Fast scores and share button (24 Dec 2026)
- assets/live-core.js (K247L.get / K247L.table): every page reads live/data.json AND the Supabase function kora-live every 30 s and works the live tables out in the browser (same rules as tools/live_tables.py). Until the secret API_FOOTBALL_KEY exists in Supabase (BOBOS adds it himself), kora-live answers source "site" and the pages show data.json only.
- kora-live v7: 30 s cache while a match of our leagues is on, 2 minutes otherwise.
- live.yml polls every 50 s while an Egyptian league / Ahly / Zamalek / Egypt match is on, and pushes a goal or whistle at once (tools/live_urgent.py); everything else every 6 minutes.
- share.html opens WhatsApp with an invitation and a random bot number (api.whatsapp.com, because wa.me spoils the ball emoji). Button in WACARD (app.py); link also in the table captions (wa_text.py).
- 24 Dec 2026 22:24 Cairo: FIRST WEEKLY VIDEO «حصيلة الأسبوع» posted by MAIN through weekly.yml (sha e1b9f28e): YouTube 8S9lxCcQKxw, Short lBXljVBdiXs, 3 Facebook pages, Instagram reel, 4 stories; archived as videos/2026-12-24-weekly. Do NOT post it again. Voice = BOBOS (his own ad-libs are kept).
- push_live.py: a goal the API sends first without a scorer and then corrects is not posted twice.
- 24 Dec 23:50: BOBOS on the weekly Short: focused, quick, NEVER with his voice (cut-up speech is "very bad"), last page «عاوز تشوف الفيديو كامل؟ اللينك في الكومنتات», and the full video's link as a comment under it. Made by gen/weekly/short.py (short-YYYY-MM-DD.json -> weekly-short.mp4, 20 s, 128 bpm, one fact per page); weekly_post.py part "short" posts that file. After posting, in the Mac Chrome: write the comment with the link and pin it, and set "Related video" in Studio (links in Shorts comments are not clickable, the related video is). For stories make the same with end texts t="التقرير كامل الآن", p="على صفحتنا ويوتيوب" as weekly-teaser.mp4, not social.py's teaser.
- 25 Dec 00:05 (backup): BOBOS: reel stories moved to ~25 min after each reel (old times came before the reel was ready, so nothing was posted). See 4b.

## WHATSAPP NUMBERS — 24 Dec 2026, 23:00 UK
- Added tonight and CONNECTED: +447522741504 (Kayan, phone id 1582452051610392), +447522741505 (1605294245994046) and +447522741506 (1439124232627434), both Pokanda (WABA 1954572572618455, app Kora247 Bot 3 published, token/secret _3, webhook verified, "messages" on). Logo + site link set on all three. BOBOS confirmed all three answer (22:57 UK); they are on the site buttons (app.py x2, share.html). Add a new number there only after a real «ابدأ» got an answer.
- Meta blocks code requests for 27 h at the 4th number of a day (24 Dec 22:51 UK). Do at most 3 a day.
- Waiting: 507 + 508 -> portfolio Really ? (606890986664924, app Kora247 Bot 4 1872930950575541, published); 503 + 07541303580 -> pets4palsuk (546654216370057, app Kora247 Bot 5 2317201508823049, published). Still needed there: kora-bot system user + assets, token/secret _4/_5 (BOBOS pastes), webhook verify word (BOBOS types).
- WhatsApp Manager picture upload: the file input is created on click; override HTMLInputElement.prototype.click to append it to the page, then file_upload.
- 25 Dec 01:20 Cairo: weekly stories replaced on BOBOS's order: old voice teaser deleted by hand (profile, Really ?, 3 pages, Instagram), fast music story up everywhere (gen/weekly/story-2026-12-24.json via short.py). The Graph API cannot delete page stories (100) or IG stories (10): delete in Chrome. The evening reel run rewrites branch reels: push the weekly files again before any later weekly.yml run.

## حصاد 2026 (25 Dec 2026)
BOBOS asked for a 2026 year review from January: national team, clubs, Egypt and world, famous players. Made weekly/year-2026.py (6:06, music only) and weekly/short-year-2026.json (22 s) with make_week.py / short.py. NOT published: waits for his approval and for whether he records his voice.
- 25 Dec: BOBOS asked to try it with an announcer voice: weekly/announcer.py (offline Piper ar_JO kareem, model from the k2-fsa/sherpa-onnx tts-models release; pip piper-tts) + say-year-2026.py -> make_week.py year-2026.py out.mp4 voicedir. Best of 5 takes per line, checked with asr.py. Waits for his verdict; not published.
- 25 Dec: BOBOS: the Piper voice read vowels and foreign names wrong; wants Egyptian, foreign names said right (Liverpool in Latin), and to REVIEW THE AUDIO ALONE before it goes on the video. New: weekly/reader.py (Supertonic 3 from the sherpa-onnx tts-models release, voice sid 6, lines in say-year-2026-eg2.py). announcer.py/egy.py (Piper) are superseded. Audio sent; waits for his notes.
- 25 Dec 00:58: BOBOS: the synthetic pronunciation is not good, he will most likely record it himself. Script weekly/voice-year-2026.py (6 parts, 72 lines) given to him; then voice.py + make_week.py year-2026.py. Do not offer the synthetic voice again.

## WHATSAPP NUMBERS — 26 Dec 2026, 07:00 UK
- REGISTERED on Cloud API today, not yet answering: +447522741507 (phone id 1490295114171391, WABA 29581359814825742) and +447522741508 (1467864249754530, WABA 1510987324320899), both Really ?; +447522741503 (1528152197046652, WABA 1496331535322235), pets4palsuk. "Subscribe webhooks" is on for the three WABAs.
- kora-bot (admin system user) made in Really ? (61598145267453) and pets4palsuk (61598007663883), with the bot app (develop) + Kora247 WABAs (phone numbers + messages).
- DONE 07:15 UK: keys _4 (Really ?) and _5 (pets4palsuk) saved, webhooks verified in both apps, logo + kora247.online on the three profiles, BOBOS confirmed all three answer; they are on the site buttons (app.py x2, share.html). NINE numbers live. kora-wa-setup v8: ?phone=<id> re-subscribes and sets the site link, ?who=1 says which system user each key belongs to.
- +447541303580: Meta said wait 27 h (4th code of the day) = Sunday 27 Dec after 10:00 UK. pets4palsuk, app Kora247 Bot 5, "Add new number". SIM stays in his phone.
- DONE 27 Dec 2026, 14:50 UK: +447541303580 is the TENTH number and live (phone id 1481219985082046, WABA 1175372655280087, pets4palsuk, app Kora247 Bot 5, kora-bot assigned, name Kora247, site link + logo). BOBOS confirmed it answers; on the site buttons (app.py x2, share.html). kora-wa-setup v13 knows it. ALL TEN NUMBERS LIVE.
- 26 Dec 2026, WhatsApp display names: ALL nine numbers show "Kora247" (BOBOS ordered it; Meta approved at once). How: WhatsApp Manager > number > Profile > Display name > Edit > Submit, then kora-wa-setup ?phone=ID re-registers so the name goes live. Check: kora-wa-setup ?names=1 (read only). 384 + 385 belong to business 1275916930549915 (phone ids 1541074079084927 / 1531375286730864), Pokanda business 794677306102588. For 580 give the name Kora247 from the start.

## SITE BOT (26 Dec 2026, LIVE on every page; BOBOS chose the place: in the header, left under the logo)
- bot/bot.src.js -> `python3 bot/make_bot.py` -> kora247-site/assets/bot.js (club names filled in). Answers only from our own files (live/data.json + kora-live, live/tables.json, search.json): BOBOS wants NO outside AI, no key, no cost.
- Mascot animations assets/bot/bot-{idle,talk,wave,sleep}.webp + bot.webp, cut from BOBOS's own blue-background video (bot/key_video.py).
- app.py runs make_bot.py and puts the script tag on every page with a <header>. Not at the bottom of the screen: he said it is crowded there.
- The mascot in the header plays bot-loop.webp: one seamless 9.9 s loop cut from BOBOS's loop video (frames 35-330, bot/loop_video.py), also when the phone has Reduce Motion on: he asked for movement. Buttons inside the chat (full table, all matches, refresh) answer inside the chat and never leave the page; only a story opens its page, and the conversation is kept (sessionStorage).
- English mode: same script; English question words are mapped to the Arabic keywords (ENW), stories from search-en.json (built by make_bot.py from en-news + lang-en.json).
- League tables in the chat = board(): an HTML copy of the WhatsApp table picture (crests, all rows), crest glows green/red/grey while the club plays, refreshed every 30 s in an open chat. BOBOS asked for it.
- The «اسألني!» bubble is drawn INTO the animation (bot-ar.webp / bot-en.webp, bot/bubble.py + loop_video.py): BOBOS wants it only while he stands, gone while he lies down/sleeps.
- bot/test_bot.py = 40 real questions with the answer they must give; publish.sh runs it when the bot code changed and stops if one is wrong. Add a question there every time BOBOS reports a wrong answer. The newest story wins among equally exact ones.
- 2026-12-26: SILENT AD 30 s (BOBOS order; ChatGPT scenario, Meta AI filmed the man in 3 clips, each from the last frame of the one before; site screens + captions by ad.html). Sources gen/silent_ad/. SENT TO HIM, NOT PUBLISHED: wait for his approval. The line-up picture files lineup-1612317-ahly/ceramica were swapped in name; references swapped in articles_new.py (goes live with the next publish).
- RULE (BOBOS 26 Dec): an ad always has MUSIC. "صامت" from him = no speech, never no sound. Ad v2 = silent_ad/music.py (own synthesised 120 bpm bed + effects on the picture, goal.mp3 at 24.4 s), still waiting for his approval to publish.
- 26 Dec: ad v3 = BOBOS own music (silent_ad/bobos-music.mp3, 33.3 s, starts at 0, picture extended at the logo) + light effects (fx.py). My synthesised music was rejected by him: never use it. His voice-over may follow (text given in chat). NOT PUBLISHED: needs his yes.
- 26 Dec 17:05 UK: ad v4 = his own CapCut shake on the clean clip + fixed captions (ad2.html, r2.py, fx3.py). Sent, waits for his yes.
- 26 Dec 19:07-19:25 Cairo: BOT AD v4 PUBLISHED EVERYWHERE by MAIN on his order: reels on the 3 Kora247 pages + Instagram, YouTube Short NM25mC2P_4Q + 16:9 261kF8AbQ4o, TikTok 7723662874572229910; 30 s stories with swipe-up link on Really ?, Kora247.Online (+Instagram), Kora247 Online, Kora247Online, and without clickable link on his profile, BOBOS Official, BOBOS FM. Do NOT post it again. Facebook stories accept max 30 s (Business Suite): use a cut version. AI-made realistic picture: AI label on (YouTube via "ai":true in the json, TikTok isAigc, facebook.com story toggle).

## Player photos + goal card — APPROVED by BOBOS 26 Dec 20:24 Cairo («زي الفل») and WIRED in push_live.py
- BOBOS sent face sheets (Ahly 36, Pyramids 33, Zamalek 33) + Salah (Trabzonspor) + Marmoush (Tottenham). Cut to site assets/players/<club>/*.webp, map assets/players/players.json (API-Football id -> photo; ids checked against squads.yml). A Barcelona player's photo has no name yet: ask him.
- tools/goal_card.py = goal picture with the scorer's photo (crest when no photo; grey "own goal" version without photo). NOT wired: after his OK, push_live.goals() must pass player id + team + detail, photo by goal_card.find(), ordinary banner as fallback. Target: Pyramids–Zamalek Sun 27 Dec 20:00.
- push_live PLAYER_TEAMS still has Liverpool/Man City: Salah is at Trabzonspor and Marmoush at Tottenham -> add both (exact API names) when wiring.
- Later, each as a sample first: line-up pictures with faces, small photo on player news banners, photo in the bot.
- v2 after his note (17:58 UK): NO frame round the photo, and the word is «جوووووووووووووول!». Samples sent, waiting for his OK.
- v3 (18:00 UK): he disliked the red glow on the chin -> no fade on heads, dark floor under the head, light halo round the hair removed (gen/players: cut.py, clean.py, samples.py).
- WIRED: push_live.goals() -> goal_card (photo by API player id inside the scoring club only). Scorer missing in the API: phones at once, Facebook waits up to 4 min for the name so the photo is there. Own goal: gaining club worked out from the score. Shootout penalties are not posted as goals. PLAYER_TEAMS = Trabzonspor, Tottenham, Egypt. Test without sending: gen/players/test_goals.py.
- BOBOS is making the player names in a nice font (Ahly first; number before the name): cut them like the photos and use them on the card.
- Zain font (OFL, his files, assets/fonts/zain) + red number badge before the name = gen/players/goal_card_zain.py, SAMPLE sent 19:00 UK, waiting for OK. To switch on: copy it over site tools/goal_card.py, and in push_live.scorer_card add "no": hit and hit[3], and no=card.get("no") in _g.make. Shirt numbers are in players.json (Ahly + Zamalek checked against the clubs' official lists; API-Football numbers for Zamalek are wrong).
- Nikasha font (brush handwriting, "All Rights Reserved" by Aria Fakhari): samples sent 19:10 UK. NEVER commit the font files to the public repos; use only after BOBOS confirms the licence. My advice: BOBOS signature / man of the match only, not news or goal names.
- 18:55 UK: BOBOS loves Zain («الفونت الاولاني روعه») -> goal card with Zain + number badge is LIVE in push_live. Nikasha rejected for reading (hard to read). Asked him about moving the other match banners (whistles, man of the match) to Zain: waiting.
- 26 Dec 19:02 UK: byline at the end of every story/article by his order (BYLINE in build.py).
- 19:06 UK: byline is «بقلم : BOBOS» everywhere (he changed his mind about the real name within minutes; never bring it back).
- 26 Dec 21:34 Cairo: question post «هل يهاب الأهلي بيراميدز؟» on the 3 pages by his order (flash.py with "lead" + "nopush"). Before writing a story ALWAYS grep duplicates first (a second Hany story had to be removed at 21:43).
- 26 Dec 19:47 UK: Zain is for PLAYER NAMES ONLY (name + number). Titles, scores, minutes, team names and all other banners stay CAIRO. The other match banners are not to be changed.

## Player photos on news banners (BOBOS, 26 Dec 2026)
- A story about a player whose photo we have shows HIS photo on the banner, WITHOUT name and number (the headline says it). Automatic: `players_in.py` looks for the player's name in the cardspec `h1` (max 2 players; results x-y keep the two crests). So write the player's name in h1.
- When h1 does not name him, or for Bakrar («بقرار» is also an ordinary word): cardspec `players=['ahly/mounsef-bakrar']`. To switch it off: `noplayer=True`.
- Common names (أحمد عيد، شريف…) count only when his club is in the story's clubs. New photos: add to site players.json; new spellings: ALIAS in players_in.py. ALWAYS look at the banner: right man?
- On these photo banners the crests stand BIG under the headline, never small and never touching the stripes (BOBOS, 26 Dec 2026).

- **Order of today's matches (BOBOS, 26 Dec 2026):** the strip under the menu and live.html always show: playing now FIRST, then still to come by kick-off time, then postponed, then the finished ones from the LATEST to finish back to the first (the first match that finished is the LAST in the row). Right to left in Arabic, left to right in English. Never sort them by importance only.

- **"شارك الصورة" button (BOBOS, 26 Dec 2026):** assets/share-img.js, beside «مباريات الجولة» on league.html (draws the round as a branded, watermarked 1080-wide picture in the browser, live scores included) and beside the table title on league.html and table.html (sends the WhatsApp bot's table picture). Phones/tablets open the share sheet; computers download. The picture is prepared BEFORE the tap, otherwise iPhone/iPad refuse the share sheet.

- **News tabs (BOBOS, 26 Dec 2026):** every news tab (league, cup, league cup, pros, national, world, home) shows the LAST 10 stories only, then «المزيد من الأخبار» → a page of DATE buttons (akhbar.html for all, akhbar-<tab>.html per tab) → a date shows that day's stories only. sections.py news_box()/days_page(). A new news tab must use news_box().

- **Next round in the bots (BOBOS, 26 Dec 2026):** «مواعيد مباريات الجولة القادمة» = choice 2 in the WhatsApp menu (kora-wa, wa.json "round": text + picture from tools/round_img.py, live/wa/round-<hash>.jpg) and a quick button in the site bot (roundBoard, with «شارك الصورة»). WhatsApp lists allow 10 rows: the French league table is choice 11, by number or name only.

- **EVE OF EVERY LEAGUE ROUND (BOBOS, 26 Dec 2026):** the day before a round starts, from 19:00 Cairo, the round picture + the league table (fresh) go side by side in one post on the 3 Facebook pages, and as 2 stories on the 3 pages + Instagram: automatic (kora247-site tools/round_post.py, round_post.yml, started by tools/reel/check.py, state live/round_post.json; a failed page story = redo input "pageid:table"). His PERSONAL PROFILE has no API: the first news run after the post (state "profile" = the round key; compare with the log below) puts live/wa/story-round.jpg and live/wa/story-table.jpg on it as two stories in the Mac Chrome (facebook.com/stories/create, personal profile active, file input, Share to Story). Not on Really ? unless he says so.
  Profile log: 13-2026-12-27 done 26 Dec 23:25 Cairo.
- 27 Dec 2026 (Cairo): BOBOS ordered the round-13 post deleted and reposted in the 1:2 size: done on the 3 pages (round_post.yml input repost=true; finds exactly one post by its first words, deletes, posts again, no stories). The older "question" post: he has not answered, leave it.
- 27 Dec 2026 01:06 Cairo: BOT AD picture POST (feed) published on his order («في كل مكان») on the 3 Kora247 pages (new: site tools/page_post.py + page_post.yml, files in tools/posts/), his profile, BOBOS FM, BOBOS Official (Chrome, AI label on). Not on Really ? (stories only there). Do NOT post again.
- RULE: when BOBOS says an ad goes «في كل مكان», that means reel + STORY + a normal FEED POST on every page and his profile. Do all of them the first time, and never ask again for what he already ordered.
- 27 Dec 2026 (BOBOS): MATCH-DAY VIDEO now has a player scene «من يصنع الفارق؟» (tools/reel/matchday.html S7): matchday.json "players": 3 of the home team then 3 of the away team, keys from assets/players/players.json, ONLY men who are in the squad (never banned/injured). Always fill it. The first news run after 09:30 checks the reel is live on the 3 pages + Instagram + YouTube, posts tiktok-matchday-<club>.mp4 via Metricool, and names the match-day video in the report to BOBOS.
- RULE (BOBOS, 27 Dec 2026: «انت غيرت المواعيد بإذن مين»): the hourly news runs are ALWAYS at minute 40 Cairo (08:40, 09:40 ... 23:40, Fri-Sun). Never move, skip or shift a run for any reason without asking him first; a late job (match-day reel check etc.) waits for the next :40 run.


## المظهر الأبيض (27 Dec 2026) — BOBOS chose «الابيض»
- The whole site is LIGHT now. gen/theme.py runs as the last step of build.py and turns the old dark colours written by the generators into the light ones. Never go back to dark, never add a dark box: a new dark colour in a generator goes into the maps of theme.py.
- `python3 theme_check.py` (after a build) lists text that is hard to read on every page, Arabic and English; only the WhatsApp video play button may be listed.
- Kept as they are: footer, logo, his red buttons, news banners, round/table PICTURES and the bot's round/table card (dark on purpose, pictures for sharing). Bot window colours are in bot/bot.src.js.


## SEO decisions (BOBOS said yes, 27 Dec 2026)
- Search Console 27 Dec (its data up to 21 Dec): only 10 pages indexed (38 on 19 Dec), 125 discovered not crawled, 43 crawled not indexed. No manual action, no security issue. sitemap.xml had told Google every main page was last changed on 11 Dec: fixed in legal.py (daily pages carry today's date).
- NEWS RUNS: **2 STRONG stories per run, not 3-4.** Longer (5-6 real paragraphs instead of 4), with our own numbers, comparison or opinion that other sites do not have. Hourly times stay :40.
- About 10 indexing requests a day in Search Console, unique articles first (maqalat, league/table pages, our own analysis), not quick news.
- Do NOT apply for AdSense while so few pages are indexed.

## Two looks (27 Dec, BOBOS: «ماشي خليها الاتنين بس»)
- White (default) + dark, chosen by the visitor with the sun/moon button in the header corner (BOBOS: top LEFT in Arabic, top RIGHT in English, never inside the search box); kept in localStorage k247theme. Code ready in theme.py behind env K247_DUAL (default '1' = on, LIVE since 27 Dec 16:30 Cairo, approved). After any colour change run `python3 theme_check.py` and `LOOK=dark python3 theme_check.py`.

- 27 Dec 16:47 (UK): BOBOS sent the 4 missing buttons (tables-black, tables-red-en, tables-black-en, league-black): installed, 460x108, ?v=4. He keeps the text "Top Fixtures". He said yes to widening: back/language buttons are now 460x108 files (*-w.webp) and 230px wide like the rest, no gap left. No button images are awaited any more.

- 27 Dec 17:20 (UK): BOBOS sent the new red Arabic tables button (white sheet + cup, same drawing as the other three): installed, ?v=5.

- 27 Dec 17:23 (UK): BOBOS gave TWO EMPTY BUTTONS for any future repair or new button: gen/blankbtn/red.png and black.png (1512 wide, transparent). RULE: a new or repaired menu button is made by writing on THESE (Cairo Black, white, icon on the right in Arabic / left in English), saved 460x108 webp in gen/navbtn. Never patch or paint over a finished button again.

- 27 Dec 17:25 (UK): the "international tournaments" button no longer carries the European star ball (BOBOS order): his globe on his empty buttons, made by intl_btn.py (red/black, ar/en, ?v=4). Use intl_btn.py as the model for any new menu button.

- 27 Dec 17:45 (UK): official line-up Pyramids v Zamalek flashed (3 pages + story official-lineup-1612324) from BOBOS pictures; flash.py now takes "kit" and "gk" colours. SITE PUSH IS BROKEN: OneSignal answers 401 (secret ONESIGNAL_API_KEY in GitHub is no longer valid); BOBOS must make a new App API key in OneSignal and paste it himself in the GitHub secret.

- 27 Dec 17:46 (UK) BOBOS ORDER, to do AFTER tonight's match (ends ~22:00 Cairo): (1) open the OneSignal key page + GitHub secret page for him, step by step; (2) add LIKE and DISLIKE buttons to every news story and article, Arabic + English; (3) then the league logos on the tables page (flags?).

- 27 Dec 17:56 (UK): BOBOS ORDER: the visitor clock + city + weather moved from the strip under the menu into the header (#k247-now, bottom centre, no frame; under the search on phones). The strip keeps the visitor number only.

- 27 Dec 18:05 (UK) BOBOS: AdSense: "too early, I will not apply now" (do not ask again until many more pages are indexed). INDEXING REQUESTS ARE DONE DAILY BY THE BACKUP ACCOUNT ONLY, from the queue list in CLAUDE.md; the MAIN account must not send any (the ~10 a day quota is shared), it only adds pages to the queue.

- 27 Dec 18:39 (UK) BOBOS ORDER: ball possession on the goal, half-time, second-half and full-time pictures: push_live.py possession() (API fixtures/statistics) -> banner.py / goal_card.py poss=(home, away); no numbers from the API = the picture goes out without it. The second-half picture says "possession of the first half".

- 27 Dec 18:55 (UK) BOBOS: the possession bar has the colour of the SHIRTS WORN THAT NIGHT (never our red): push_live.py shirts() = tools/lineup_manual.json "kits" (flash.py writes it) > API line-up colours > KITS. Black/white shirts keep the white outline.

- 27 Dec 19:09 (UK): BOBOS asked to see the first half of Pyramids v Zamalek as events + numbers: sample gen/match_sample/mk.py (real API data in h1.txt), SENT, waiting for his yes before it goes under the match on live.html. API possession for the first half = 57/43 (FotMob showed 50/50; the API itself gives Zamalek more passes). match.yml now also prints half-by-half statistics; start it with gh api .../match.yml/dispatches (gh workflow run gives 403).

- 27 Dec 19:14 (UK) BOBOS ORDER (approved the match-stats sample, WHITE look liked): tonight after the day's work: (1) the recap video carries these match statistics; (2) a MATCHES page: every match we covered since the site began, newest on top, grouped by date; opening a match shows its page with events + numbers like the sample (gen/match_sample); (3) the same under the live match on live.html.

- 27 Dec 21:25 (Cairo) MATCH PAGES LIVE: gen/matches.py -> /matches.html (list by date, newest on top) + /match.html?id=<fixture>. Data live/matches/<id>.json + index.json by kora247-site/tools/match_data.py: the live job refreshes every covered match (Egyptian league/cups, Ahly, Zamalek, Pyramids, Egypt, Trabzonspor, Tottenham). ANY OTHER MATCH WE REPORT (Premier League, Spain...): add its page: `gh api -X POST repos/ehabnofall/kora247-site/actions/workflows/matches.yml/dispatches -f ref=main -f 'inputs[ids]=<fixture id>'` (ids are in live/data.json). Arabic player names: tools/names_world.py (unknown foreign names stay Latin, never guessed), then `python3 tools/match_data.py rename`. live.html has the link «الأحداث والأرقام» on each covered match.

- 27 Dec 21:30 (Cairo): the EVENING reel has a scene with the statistics of the day's Ahly/Zamalek/Egypt/Pyramids match(es) (make_reel.matches_today, reel.html .mt), 5.6 s each, bars in the shirt colours.

- 27 Dec 21:30 (Cairo): the live job had hung in a git conflict (it and matches.yml both wrote live/matches/*.json) from 21:14 to 21:29. Fix: tools/live_sync.sh (pull/push that rescues itself; the job's own live files win). Do not dispatch matches.yml for a match that is being played.

- 27 Dec 21:40 (Cairo): BOBOS could not find the match pages from the home page -> menu button «أرقام المباريات» (stats_btn.py on his blank buttons, navbtn/stats-*.webp, after the league tables). RULE: every new page gets a visible way in from the HOME page before saying it is ready.

- 27 Dec 22:16 (Cairo), BOBOS: match pages are shared EXACTLY like a news story: the round share buttons send the link live/matches/<id>.html and its preview is the picture live/matches/<id>.jpg (tools/match_card.py, 1200x630, our watermark). NO separate share-picture / save-picture buttons (he refused them). The live job makes the picture when the score or state changes. After the final whistle the API still corrects its numbers: read live/matches/<id>.json right before publishing a report.

- matchday.json: when only one club's photos exist give 6 players of that club: the scene shows two rows of three (28 Dec Ahly v Ittihad). bot test runs in /home/claude/gen.

- 27 Dec 23:02 (Cairo) BOBOS: EVERY Short on the channel, ads and special videos too, has a cover in the SAME look (cover.py "line 1/line 2" "pill"), with a strong HOOK that makes people open it; a person's video carries his picture (5th argument = photo, text "white/red" on one line). Done: bot, WhatsApp, 24/7, crazy week, Mounir.

- 27 Dec 23:15 (Cairo) BOBOS: the Mounir Short KEEPS its title "21 December 2026" (the day he died). Never change it, never ask again.

- 27 Dec 23:36 (Cairo): LIKE / DISLIKE live on every story and article (build.py like_box + LIKE_JS, opinion.py; id "maqal-..." for articles). Server: Supabase function kora-vote, table kora_votes. One vote per browser, a second tap takes it back. LESSON: he had asked for them already; do not wait for approval twice when an order is clear.
- 27 Dec 23:55 Cairo: TWO MEN OF THE MATCH went out (official El Said story + automatic ratings post calling El Shenawy «رجل المباراة»). BOBOS: «امسح الغلط من كله». The Shenawy post was moved to the bin on the 3 Kora247 pages (facebook.com, Switch into the page > post menu > Move to bin; then switched back). push_live.py + banner.py now say «الأعلى تقييمًا بالأرقام». «رجل المباراة» = official award only. Third page address is now facebook.com/Kora247.OnlineEGY.
- 28 Dec: PICTURES INSIDE A STORY: a["mid"]=[(after_paragraph, src, caption, w, h)] in articles_new.py + EN "mid" captions; files in assets/news/in/. First use: the Super Cup letter + regulations («نزل صورة الخطابين في وسط الخبر»), cut from the video HE sent (paper only, no channel logo).
- 28 Dec: Mon-Thu there is no hourly news run, so NOBODY posts tiktok-matchday-<club>.mp4: on 28 Dec it was missing on TikTok until BOBOS asked at 12:06. Before any Mon-Thu match day plan a check at ~10:00 Cairo (send_later) that posts it and tells him.
- 28 Dec (BOBOS): never write the word «ساخر» on an article or its picture; the reader gets it from the text. Article pictures: ask ChatGPT in his Chrome (signed in, plan Go; photoreal, invented people, no text/logos), not my own drawings. No download needed: show the image full width and take screenshots, then stitch.
- 28 Dec (BOBOS, after the weekly pages report: ~4 views a post): NO cut in the number of Facebook posts; he expects old «فرحة» followers to leave and football fans to come once people share. What he wants instead: strong HOOK in every headline and topic. Do not propose fewer posts again.
- 28 Dec 11:33 UK: NEW OneSignal key (named kora247-site, IP allow list off) put by BOBOS in the GitHub secret; test push to his iPhone OK (workflow push_test.yml, input sub = one subscription id, never everybody). live.yml restarted to load it: goals + news pushes are on again. Only 3 subscriptions exist (iPhone, Mac, Windows).
- 2026-12-28: The «🔔 اشترك للإشعارات» button had VANISHED from every page since about 18–21 Dec: app.py skipped it because the word k247-notify is also in the <head> CSS. It now tests for id="k247-notify". Place (lang_src.js placeBell): phones = in the menu, home right cell beside the language button, inner pages a full row; computers = under the search box (so the robot and the clock do not move). app.html iPhone steps rewritten for iOS 26/27 (menu button → Share → View More → Add to Home Screen, Open as Web App ON).
- 2026-12-28 ANDROID APP (BOBOS said go, Android first): code on branch `app` (Java, package online.kora247.app). It opens the site full screen in Chrome's engine (TWA, so OneSignal web push works) + home-screen widget of today's top matches (MatchesWidget.java, data from live/data.json + kora-live). Every push to `app` builds and tests on an emulator (workflow "Android app"), result on branch `app-build` (unsigned + screenshots). Signed by hand in the main chat's workspace (/home/claude/keys, NEVER in the repo); its fingerprint is in /.well-known/assetlinks.json on the site: keep that file. The file is NOT on the public site. His old Google Play account was closed by Google on 20 Oct 2024 (unused): a new one is needed only for the store. His Apple account is a free one, no paid membership. Store seller name shows his legal name: he must decide first.
- 2026-12-28 APP PLAN (BOBOS): the app must be more than the site. He REFUSED score predictions («بتحسس الناس انه قمار»): never propose predictions, points for guesses or anything like betting. Plan shown to him: pick your club, own alerts per club, live score on the lock screen, real app screens with a bottom bar. Screens go to him as pictures first; build only after he approves.
- 2026-12-28 APP: a user can follow SEVERAL clubs (BOBOS asked): one main club (star, fills the «فريقي» screen) + any number of others, and each club has its own alert switches (goals, line-up, before the match, start/end, news). Not built yet: waiting for his approval of the 5 screens.
- 2026-12-28 BOBOS approved the 5 screens («ابني»). THE APP = page /m/ (gen/appweb/: app.js, app.css, build_m.py, called at the end of build.py; noindex) opened by the Android app. Data: live/app.json, live/xi/<id>.json and personal alerts from tools/push_app.py (called by fetch_live.py). Who wants what = table kora_follow + function kora-follow in the Pets4Pals Supabase (readable only by this repo's live job through its GitHub identity: live.yml has id-token: write). App users carry the OneSignal tag app=1 and are left out of the pushes to everybody (push_live.send, push_news.send use a filter now). Kinds: g goals, l line-up, b 30 minutes before, s start and end, n news.
- 2026-12-28 13:20 UK: Android app version 2 (the 5 screens, several clubs, score on the lock screen, my clubs first in the widget) built and tested on the emulator, file given to BOBOS in the main chat. Still to see on his phones: real alerts arriving, full screen without the address bar, live score during Ahly–Ittihad. Workflow "App followers check" prints how many phones chose clubs.
- 2026-12-28: BOBOS's Android phone is a Samsung whose default browser is Samsung Internet: alerts were accepted but never shown. The app now always runs on Chrome when it is installed (MainActivity.createTwaLauncher) and asks for its own alerts permission (FollowActivity). Site pages opened from the app show a red bar «رجوع للتطبيق» (app.js, sessionStorage k247_m).
- 2026-12-28 14:40 UK: THE ANDROID APP NOW GETS ITS ALERTS ITSELF, no browser (BOBOS opened Firebase project kora247-app, free Spark plan). tools/fcm.py sends to topics «club-kind» (kind x = silent refresh of widget and lock score); the app subscribes by itself (PushMessage.java). NO KEY EXISTS: GitHub jobs of this repo (branches main and app) are trusted by Google through the workload identity pool «github», BOBOS approved it. Never create or ask for a service-account key. Start address of the app is /m/?a=2 (a=2 = native alerts, OneSignal is not loaded there). Table kora_follow is now only for a future iPhone/web version. Test: workflow "App alerts check" with input test=<club slug> sends six alerts marked «تجربة» to everybody who follows that club in the app: only before the app is public. Build results on branch app-build are sealed (.enc, opened with /home/claude/keys/box.key).
- Files for BOBOS's phone must have a NEW name each time (kora247-NEW, then kora247-5 ...): with one name his phone installed an old download (28 Dec 2026).
- 28 Dec 17:00 (UK 15:00), app alert SOUNDS (BOBOS: not the phone's own sound): goal = goal.mp3 (crowd), start = whistle-half.mp3, end = whistle-full.mp3, line-up / before the match / news = outro-kora247.mp3. In PushMessage.CH, picked by the title («انتهت» = end, «أُلغي» = start whistle). Android never changes the sound of an existing channel: a new sound needs a new channel name (goal3 ...). Sent as kora247-sound-5.apk. BOBOS then sent his own green "APK download" button picture (Kora247 logo + Android robot); where it goes and the public download itself wait for his clear answer (auto mode refused a public APK before).
- 28 Dec 15:40 UK: BOBOS chose the app sounds from HIS files: start = one blast of his gymnasium referee whistle, end = the same three times (2 short + 1 long), goal = his whistle_goal_crowd_3s cut to 1.9 s (whistle + loud crowd), no silence at the edges; Kora247 identity sound for the rest. Channels goal3/start3/end3/lineup3/before3/news3, kora247-sound-6.apk (5 is void; replaced by kora247-app-7.apk). The site's own match-page sounds are unchanged.
- 28 Dec 16:30 UK, THE APP IS NOW A REAL APP (BOBOS: «مش عاوز الموقع يظهر كموقع جوه التطبيق … تطبيق كامل»): no Chrome/TWA any more. MainActivity shows OUR screens from inside the APK (src/main/assets/shell, copied by app/sync.sh from the site's /m/ before every push of branch app); Shell.java fetches a newer set (m/shell.json, md5 of every file) in the background and uses it from the next start, so a change in gen/appweb reaches phones after publish.sh with NO new APK. If a new set needs new phone functions raise "n" in build_m.py AND Shell.CAN. window.K247App = start, saved, ready, follow, settings, widget, share, open, bars.
  Every news story, article, video, competition, table, «المحترفون», cup = a screen (S.* in app.js); page() reads the site's page and keeps only its content; way() turns any address of ours into a screen. NEVER link from the app to a page of the website. The red bar «رجوع للتطبيق» is gone from the site.
  «احفظ إعداداتي»: e-mail only, no password (BOBOS). Function kora-save, tables kora_saved / kora_saved_salt / kora_saved_try: only a salted fingerprint of the address. Google's own backup copies prefs k.xml (clubs); own.xml (subscriptions, permission asked) is never copied.
  FIVE LOOKS (BOBOS sent the pictures, «حطهم اختيارات»): white (default), dark, red, blue, green: المزيد > شكل التطبيق; css .k .red/.blue/.green, pictures bg-*.webp. Always the real crests.
  Number on the icon: opening the app clears its alerts (PushMessage.seen), the lock-screen score stays. Sounds: 7, channels *4 (goal, start, end, line-up = mixkit 2869, news = 2870, before = 2574, cancelled goal = 2865).
  He asked about protection: told him no app is 100% safe, no secret in the APK, the weak point is the PUBLIC repo (source and app branches): offered to move app + generator to a private repo, step by step, after this version.
- 28 Dec 16:45 UK: kora247-app-7.apk sent (real app, five looks with ONE structure = the red one, only colours differ: BOBOS). Checked on the emulator: news, story, video, back, looks, save by e-mail, offline, widget, alerts cleared on opening.
- 28 Dec 16:50 UK (BOBOS): in the app's table the live light follows the score like the site: winning green, losing red, level grey.
- 28 Dec 17:05 UK, app, BOBOS's notes from his phone, all done: header identical on every screen (stadium, ball, logo, bell; only the back arrow is added), NO share button in the header (one share button under the story), match tables of the site become match rows (page() in app.js), ten-column standings keep place/team/played/difference/points, nothing may run off the screen (test all screens at 344 and 390 px), stats bars wear the shirts: unknown shirt '#444' = the club's colour from match.html KC (names.json "k").
- 28 Dec 17:10 UK (BOBOS): the app writes 1 2 3, never ١ ٢ ٣ (ar() in app.js); a match in a list with no day heading always shows its day.
- 28 Dec 17:20 UK: push_app.old_lineups fetches the line-ups of matches already played (5 a poll, 2 tries), after the alerts are sent.
- 28 Dec 17:27 UK: official line-up Ahly v Ittihad flashed on the 3 pages + story official-lineup-1612327 + app (live/xi by hand + alert; push_app takes a hand-made xi file as official). kora247-private (private repo) made at BOBOS's order; full history of source copied there, app NOT yet, nothing deleted from the public repo: workflows reels.yml and lineup_story.yml and the backup account still read branch source of kora247-site.
- 28 Dec 18:55 UK (BOBOS: «تنسيق الاشعارات شكله بدائي ووحش … الارضيه واخده لون كل فريق … زي البابل الشفاف»): app notifications are now a MATCH CARD (Card.java): glass bubble, ground in the two clubs' colours (home on the right), crests, score, minute pill; three sizes (folded, pop-up, open). Same card for the lock-screen score (LockScore) and for every match alert. push_app.py sends hs, as, hn, an, m, s with each alert (m is written away - home, because the card is drawn left to right). Club colours: Card.COL; other clubs take the strongest colour of the crest. From 60 on the minute is written, not run (the phone's clock would write 1:07:04). Each alert has its own group, or Android folds them into plain text.
  Late start alert (first whistle ~18:01, sent 18:03:04): tools/live_urgent.py now asks every ~12 s from 4 minutes before a kick-off until the whistle, every ~25 s in play (before: 120 and 50).
- 28 Dec 19:45 UK (BOBOS: «مش واخده الاطار كامل ؟ مش مهم اللوجو»): kora247-app-9.apk, the card IS the whole notification (Card.full). Only possible when the app is built for Android 11 (gradle.properties appTarget=30): from 12 on the phone puts its own frame around it; running over the edges and negative margins are cut off (tried). GOOGLE PLAY needs a newer target: build with -PappTarget=36, framed card comes back by itself. OPEN before giving this build to new people: with target 30 the app cannot ask for the alerts permission itself on Android 13+ (emulator: after a fresh install no question appeared, no alerts); his phone had it already.
- 28 Dec 20:05 UK (BOBOS: «عندي عقدة السيميتريه … مش محتاج اللمبه»): kora247-app-10.apk (replaces 9, which he never installed). Widget and card: NO light beside the minute, the green minute exactly in the middle, the dash of the score exactly in the middle (MatchesWidget.score). Widget rows, crests and names grow with a tablet's width; the notification card keeps its size on a tablet. RULE: symmetry everywhere in what he sees. Still OPEN: a fresh install built for 30 does not ask for the alerts permission on Android 13+ (making the channels late did not help): show our own message that opens the phone's settings.
- 28 Dec 20:30 UK (BOBOS): widget title is always «مباريات اليوم» (never «تُلعب الآن», some matches are over); before the first match «أول مباراة بعد» + counter. The two titles are read from live/data.json "widget" (tools/fetch_live.py), so from kora247-app-11 on new words need no new app. A phone with our alerts closed sees a sheet right after choosing the club and a card on «فريقي» that open the phone's settings (app.js shut()/sheet(), bridge alerts()).
- 28 Dec 20:15 UK (BOBOS: «اذا اسم النادي طويل يبقى تستخدم المختصر، الاتحاد، المحله، القناه وهكذا»): SHORT CLUB NAMES in the app's small places only (match card, lock-screen score, widget): one list, kora247-site/tools/short_names.py; site, stories and the text of the alerts keep the full name; two equal short names in one match = both stay whole. ALERT CARDS: done by the server (push_app.py), works in app 10 too. WIDGET + LOCK SCORE: MatchesWidget.parse reads live/data.json "short": pushed to branch app from another chat (not the main one), so it is in the phones only from kora247-app-11 on. MAIN CHAT: pull branch app before building 11.
  Widget order: in play, coming next, then finished with the LAST one to finish on top (live/data.json "ended").
- 28 Dec 20:46 UK: kora247-app-11.apk sent to him in the main chat: title «مباريات اليوم», last finished on top, short names, message when alerts are closed. Checked on the emulator.
- 28 Dec (BOBOS: «اذا عملنا نسخه بعد كده ابقى سميها v1.12»): from the next one on the app versions are called v1.12, v1.13 ...: file kora247-v1.12.apk AND versionName in app/build.gradle (raise it by hand for each version sent to him; versionCode counts by itself).
  v1.x = test versions; the first one for Google Play is v2.0 (BOBOS 28 Dec): build it with -PappTarget=36, bundle (.aab), framed match card.
- 28 Dec 21:00 UK (BOBOS: «شغل نفس الأصوات بتاعتنا على الشورتكت»): sounds.js (every page, only in the home-screen shortcut): the 7 app sounds (assets/sounds/app/*.mp3 = copies of app/res/raw) for goal, cancelled goal, start, end, line-up, 30 min before, news, ONLY WHILE THE SHORTCUT IS OPEN; a website cannot choose the sound of an alert that comes while it is closed. On from the start, the button of live.html turns it off (k247_snd=0). live.html uses the same files. If he changes a sound in the app, copy it there too.
- 28 Dec 21:03 UK: v1.12 TO DO, TOMORROW (29 Dec) after he has tried 11 («ابقى ضيفه بكره لما نجرب ال١١»): a switch «اقرا التنبيه بصوت»: after our own sound the phone says the alert in Arabic (Android TextToSpeech, ar), off from the start. The 7 test alerts were stopped by him at 20:54 (they may have gone out): send again only when he says so.
- 28 Dec 21:12 UK, v1.12 also: a switch «نوّر الشاشة لما ييجي تنبيه» (his Samsung phone and tablet stay dark when an alert comes, he wants it like the iPhone). The 7 test alerts of 21:04 reached the phone, NOT the tablet: he checks the permission, the club and the battery setting there, then says «ابعت».
- 28 Dec 21:13 UK, v1.12 also (BOBOS): an alert must not sit on top of the lock-screen score («الاشعار ما يركبش فوق النتيجه بتاعت اللوك سكرين اذا ينفع»): keep the live score first and always visible, alerts under it (order, sort key, or the score card itself showing the goal for a moment).
- 28 Dec 21:18 UK, FOR TOMORROW (he leaves the settings for tomorrow): v1.12 = screen lights up + alert not over the lock-screen score + «اقرا التنبيه بصوت» in Arabic; he sets the phone speech to Arabic and tries again; still unknown whether the TABLET got the second test (21:14); then the full review and the app code to kora247-private. Done tonight: alert texts have no × and no dash (his phone read «multiply»).
- 29 Dec 00:08 Cairo (BACKUP): METRICOOL MONTH LIMIT REACHED (20 of 20 posts): the evening reel of 28 Dec was refused on TikTok ("You have reached your Metricool account limit"). No TikTok through Metricool until the count starts again (the page counts per month); the video was sent to BOBOS in the backup chat to post by hand. Do not try again before the planner shows a new count.
- 28 Dec 22:35 UK: BOBOS chose glass icon number 4 (red) of his 18: it is the APP ICON from v1.12 on (branch app: ic_bg.png + ic_fg.png, committed). No ring on it: phones cut the edge in their own shape. The site shortcut icon (icon-192/512) is still the old one: change only if he says so.
- 28 Dec 22:45 UK (BOBOS): the same red icon is now the site shortcut icon and the browser tab icon (app.py _icon, gen/icon-ground.png + logo-tight.png, ?v=4). Tab icon has round corners, the others are full squares.
- 29 Dec (BOBOS: «حالة الجو والساعه والمدينه محتاجين ينضافوا»): the app's header has a line city | clock | weather under the logo on every screen (app.js sky(), #wt; ipwho.is + BigDataCloud + Open-Meteo like the site; clock exactly in the middle). It comes with the screens, so version 11 gets it too.
  v1.12 native part: Loud.java (wake = lights the screen, on from the start; say = reads the alert in Arabic after our sound, off from the start; test = an alert 8 s later), switches at the end of «إشعاراتي» + a line saying whether the phone is signed up with Google (bridge opt/set/test/signed). Lock-screen score: channel live2 (high, silent, never pops up), posted again after every alert so that it stands above it.
- 29 Dec 10:00 UK: kora247-v1.12.apk sent. Checked on the emulator: test alert lights the screen, Arabic voice speaks, score cards stand above the alert, icon 4, weather line. Next: his try on phone and tablet, then the full review and the app code to kora247-private.
- 29 Dec 10:30 UK: BOBOS saw the Marmoush story without its picture in the app; the picture was fine on the site. App: a picture that fails is asked for again 3 times (app.js, img error listener).
- 29 Dec 10:45 UK: REAL cause of the white Marmoush picture: app.css painted every picture whose address holds «tottenham» white in the dark looks (meant for the crest only). Now only clubs/tottenham. LESSON: a colour rule on img[src*=..] must name the folder. Test a screen in the look BOBOS uses (blue), not only white. The lists now use small pictures m/p/*.webp (newest 80).
- 29 Dec 10:50 UK (BOBOS): the voice says «كورة توينتي فور سفن. هدف. الأهلي واحد، الاتحاد صفر» (v1.12 said «الاتحا، الدقيقة 0»: the letter د before a number was read as the minute). From v1.13 the words come with the alert (push_app.py voice(), field v): change them there, no new app. Google voice first when the phone has it.
- 29 Dec 11:00 UK: kora247-v1.13.apk sent (voice). His phone: v1.12 lights the screen and speaks Arabic. Tablet still not reported.
- 29 Dec 10:56 UK, v1.14 TO DO (BOBOS asked for a man or a woman voice, chosen by the user): under «اقرا التنبيه بصوت» a choice of the Arabic voices of the phone (TextToSpeech.getVoices, ar; Google has several, Android does not say which is a man: log the names, he listens and tells us, then label them راجل / ست). Each choice says a sample. Phones with one voice only: hide the choice. Collect with what he finds in 1.13 and the full review.
  The voices are called «رنيم» (woman) and «باسل» (man), his last word on the names (29 Dec). Google has 4 Arabic voices, each as -network (better, needs internet) and -local: women ar-xa-x-arc and ar-xa-x-arz, men ar-xa-x-ard and ar-xa-x-are (told apart by pitch). Samples sent: رنيم 1 = arc, رنيم 2 = arz, باسل 1 = ard, باسل 2 = are; wait for his choice. Samples are made by a commit named «voices: ...» on branch app (VoiceList).
- 29 Dec 11:15 UK (BOBOS): رنيم = ar-xa-x-arc (from the start), باسل = ar-xa-x-ard; two buttons under «اقرا التنبيه بصوت» (v1.14, bridge voice()). The brand is written «كورا» for the voice (كورة is read «كورت»).
- 29 Dec: APK v1.14 sent (all of 1.13 + the two voices, tested on the emulator). He had not installed 1.13. Next = 1.15.
- 29 Dec 11:40 UK (BOBOS): 1.14 works on his side. The voice read «لك» as «لكِ» → intro is now «أنا رنيم، وهقرا التنبيهات من كورا…» (in 1.15). RULE: nothing the voice says may address a man or a woman (no لك / عندك / فريقك without need).
- 29 Dec 11:45 UK: what the two voices say when chosen now comes from gen/appweb/app.js (APP.intro, needs 1.15 once); after that a word changes with a publish, no new APK. WHAT NEEDS A NEW APK: only Java (sounds, widget, lock card, permissions). Say this clearly to BOBOS before promising «no new version».
- 29 Dec 12:05 UK: comic post «آخر نداء لطيارة الدوحة» (BOBOS order, picture by him, tools/posts/doha-last-call) on the 3 pages (not Really ?). No EFA colour logo in our files: cut from the letterhead he sent.
- 29 Dec 12:00 UK: BOBOS then sent HIS OWN finished picture (crests beside the heads, faces open; only swap the Really logo for ours): posted on the 3 pages (tools/posts/doha-plane). The first version is still up: MAIN 1467601473107029_122114753925571894, 1533671636883651_1766540645045221, 110776003991053_1743947637343151; Facebook only offers PERMANENT delete, asked him. Meme style he wants = that picture.
- 29 Dec 12:10 UK (BOBOS, annoyed): «انا باعتلك البوست جاهز تحط اللوجوهات فقط بتجود وتلعب فيه ليه». RULE: a picture HE sends is finished: add ONLY what he asked (logos, watermark, his words). Never re-order, crop, add bars or cover faces. First Doha version deleted from the 3 pages at his order (tools/page_delete.py; page_post.yml delete=yes); doha-plane stays.
- 29 Dec 12:12 UK: doha-plane as STORY on the 3 pages + Instagram (new: page_post.yml story=yes, tools/page_story.py) + his profile (Chrome). NAMES: the 3 API pages are Kora247.Online, Kora247 Online (26K) and Kora247Online (was فرحة); Really ? is NOT one of them. I told BOBOS wrongly that Really ? had the post; corrected, asked him.
- 29 Dec 12:35 UK (BOBOS: «هنعمل تبويب في الويب والتطبيق نسميه ميمز الكوره»): memes.html + memes/<id>.html (gen/memes.py) and the app screen «ميمز الكورة» (S.memes, first line of «اكتشف»). NEW MEME = his finished picture untouched in gen/memes/<id>.jpg + one line at the TOP of MEMES in memes.py + its title in i18n_en.py, then publish: site and app get it, no new APK. Only pictures he sends for it. Each has like/dislike (id meme-<id>) and share. Buttons: memes_btn.py (on his empty buttons); wide screens: «مباريات اليوم» is now ONE cell (live1-*.webp) so home stays a full 5x3; phones: memes is a full row above it.
- 29 Dec 12:45 UK (BOBOS): the football memes of Really ? (25-28 Dec) are in the memes tab with our logo. His empty templates: his Mac, Downloads, folder and .rar «150 تمبلتس من صفحة sarcasmoon من تجميع comics templates» (141 empty + 86 examples); memes_make.py writes on them.
- 29 Dec 13:45 UK: THE LIVE JOB HAD CRASHED at every poll from 01:47 to 15:42 Cairo (missing `import time` in tools/fetch_live.py, my edit of 28 Dec): no Facebook news, no news alerts, no score updates. Fixed; the waiting stories go out one per page every 5 minutes. qa.py now stops a publish when a tool uses an undefined name, and prints "LIVE JOB IS STOPPED" when live/data.json is older than 40 minutes: EVERY news run must look for that line and act. After ANY edit in kora247-site/tools: python3 -m pyflakes tools/*.py, then check that live/data.json "updated" moves.
