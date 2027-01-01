################################################################################
## (EXPIRED 31 Dec 23:59 Cairo, MAIN is back Fri 1 Jan) MAIN IS PAUSED — ORDER FROM BOBOS, Wed 30 Dec 2026 12:34 UK. VALID UNTIL THU 31 DEC 2026, 23:59 CAIRO. BACKUP DOES THESE TASKS !!!
MAIN is at 99% of its usage and does nothing until Fri 1 Jan 02:00 UK. BOBOS ordered: the BACKUP account takes over MAIN's scheduled tasks until the end of Thursday. After Thu 23:59 Cairo ignore this whole block: MAIN runs them again. MAIN's own copies are switched off, so nothing runs twice.
HOW: no new scheduled tasks. In your normal hourly news run (:40), after the news is published, do whatever below is due and not yet ticked in the LOG; if you were late, do it in the next run. Then tick it in the LOG, commit and push gen. Reply to BOBOS in short Egyptian Arabic, his name only "BOBOS". Never type passwords or codes; a login page = tell him in one line and stop that task. Mac Chrome only (macOS, never Windows), own new tab, close it after. If the Mac or Chrome cannot be reached, tell him once and go on with the rest.
If your usage runs short: the hourly Kora247 news comes first, then T1, T2, T3.

T1. BOBOS FM NEWS (Wed 21:41, Thu 12:41 and 21:41 Cairo). git clone -b source https://github.com/ehabnofall/bobosfm-site /home/claude/bobos-source ; read its CLAUDE.md FULLY (its OWNER RULE blocks win) ; bash /home/claude/bobos-source/restore.sh . Push refused = add_repo ehabnofall/bobosfm-site with push, once.
  * Up to 2 web searches: confirmed ART/MUSIC news of the last 12-24 h about Egyptian singers and Arab stars big in Egypt. NO sports, rumours, gossip, private matters or unconfirmed deaths. Skip what is already in /root/lyrics-inbox/news/ar/ . Nothing good = stop quietly.
  * About 3 stories, each AR + EN with the same name /root/lyrics-inbox/news/{ar,en}/news-YYYY-MM-DD-<topic>.txt (copy the header format of the newest file there). Body = one flowing article: no headings, no bullets, no sources section; truthful catchy title with the artist's name first; own words; the one internal link (../songs-radio.html, ../shaabi-radio.html or ../music-radio.html) in the last sentence. «شعبي», never «فلاحي/ريفي/بلدي». No press photos; no owner cover for the artist = generic art-* cover, and tell BOBOS which picture is missing.
  * Build and deploy: cd /root/bobos-scripts && python3 build.py && python3 build_en.py && python3 build_lyrics.py ; cd /root/bobosfm-main && git pull origin main && cp -a /root/site/. ./ && git add -A, commit with the author set in that repo's CLAUDE.md, push main. Back up new news files and covers to its source branch.
  * Make scenario 8452816 once per new item (phone push). No Make connection on your account = skip it and tell him. Never use Make for Facebook.
T2. BOBOS FM ON FACEBOOK + GOOGLE (Wed 22:15, Thu 13:15 and 22:15 Cairo, after T1).
  * Today's items from https://bobosfm.online/articles/news.html . Skip those already in https://business.facebook.com/latest/posts/published_posts/?asset_id=1371693202691638 .
  * Photo post ONLY on BOBOS FM (asset 1371693202691638) and BOBOS Official (1338162196044790): https://business.facebook.com/latest/composer/?asset_id=<ID> , check "Post to" is the right page; caption = title, new line «التفاصيل كاملة 👇», new line the link, empty line, #BOBOS #BOBOSFM . Picture and method: "FB COMPOSER" note in the bobosfm CLAUDE.md. Look at picture + text before Publish. NEVER on any Kora247 page, 110776003991053 or Really ?.
  * Search Console, property sc-domain:bobosfm.online : request indexing for up to 10 URLs (today's news first, then sitemap pages); skip "URL is on Google"; stop at "Quota Exceeded". Tell BOBOS in one message what was posted and the indexed count.
T3. YOUTUBE SHORTS COVERS (Wed 17:15, Thu 00:15, 12:15 and 17:15 Cairo).
  * https://studio.youtube.com/channel/UCsv1RhnAf-cs-GUhIXGAWvQ/videos/short , newest 6. For each Short of the last 24 h without our red cover: from kora247-site run python3 tools/reel/cover.py <morning|noon|evening|matchday> <YYYY-MM-DD> <out.jpg> ; open https://studio.youtube.com/video/<ID>/edit , put the jpg in the hidden thumbnail file input, Save, check "Changes saved". Titles: «أخبار الصباح» morning, «أخبار الظهيرة» noon, «حصيلة اليوم» evening, a match title = matchday. Nothing missing = say nothing.
T4. YEAR REVIEW «حصاد 2026» (planned Thu 31 Dec 13:00 Cairo). NOT APPROVED YET: BOBOS never gave his final OK. In your first run on Thursday (or tonight) ask him. NO clear yes = DO NOT PUBLISH.
  * Files: private repo ehabnofall/kora247-private (add_repo), folder year-2026 : review-bobos.mp4, short.mp4, voy/*.wav . Sources here: weekly/year-2026.py, voice-year-2026.py, voice-year-2026-map.json.
  * Before asking, check it is still right: the video says after 12 rounds Pyramids 34, Ahly 27, Zamalek 26, and his voice says 7 points between Pyramids and Ahly; Ronaldo 992 goals, 8 left. Compare with live/tables.json after the 27-28 Dec matches. If anything changed tell him exactly what; he decides (new recording of that line, or leave it because it is dated).
  * After his yes: prepare the weekly files on branch reels as in HANDOVER (weekly video), ONE commit without deleting anything, dispatch weekly.yml ONCE. The Short stays without his voice; the full link in the comments.
T5. WEEKLY VIDEO «حصيلة الأسبوع» (Thu 31 Dec 22:30 Cairo, with his voice). If T4 goes out it REPLACES this one: do only one of them, and ask him in the same message as T4 which he wants.
  * If he wants it: write weekly/week-2026-12-31.py and voice-2026-12-31.py from the site's stories of 25-31 Dec (Pyramids-Zamalek, Ittihad-Ahly, Thursday's Egypt Cup Zamalek-ENPPI); send him the text in Arabic only, in parts, in the afternoon; leave room for tonight's result, recorded after the whistle. No recording from him = no video. Then voice.py, make_week.py, social.py, look at the frames, one commit on reels, weekly.yml once, archive.py. Method in HANDOVER.
T6. PRIVATE MAIL CHECK (Thu 11:23 Cairo, once): TASKS-BACKUP.md in ehabnofall/kora247-private. Never write its contents here (this repo is public).
- 1 Jan 2027 09:10 UK (BOBOS): NO MORE MESSENGER MESSAGES to friends about the app test: people feared his account was hacked. Only read replies, and tell BOBOS; he answers. His app post was shared again on his own profile at 09:09 UK on his order (do NOT post it again). Target 20 testers, 10 so far.
- 30 Dec 19:40 UK: Google Play testers: 26 friends invited on Messenger (BOBOS chose them). List and state ONLY in the private repo kora247-private, main, testers.md. Every run: look at the replies in Mac Chrome (only these chats), ask once to check the e-mail, update testers.md, tell BOBOS the count.
NOT for you, leave for MAIN: the Android app and Google Play, any look change, and all rules above and in HANDOVER stay in force (no sources, QA gate, Really ? rule).
LOG (tick here: task, time, result):
- 1 Jan 2027 09:25 UK, MAIN checked on the pages after BACKUP stopped (usage limit until Sun 3 Jan 00:00): T5 weekly video is COMPLETE: YouTube Ip7avTTCa04, Short xsUASkgXobo (red cover, related video, comment), pages + Instagram, his profile, story pieces on the pages, Instagram, profile and Really ?, site page. NOT done Thu night: news runs 21:40-23:40, BOBOS FM news 21:41 + Facebook/Google 22:15, Kora247 indexing. Until Sun 3 Jan MAIN does BACKUP's daily work too: reel stories (profile, Kora247.Online, Really ?, Kora247Online) and the evening reel + caption for TikTok in the chat.
- 31 Dec 20:35 Cairo: T4 DONE. Year review posted 20:00: YouTube b7Fu3-A7cpw, Short yPCrvxUrv5I (red cover, related video, pinned comment with the link), 3 Facebook pages (29133173699694607 / 4327130857580212 / 1489258813420022), Instagram reel, shared on his profile, site videos/2026-12-31-hasad-2026. Stories in 16 pieces of 30 s: all on his profile and Really ?; rest (pages 9-16, Instagram 8-16) by hand in Business Suite 20:42, all complete.
- 31 Dec 17:55 Cairo: T4 files + captions ready on branch year, sha d8fb19fb684bccbf2418c8aa40a292aeeec18aed; only the 20:00 dispatch is left.
- 31 Dec 19:20 Cairo: T5 weekly video READY (7:00, BOBOS's voice), branch week, sha 4579e82ae1945fd4d6b281f3dd4da0b5e0e504ea; dispatch weekly.yml (youtube,facebook,instagram,short; NOT stories) only after the evening reel (~23:50), then the hand steps as for T4. Stories = pieces hand/week-01..NN in Business Suite by hand (3 pages + Instagram, 10 per post) and facebook.com for his profile and Really ?; share the video on his profile; Short: cover, related video, pinned link.
- 31 Dec 17:17 Cairo: T3 noon Short (s5EV55_Hvt0) had no red cover, uploaded by hand. Noon stories on profile, Kora247.Online, Really ? done.
- 31 Dec 13:40 run: T2 done: 3 news posted on BOBOS FM + BOBOS Official (published). Google bobosfm: tamer-ashour requested, then Quota Exceeded; ahmed-saad and fadl-shaker + the lyrics list wait for the next quota.
- 31 Dec 06:47 UK T3 done: evening Short of 30 Dec (IrW-_vd_ef4) had no red cover, uploaded by hand in Studio.
- 31 Dec 09:55 UK T6 done (reported to BOBOS in chat).
- 31 Dec 10:50 UK T1 done: Tamer Ashour + Haifa, Ahmed Saad, Fadl Shaker with his son (AR+EN). Make not run. T3 done: covers of the morning Short and the match-day Short uploaded by hand.
- 30 Dec 19:58 UK T1 done: Elissa, Wael Jassar, Essam Karika (AR+EN); Tamer Hosny story of noon corrected on the site (31 Dec is Kayan City, not the New Capital). T2: all three posted on BOBOS FM + BOBOS Official. NOTE Make 8452816 sends the OLDEST unsent item of the feed, about 5-6 items behind (tonight: three stories of 29 Dec), and the site takes up to 5 minutes to show a push: run Make only after the page is live.
- 30 Dec 13:06 UK, BOBOS in chat (WINS over T4/T5 above): BOTH videos go out Thu 31 Dec. Year review T4 at 20:00; weekly T5 AFTER the evening reel (~23:46 Cairo), so late news can go in. Year review: only lines that changed are re-recorded (none so far; slides already updated to 13 rounds: 37/30/26; Ronaldo to be checked again before posting). Weekly text weekly/voice-2026-12-31.py sent to him; part 9 (Egypt Cup) follows after Thursday's matches.
- 30 Dec 15:47 UK T3 done: noon Short ODfR93Q1ha8 had lost the red cover (log said "thumbnail set"), uploaded by hand in Studio. Check the evening one too.
- 30 Dec 13:46 UK BOBOS: TIKTOK: send him the evening reel file + caption in the chat every night, HE posts it himself. No Metricool.
- 30 Dec 13:05 UK BACKUP: BOBOS confirmed in chat; Mac Chrome connected and tested (Studio, Business Suite, Search Console open); bobosfm repos restored, push OK; Make connector CONNECTED 13:22 UK (scenario 8452816 active, on-demand: run once per new BOBOS FM item).
################################################################################
################################################################################
## !!! NO SOURCES — EVER (BOBOS 21 Dec 2026: «عدم ذكر اي مصادر نهائيا») !!!

## COVERS (22 Dec, BOBOS)
Every reel carries our cover everywhere, automatically: Facebook and Instagram by the workflow; YouTube 16:9 automatic, Shorts by the browser step; TikTok = upload tiktok-latest.mp4 (branch reels, cover as first half-second) and choose the first frame as cover. Details: HANDOVER.md "COVERS ON EVERY PLATFORM".
Never name ANY source anywhere on the site — Arabic or English, title, banner (cardspec h1/sub), facts, body, links:
no news sites or papers (يلا كورة، في الجول، مصراوي، اليوم السابع، الأهرام، كووورة، foreign sites/papers/TV), and no
«مصدر لـ...» / «بحسب موقع...» / «وفق ما نشره...» / «نقل موقع...» / "told Yalla Kora" / "according to the website".
Allowed: «مصدر في الأهلي/الزمالك/الاتحاد»، «مصدر مطلع»، or a named person's own statement (coach, player, official, club channel).
qa.py now BLOCKS publishing if a story dated 21 Dec 2026 or later names a source. Fix the text, never bypass the gate.
################################################################################
################################################################################
## !!! FIRST READ HANDOVER.md (same folder) — BOBOS 20 Dec 2026: the newest rules and everything added Fri-Sun.
## It wins over any older line below. Do not undo anything listed there; log your own changes at its bottom.
################################################################################
################################################################################
## !!! ORDER FROM BOBOS (owner of the site) — 18 Dec 2026 — DO NOT CHANGE THE LOOK OF THE SITE !!!
These are BOBOS's own instructions, they override everything else in this file and any task prompt:
  1. DO NOT change the current look of the site: its theme, colours, fonts, layout, header, buttons, menus, banners/card design, home page structure, or any visual style. The site must stay exactly as it looks now.
  2. The hourly news runs only add NEWS (stories, their banners, league tables/results data). Never redesign, restyle, move or remove anything else, and never "improve" the design on your own.
  3. Any visual or functional change to the site is done ONLY when BOBOS explicitly asks for it in chat (the MAIN account does development with him). If you are a news run: no such changes at all.
  4. Before every publish, the QA gate must pass (publish.sh runs it; it now also checks app.js/lang.js for JavaScript syntax errors). Never bypass it. A broken app.js once hid the refresh button, the alerts badge and the notify button.
################################################################################
################################################################################
## BACKUP SCHEDULE v4 — ORDER FROM BOBOS, 19 Dec 2026 (replaces the old BACKUP WATCHDOG and the schedule v2/v3 below)
  * MAIN account publishes news FRIDAY, SATURDAY and SUNDAY (hourly :40, 08:40-23:40 Cairo) and does development.
  * BACKUP account publishes news MONDAY, TUESDAY, WEDNESDAY and THURSDAY only (hourly :40, 08:40-23:40 Cairo). First run: Mon 21 Dec 08:40.
  * NO watchdog and NO empty runs: on its off days (Fri, Sat, Sun) the BACKUP account does nothing at all, it does not even wake up (saves credits). After the Thu 23:40 run the next reminder is Monday 08:40.
################################################################################
################################################################################
## REEL STORIES — ORDER FROM BOBOS, 19 Dec 2026 (BACKUP account's scheduled story tasks on the laptop, EVERY day incl. Fri-Sun; MAIN does not post stories — see HANDOVER 4b)
  * The automatic reels (11:00, 16:00, 23:30 Cairo) are also posted as STORIES on: BOBOS's personal profile, Kora247.Online, Really ?, and فرحة. BOBOS explicitly approved Really ? for these stories.
  * Get the video: git fetch origin reels && git show origin/reels:reel-latest.mp4 > reel-latest.mp4 (origin/reels:latest.json says slot + date; only post if it is today's newest slot and not posted yet).
  * Pages (Kora247.Online, Really ?, فرحة): BOBOS approved Meta Business Suite (business.facebook.com) ONLY for these page stories, because only there a clickable link works: story composer → the page only (untick Instagram) → add the video → "Add link" https://kora247.online → Share. (See the old Business Suite method under DAILY LOGO STORIES.)
  * Personal profile: facebook.com/stories/create → upload the video → Share to Story (no link possible on desktop).
  * Everything else on Facebook stays facebook.com only. Never type passwords or codes.
################################################################################
################################################################################
## WEEKLY PUBLISHING SCHEDULE — ORDER FROM BOBOS, 18 Dec 2026 17:10 UK (v2, overrides RULE 1 below and any older schedule; times = Cairo)
  Based on the real usage meters: MAIN weekly usage resets FRIDAY 04:00 Cairo; BACKUP weekly usage resets SUNDAY 02:00 Cairo. Hourly news costs about 13-15% of a week per day.
  * MAIN account: publishes news FRIDAY and SATURDAY (Fri 04:00 - Sat 23:59), hourly at :40, 08:40-23:40. It also does all development work with BOBOS (that needs the rest of its week).
  * BACKUP account: publishes news SUNDAY to THURSDAY (Sun 00:00 - Fri 04:00), hourly at :40, 08:40-23:40, i.e. cron CRON_TZ=Africa/Cairo 40 8-23 * * 0-4. Outside its days it does nothing at all.
  * This week: MAIN publishes Fri 18 + Sat 19 Dec; BACKUP starts Sun 20 Dec 08:40.
  * Before EVERY publish (both accounts): git pull --rebase on both repos, read the latest commits and news.json, and never publish a story that is already on the site (including ones from the other account).
  * Research must never wait for approvals: see "NO-APPROVAL RESEARCH" under RESEARCH SOURCES.
################################################################################
################################################################################
## INSTRUCTIONS FROM BOBOS (owner) — 17 Dec 2026 22:40 Cairo — READ THIS FIRST, IT OVERRIDES YOUR TASK PROMPT
BOBOS is travelling (laptop OFF until Fri 18 Dec ~18:00 Cairo). His MAIN Claude account (the one that normally runs the hourly news task "Kora247 hourly news (laptop)", and the one you may be) hit its weekly usage limit, so a SECOND, BACKUP Claude account has been publishing the news hourly (task "Kora247 hourly news", about 08:40-23:40 Cairo) since Tue 15/Wed 16 Dec. The two accounts do not know about each other, which causes DUPLICATE stories.

RULE 1 - WHO PUBLISHES WHEN (UK / Manchester time = Cairo time minus 2 hours):
  * The BACKUP account is the only one allowed to publish until FRIDAY 18 DEC 2026, 16:00 UK time (= 18:00 Cairo). Its last publish is the run at or before that time.
  * If you are the MAIN account (or any run that is not the backup's hourly task) and the time now is BEFORE Fri 18 Dec 2026 16:00 UK time (18:00 Cairo): DO NOTHING. Do not research, publish, push, post on Facebook, or change files. Reply with one line: "Waiting until 16:00 UK time on 18 Dec per BOBOS instructions." and stop. Check the real time with a tool, do not guess it.
  * After 16:00 UK on Fri 18 Dec the MAIN account takes over again as normal. The BACKUP account then stops publishing and WAITS for new instructions from BOBOS (he will give them when he is home). The backup account does nothing after that time, and its hourly task will be disabled.
  * Before you publish anything, ALWAYS: git pull --rebase on both repos and read the last commits/news.json; if the same story (same club/topic/match) was already published in the last hours by anyone, do NOT publish it again, and do not overwrite someone else's commit.

RULE 2 - WHAT CHANGED ON THE SITE (done by the backup account while the main one was stopped). Everything below is already live and is the way things work now:
  1. NEWS PUSH NOTIFICATIONS ARE AUTOMATIC: tools/push_news.py runs inside the live GitHub Actions job and sends one OneSignal push per new story ~4 minutes after publishing. FACEBOOK POSTS FOR NEW STORIES ARE AUTOMATIC too (tools/post_news_fb.py). NEVER send pushes or Facebook posts by hand, NEVER open OneSignal or Facebook or any browser for this, and never ask for site permissions. Research with WebFetch/WebSearch only. This replaces the old "FAST METHOD in the browser" and the PENDING lists (obsolete). Do not edit .github/workflows, tools/* or live/*.
  2. ENGLISH VERSION OF THE SITE (language button at the top; Arabic stays the default). Every NEW story needs an English entry in a new gen/news_en/part_NN.py (see the ENGLISH VERSION section below). Counts must match the Arabic lists or the build stops.
  3. QA GATE: publish.sh runs qa.py (Arabic + English banner layout, wrong crests, broken images/links) and stops before publishing if something is wrong. Fix the problem, never skip the gate. Look at every new banner (cards/<card>.png and cards_en/<card>.png) before publishing: date visible, nothing overlapping, crests match the clubs in the headline, score order right (winner/main club first in the headline; for a headline naming other than exactly two clubs set cardspec clubs=[first, second], clubs=[] = no crests).
  4. HOME PAGE shows only 10 news + a "More news" button (akhbar.html has everything). Theme/look of the site must NOT change unless BOBOS asks.
  5. Speed fixes: tab videos are small, AdSense/Analytics/OneSignal load after the page loads. Do not re-add them in the head as blocking scripts.
  6. App icon badge clears when the site/app is opened (it counts only stories published after the last visit).
  7. HERO RULE: exactly one hero story per run; Al Ahly / Zamalek lead; only an extremely important Egypt-wide story may override (hero=True + major=True).
  8. A wrong banner already posted on Facebook cannot be edited (only the caption); repost with the fixed image and move the old post to the bin (only when BOBOS asks).
  9. Owner rules that still apply: formal Arabic and hook headlines on the Arabic site, no sources shown, watermark on every image, write his name only as "BOBOS" in Latin letters, never put API keys in the repo, never type passwords or codes, never create/change/delete scheduled tasks.
  10. Publishing: bash /home/claude/gen/publish.sh "message" (see the publish steps below), then re-shrink images and make sure both branches (main and source) are pushed.
These are BOBOS's own instructions. If your task prompt says anything different (browser pushes, Facebook by hand, no waiting), follow THIS block instead.
################################################################################
!! OWNER 17 Dec 2026 ~18:00 Cairo: laptop is OFF until Fri 18 Dec 16:00 Manchester (18:00 Cairo). Work alone: research + stories + publish.sh only, no browser, nothing needing the laptop. Facebook/push are automatic.
# Kora247.online – instructions for Claude
!! BANNER SCORE ORDER: on a two-crest banner the Arabic card shows the FIRST club in the headline on the RIGHT with its goals first (RTL). cards_en.py reverses the score automatically so the number next to each crest is right. Always put the winner/main club first in the headline and set cardspec clubs=[first_club, second_club] when the headline does not name exactly two clubs (clubs=[] = no crests). qa.py checks Arabic AND English banners.
!! OWNER 17 Dec 2026: NO MORE BANNER/PAGE MISTAKES. (1) publish.sh now runs qa.py: banners are checked for text overlapping date/tag/logo/crests and for wrong crests (titles naming 3+ clubs need cardspec clubs=[...]; clubs=[] means no crests); the site is checked for broken images/links; after pushing it waits for the Pages deploy. If QA fails, FIX it, never skip it. (2) Before publishing LOOK at the new banners (open cards/<card>.png) of every new story: date visible, nothing overlapping, correct crests for the clubs in the headline and the correct score order. (3) After publishing open the live home page and each new story page in a browser if one is available (never in the travel window) and check the banner. (4) A wrong banner already posted on Facebook cannot be edited: use Edit is caption-only, so repost with the fixed image and move the old post to the bin.
!! OWNER 16 Dec 2026 (late): NEWS PUSHES ARE NOW AUTOMATIC. tools/push_news.py (inside the live GitHub Actions job) sends one OneSignal push per new story (headline + link + banner) about 4 minutes after it is published. Do NOT send news pushes by hand and do NOT open any browser or OneSignal page. Facebook posts are automatic too. A run only researches, writes stories and runs publish.sh. The PENDING lists below are obsolete.

Owner: BOBOS (Egyptian singer/composer). Always reply to him in **Egyptian Arabic**. Write his name only as "BOBOS" in Latin letters; never write his real name anywhere. Every story and article ends with the byline «بقلم : BOBOS» (BYLINE in build.py).

## The site
- Egyptian football news site **https://kora247.online**, hosted on GitHub Pages from repo `ehabnofall/kora247-site`.
  - branch `main` = the published static site (push = live in ~1 minute).
  - branch `source` = this folder: the generator (`build.py`, `sections.py`, `legal.py`, `cards.py`, data files).
- Setup in a new session:
  ```
  git clone https://github.com/ehabnofall/kora247-site /home/claude/kora247-site          # main
  git clone -b source https://github.com/ehabnofall/kora247-site /home/claude/gen         # source
  cd /tmp && npm pack @fontsource/cairo >/dev/null 2>&1 || true   # fonts are already in main/assets/fonts
  ```
  Paths must be exactly `/home/claude/kora247-site` and `/home/claude/gen`.
- Publish: `bash /home/claude/gen/publish.sh "commit message"` (makes the images, builds every page, pushes main and source).

## !! OWNER TRAVEL (told 13 Dec 2026) — laptop OFF
Owner flies back to Manchester: laptop closed from Thu 17 Dec 19:00 Cairo until he is home ~Fri 18 Dec 16:00 UK time (= 18:00 Cairo). In that window Chrome (Facebook, OneSignal, Search Console, Analytics) is NOT available. Do what works without the laptop: research, write stories, publish to the site (publish.sh from the cloud). Do NOT fail or retry Chrome steps: list every story that still needs a Facebook post + push under "PENDING AFTER TRAVEL" below, and when the laptop is back (first run after he's home) post them to Kora247.Online and push them (newest/most important first; old minor items can be skipped for push), then clear the list and tell him in one line.
!! OWNER UPDATE 16 Dec 2026 (evening): home internet in Cairo is down, so Chrome/OneSignal cannot be reached. From now until the owner is back home in Manchester (Fri 18 Dec, he will say so): NO browser steps at all (no OneSignal pushes, no Chrome, no built-in browser, no site-permission prompts). Only research + publish.sh from the cloud, and add every new story id to PENDING AFTER TRAVEL below. Facebook is automatic anyway. When he is back: first run pushes the pending ones (newest/most important first, max 3 per run, old minor ones skipped), then clears the list.
PENDING AFTER TRAVEL (push only): zamalek-moatamed-close-league-file, ahly-afsha-renewal-talks, zamalek-keeps-fotouh-dabbagh-banza (16 Dec 16:45)
CARRY-OVER from 14 Dec follow-up (web fetch approvals went unanswered at 22:10): the 15 Dec run must ALSO report Ahly v Petrol Asyut and Pyramids v NBE (round 11, 14 Dec) results, and Facebook was left on the Kora247.Online page profile (switch back to personal at the end).
PENDING FB+PUSH: (none — Mandouh + Raja posted and pushed 13 Dec 15:45)

## MANUAL NEWS PORTAL (owner 14 Dec, for when Claude's weekly usage runs out)
https://kora247.online/k247-post.html (noindex, not linked): owner types title + uploads photo + article → the page commits via GitHub API (owner's own fine-grained token, stored encrypted with his password in his browser) news/m-YYYYMMDD-HHMM.html (from assets/manual-tpl.html made by build.py), assets/news/<id>.jpg (1200x675 + logo watermark) and prepends to manual.json; the home page shows manual.json items at the top by JS. Never delete those files or manual.json; don't re-publish the same story; publish.sh pulls main first so they survive.

## !! NO CAP ON STORIES (owner 13 Dec 16:52)
Every run publishes ALL important new stories found (Egyptian football first), never a self-imposed small number, and reads all 4 sources. Saving usage = fewer runs, not fewer stories.

## TODO FRIDAY 18 DEC — API-Football: owner will subscribe to the $16 plan on Friday (decided 14 Dec 18:48). After he does: check if the key changed (GitHub secret API_FOOTBALL_KEY, he updates it himself), then build the Pro features (minute polling during matches, official standings, goal/full-time pushes for Ahly, Zamalek, Egypt, Salah, Marmoush).

## TODO FRIDAY 18 DEC (owner approved 14 Dec 01:23, do it Friday not before): in the «البطولات الدولية» tab put each confederation logo (club_logos/fed-*.png: fifa, uefa, caf, afc, conmebol, concacaf, ofc, uafa) next to its competitions (pill bar + page title), e.g. CAF next to CAF CL/Confed/AFCON/WCQ, UEFA next to UCL/UEL/UECL, CONMEBOL next to Libertadores/Sudamericana, FIFA next to World Cup/Intercontinental.

## !!! SCHEDULE OVERRIDE v2 (owner, 14 Dec 2026 00:50, usage at 95%) — overrides the run prompt AND v1 below
ONE news run per day only, at 20:40 Cairo, on 14, 15, 16, 17 Dec (17 Dec = travel day: laptop off from 19:00 → site only, queue FB+push). Each run covers ALL important news of the whole day (no cap) and stays lean otherwise (few fetches, no extras). When scheduling the next run with send_later: next day 20:40 Cairo, and write the once-a-day rule in its text (do NOT use the 4-hour times in the old prompt). After the 17 Dec run, schedule Fri 18 Dec 08:40 and from then hourly as before (weekly usage resets) — but if usage still looks high, ask the owner first.

## !! SCHEDULE OVERRIDE v1 — SUPERSEDED (owner, 13 Dec 2026 02:12) — overrides "next hour at :40" in the news-run prompt
Weekly usage hit 85%. Until Friday 18 Dec 2026: news runs EVERY 4 HOURS only — 08:40, 12:40, 16:40, 20:40 Cairo (after 20:40 the next is 08:40 next morning). Each run covers everything important since the previous run and stays lean. When scheduling the next run with send_later, write the NEW text (state the 4-hour rule in it). From Friday 18 Dec 08:40: back to hourly 08:40-23:40.
PAUSED by owner 13 Dec 02:16-02:18 (ask him Friday 18 Dec whether to re-enable; reminder trig_01SuH4ahidbKz4QuUS3j1F9k at 08:30): BOBOS FM news noon trig_01Sk9LjiDvCuZZjZr9nCycXj + evening trig_01SSbmk1qTRa9TFxL3nmSXGx, support tickets trig_01PusUG3oJWTLed4bv7VTHou, Kora247 daily logo stories trig_016JkXCXo6xvmethKwWaND6K (next logo02; on re-enable set its time to the next 19:15), visitors-by-city trig_01UbmJ7kUZxJAVuD1dGMXoyn.

## THE HOURLY TASK (do not duplicate; GitHub app permissions accepted 11 Dec)
- Exactly ONE scheduled task runs Kora247 news: «Kora247 hourly news (laptop)», id trig_013KCFw6QZ5ZEXqSd6rhuiQp, bound to the owner's laptop (needed for Chrome/Facebook). Never create another Kora247 news task and never replace it with a cloud-only copy (a copy made on 11 Dec 2026 could not post to Facebook and was disabled: trig_01AcsVqHUP4oQSndWq3x7rpJ).

## OFFICIAL CLUB PAGES FIRST (BOBOS, 27 Dec 2026: «كتير مرات بيبقى السبق عندهم»)
- EVERY news run, before the web search: open the three clubs' official Facebook pages in Chrome (Mac), own new tab, read the posts of the last 2-3 hours, close the tab:
  Al Ahly https://www.facebook.com/AlAhly · Zamalek https://www.facebook.com/ZSCOfficial (NOT /ZamalekSC, that is a private person) · Pyramids https://www.facebook.com/PyramidsFC (check the blue tick; correct the address here if one moved).
- Statements, squads, line-ups, injuries, signings and court cases often appear there first. Statement text is usually inside the picture: open the picture and read it. Write it in our own words, never copy or download their pictures. "The club announced in an official statement" is fine to say.
- If Chrome is not reachable: WebSearch «بيان رسمي الأهلي / الزمالك / بيراميدز» + today's date, and go on.

## RESEARCH METHOD (owner, 11 Dec 2026 — the morning runs found nothing because web search returned old pages)
- Do NOT rely on WebSearch for fresh news; it returns stale results. Start with WebFetch on these latest-news pages and read the newest headlines with their times:
  1. https://www.masrawy.com/sports  (best: newest first, with dates; open each relevant article with WebFetch for the facts)
  2. https://www.youm7.com/Section/أخبار-الرياضة/298/1
  3. https://www.filgoal.com/articles
  Then WebFetch the article pages you will use. Use WebSearch only to fill a missing detail.
- Today's fixtures/results of every league are also in https://github.com/ehabnofall/kora247-site/blob/main/live/data.json (local clone: /home/claude/kora247-site/live/data.json, refreshed hourly).
- Do not stop "quietly" during the day just because the big results are already published: follow-ups count as news (injuries, statements, referee decisions, coach changes, squad lists, previews of today's/tomorrow's matches with time and stadium, transfer news confirmed by clubs). Publish at least one solid story per run when such items exist; stop only if truly nothing new in the last hours.

## Live scores (API-Football) — status
- Free plan now (key in GitHub secret API_FOOTBALL_KEY; workflow .github/workflows/live.yml on main, hourly; data in live/data.json; page live.html built by live.py; nav link «⚽ مباريات اليوم»). Free plan has no current-season standings, so live.html shows our own TABLE_FULL — never show an "unavailable" message.
- Owner said (11 Dec 2026) he will subscribe to Pro (~$16/month) in about 3 days. Then: poll every minute during matches (e.g. a Cloudflare Worker or a faster schedule), use the official table (live.html already plays goal/whistle sounds in-page when the owner's visitors enable them; sounds in assets/sounds on main), and add instant push alerts for goals and full-time ONLY for Al Ahly, Zamalek, Egypt national team, Salah and Marmoush.

## Adding news (hourly task)
- !! LEAGUE TABLE IS AUTOMATIC (19 Dec 2026): data.py replaces TABLE_FULL with the OFFICIAL API-Football standings from kora247-site/live/data.json (egypt_table) on every build. Do not hand-edit the table; if a team name is new, add it to gen/ar_names.py. "Played" and "after round N" are computed, never typed.
- Add each new item as a dict at the END of `NEW` in `articles_new.py` (format documented at the top of that file). Unique `id` and `card`.
- Sections: `league` (الدوري المصري), `cup` (كأس مصر), `leaguecup` (كأس الرابطة/كأس عاصمة مصر), `pros` (المحترفون), `national` (المنتخبات), `world` (أفريقيا والعالم: big foreign clubs/national teams popular in Egypt).
- Update data when it changes: league table `TABLE_FULL`, latest results `TODAY`/`YESTERDAY`, `DATE_AR` in `data.py`; round fixtures `R11` in `sections.py`; cup bracket, League Cup groups, national team tables in `articles2.py`.
- `sitemap.xml` is rebuilt automatically; Google Search Console (owner's account) reads it, so new pages get indexed without extra steps.

## Phone app (PWA)
- `app.py` (run by build.py) makes manifest.webmanifest, sw.js, app.js, news.json (all story ids, newest first, used for the unread badge on the app icon), icons and the install page `app.html` (footer link «📲 حمّل التطبيق» on every page). Nothing to do by hand: every build refreshes news.json.

## Google indexing — DAILY (owner, 11 Dec 2026)
- !! BOBOS 19 Dec 2026: the BACKUP account does the daily Search Console indexing requests (max ~10/day, Ahly/Zamalek stories first). The MAIN account does not do it. Status 19 Dec: 38 pages indexed, 53 'Discovered - currently not indexed'.
- 19 Dec SEO fixes (BOBOS approved): robots.txt no longer blocks akhbar.html (it has noindex,follow so Google follows its links to every story); news-sitemap uses real first-publish times (pubtimes.json was fixed from git history, never reset it); new RSS feed https://kora247.online/feed.xml (newest 50, built by legal.py, WebSub ping in indexnow.yml). TODO for the BACKUP account: in Search Console → Sitemaps add feed.xml once.
- Every day, request indexing in Google Search Console (owner's Chrome, property https://kora247.online/) for each NEW page of that day, newest/most important first: open https://search.google.com/search-console?resource_id=https%3A%2F%2Fkora247.online%2F , type the page URL in «Inspect any URL», Enter, wait ~10 s, press «REQUEST INDEXING», wait ~40 s for «Indexing requested», Dismiss. Google allows only ~10 requests a day, so: each hourly run requests its own new story pages (max 2 per run); the 23:40 run requests any of the day's pages still missing, until the quota message appears.
- Keep the log below up to date (one line per day).
- Log: 11 Dec 2026 – requested: home, ghazl-ahly, zamalek-masry, salah-trabzon, pyramids-petrojet, results, league.html, table.html, marmoush, egypt-cup-status, real-arsenal. STILL TO REQUEST (quota hit 11 Dec 11:00): ahly-mahalla-aftermath, zamalek-amin-omar, salah-thigh-fener, petrojet-sayed-eid, zed-asyut, abuqir-smouha, africa-rank, mohtarfeen, league-cup-status, egypt-afcon-qual, barca-city, cup.html, league-cup.html, pros.html, national.html, world.html, app.html.

## Facebook link preview
- Before posting a new story to Facebook, open https://developers.facebook.com/tools/debug/?q=<story URL> in the owner's Chrome and press «Scrape Again» so the preview shows the new image and hook. Share tags (og:*) are added to every page by app.py. fb:app_id is optional; ignore that warning.

## Push notifications (OneSignal) — part of EVERY hourly run (owner, 11 Dec 2026; re-approved in chat 12 Dec 22:44: «ابعت لكل اللي ما راحش له اشعار»)
- FAST METHOD (12 Dec): navigate to .../push/new, then ONE javascript_tool call: wait for textarea[aria-label="Message input"], set values with the native value setter + input/change/blur events on: input[placeholder="Campaign Name or Internal Name"]=id, input[aria-label="Title input"]='Kora247', textarea[aria-label="Message input"]=headline, input[aria-label="Global image upload input"]=card URL, input[placeholder="http://bit.ly/abc"]=story URL; click button 'Review and Send', check the review shows the headline + URL, click 'Send Message'. URL leaves /push/new when sent.
- 12 Dec: all 26 stories of 12 Dec pushed (3 subscribers: macOS, Windows, iPhone; no Android yet).
- OneSignal app "Kora247", App ID `5d0fc148-c4e9-4061-ae34-ab470f7bdf69` (organization BOBOS, owner's Google login "BOBOS"). Site side is done in app.py (SDK v16, custom code, service worker = /sw.js which imports OneSignalSDK.sw.js; button «🔔 اشترك للإشعارات» in the header).
- After publishing and after Facebook, send ONE push per new story (at most 3 per run, most important first) from the owner's Chrome: open https://dashboard.onesignal.com/apps/5d0fc148-c4e9-4061-ae34-ab470f7bdf69/push → New message / New Push; audience: all subscribed users; title: «Kora247»; message: the hook headline; launch URL: https://kora247.online/news/<id>.html; image (if the form offers it): https://kora247.online/assets/news/<card>-2026-12-10.jpg; send now. If OneSignal asks for a login, choose «Log in with Google» → the account «BOBOS» (never type a password); if it asks for a password or code, skip push and tell the owner.
- Never put an API key in the repo (it is public).

## Owner's rules (he insisted on these)
- **Logo files**: (13 Dec: replaced by the ball-fixed version, copy in gen/logo-original-fixed.png; owner said use this from now on) the owner's clean original is assets/logo-original.png (1774x887, transparent). logo-clear.png / logo.png / logo-slot.png (ball hole at 170,161 r47 on the 600x300 canvas) are made from it — never edit the logo pixels by hand again.
- **WATERMARK ON EVERY IMAGE, NO EXCEPTIONS (owner, 11 Dec 2026)**: every image that goes on the site or Facebook — news cards, article cards, tables, owner-provided photos, anything — must carry the big faded Kora247 logo watermark (as in cards.py `.mark`) plus the visible logo. Check the image before publishing or posting.
- **MOST IMPORTANT (owner, 11 Dec 2026): every headline must be a HOOK** that makes people want to open the story — in formal Arabic, short (about 6–12 words), strongest fact first: a name people care about + the surprising/decisive detail (a late winner, a record, a first, a red card that changed the game, a number, a crisis, a comeback). Use tension, contrast or an open question that the story answers ("… فهل يطيح بالأهلي من الصدارة؟"), active verbs (يقلب، يُسقط، يُشعل، ينقذ، يحسم). It must stay TRUE: no lies, no promises the story does not deliver, no fake "عاجل", no ALL-hype with no fact. Avoid flat titles like "نتيجة مباراة X وY". The card image h1 and the Facebook post's first line use the same hook.
- **HERO STORY (owner, 15 Dec 2026): every run picks the single MOST IMPORTANT story of the run and makes it the big top story (hero=True, big card) — Ahly/Zamalek stories lead by default** (club="ahly"|"zamalek"). Only an EXTREMELY important story for the whole Egyptian public (national team result/decision, Salah, a national event) may lead instead: set hero=True AND major=True on it (sections.py hero_ok). Normal Pyramids/other news never lead. Exactly one hero per run; the newest hero wins.
- **Top story on the home page = Al Ahly or Zamalek** (owner, 11 Dec 2026; exception above). Never put Pyramids or any other club as the big story; their news go in the strip below. Mark Ahly/Zamalek stories with club="ahly"/"zamalek" and give hero=True to the most important one. sections.py enforces this.
- **Club logos**: use only logo files the owner provides (keep them in `assets/clubs/<club>.png` on main); never download logos from the web.
- **Formal Arabic (فصحى)** like professional news sites. No colloquial Egyptian in articles or images.
- **Every news item has its own page**; no other articles open under it.
- Match reports must be **detailed**: scorers with minutes and assists, how goals were scored, cards (yellow/red) with minutes, injuries, VAR decisions, saves, missed chances, substitutions, lineups when available, possession/stats when a source publishes them. Never invent a number; leave out what you cannot verify.
- **Do not show sources** on the site, and **no "ليه الخبر ده مهم؟ / why it matters"** box.
- Images: branded cards made by `cards.py` (logo + watermark + kora247.online). Player photos ARE allowed when BOBOS (the owner) supplies them (owner decision, 18 Dec 2026; use the card `photo=` option); do not download photos or logos from the web yourself.
- Write scores in prose with words or "team N، team N" to avoid right-to-left mix-ups.
- Ask the owner before changing the look of the site. Never type passwords or verification codes; if a site asks for a login, stop and tell him.
- Facebook page "Kora247.Online": news may be posted without asking (daily news exception), but never post on the page "Really ?".
- Commit author: `Kora247 <noreply@kora247.online>`.


## !! WEBFETCH CACHE TRAP (found 11 Dec 22:00)
WebFetch of https://www.masrawy.com/sports returns a STALE stored copy from November. ALWAYS add a cache-busting query, e.g. https://www.masrawy.com/sports?d=YYYYMMDD-HHMM (current Cairo time). Check that article URLs contain today's date (/details/YYYY/MM/DD/). Same trick for youm7/filgoal. This was why hourly runs published nothing.


## CLUB LOGOS (from the owner, 11 Dec 2026) — the ONLY club logos allowed
club_logos/<slug>.png on the source branch = official crests of the 20 Premier League 2026-27 clubs, from the owner's FootyLogos zip (transparent PNG, max 600px): ahly, zamalek, pyramids, zed, masry, ceramica, modern-sport, nbe, petrojet, smouha, enppi, haras-elhodoud, ismaily, ittihad, ghazl-mahalla, gouna, talaea-elgaish, wadi-degla, pharco, mokawloon. Owner said NO credit line on the site.
club_logos/ai-old/ = older AI-made versions the owner sent first (do not use when an official one exists). NOW SHOWN EVERYWHERE (owner 13 Dec 16:50: «في كل مكان وفي بانر الخبر يكون كبير واضح» — the big crest is what grabs attention): clubs.py (Arabic name→slug, tl() helper, clubs_in(title)); news cards get a BIG crest (330px, two crests 250px for two clubs) from story club field + club names in the title; also league table, results/fixtures rows, match strip, live.html, table image. Site copies in main assets/clubs/. All 20 current league clubs now have crests (canal, montakhab-suez, petrol-asyut, abuqir added 13 Dec; abuqir kept on a white rounded card). build.py copies club_logos/*.png to main assets/clubs on every build.

## FAST INDEXING SETUP (12 Dec 2026)
- news-sitemap.xml (Google News sitemap, stories from the last 48 h, publish times kept in pubtimes.json) is built by legal.py on every publish and is SUBMITTED in Search Console (property https://kora247.online/). Listed in robots.txt. Google re-reads it by itself -> new stories get found fast without manual requests.
- IndexNow (Bing, Yandex, etc.): .github/workflows/indexnow.yml on main pings api.indexnow.org with changed pages after every publish. Key file /809aeb6c86ce25c0714ff01933da94f0.txt — never delete it.
- Google Indexing API is NOT allowed for news pages (only JobPosting/livestream) — do not use it.
- Manual "Request indexing" in Search Console is still useful for the few most important stories (daily limit ~10-12).

## VISITORS (12 Dec 2026)
- Google Analytics 4: property "Kora247" (account BoBtoons), measurement ID G-GM6FDXBQYL, tag in every page head (app.py HEADTAGS). City report: analytics.google.com → Reports → Demographics → Demographic details → City. The owner wants to know visitors per city ("2 من طنطا، 3 من القاهرة") — read it from there when asked.
- Visitor line under the nav: "أنت الزائر رقم N 🕘 time · city weather" (no hand emoji, one line on phones). City: ipwho.is + Arabic name from api.bigdatacloud.net; weather: Open-Meteo; cached in the visitor's browser.

## Google indexing log
- 12 Dec 2026 10:30 Cairo — requested (10): ahly-ahmed-osama-setpieces, zamalek-dabbagh-smouha, ahly-assistant-radwan-denial, gomes-ahly-zizo, ahly-qamsan-official, hamza-ajax-talks, maqalat/ahmed-radwan, zamalek-ashia-dues, saturday-big-matches, ahly-qamsan-staff-complaint. The rest are covered by news-sitemap.xml (auto). Method: GSC top search box → URL → Enter → wait 15 s → "REQUEST INDEXING" → ~40 s → Dismiss.


## RESEARCH SOURCES — NEVER DEPEND ON ONE SITE (owner, 12 Dec 2026)
!! NO-APPROVAL RESEARCH (BOBOS 18 Dec 2026): scheduled runs must never stop on a site-approval prompt. Do NOT WebFetch the listing pages below directly. Use WebSearch (standard, allowed_domains youm7.com, yallakora.com, filgoal.com, masrawy.com; several short Arabic queries in one turn: الأهلي اليوم، الزمالك اليوم، الدوري المصري، بيراميدز، محمد صلاح، مرموش، منتخب مصر، كأس مصر), then WebFetch ONLY article URLs that came back in the search results. If anything needs approval or fails, skip it and go on.
Check ALL of these every run, each with a cache-busting ?d=YYYYMMDD-HHMM query, and confirm today's date on items:
1. https://www.youm7.com/Section/%D8%B1%D9%8A%D8%A7%D8%B6%D8%A9/298/1  (times shown, very fresh)
2. https://www.yallakora.com/news
3. https://www.filgoal.com/articles
4. https://www.masrawy.com/sports
If one site fails or asks for approval, go on with the others (and WebSearch as a last resort). When two sources disagree on a fact (e.g. match day), write it neutrally or use the official club source.
Note: Ahly vs Petrol Asyut day conflicts (Youm7: Monday 8 pm Al Salam Stadium; Masrawy: Tuesday) — stories say "الجولة 11" without a day until confirmed.

## DAILY LOGO STORIES (owner, 12 Dec 2026)
Every day post ONE logo-motion video as a Facebook STORY (rotate logo01..logo10 from https://kora247.online/assets/stories/, next index in the log below) to: Really ? (owner explicitly asked — stories only exception to the "never Really ?" rule), فرحة, Kora247.Online, and the owner's personal profile. Each story: swipe-up link https://kora247.online and a tag/mention of the page Kora247.Online where the tool allows it.
OWNER RULE (12 Dec 22:12): use facebook.com ONLY — NEVER Meta Business Suite (business.facebook.com). For each page: on facebook.com switch profile (top-right avatar → page name), open facebook.com/stories/create, file_upload gen/story_videos/logoNN.mp4 into the hidden file input, «Share to Story»; then switch back to the owner's personal profile. Old method below is BANNED, kept only for reference:
OLD Method (Business Suite): business.facebook.com/latest/story_composer → Share to = the page only (untick Instagram) → inject relay hook (iframe https://kora247.online/relay.html#assets/stories/logoNN.mp4 posts a Blob; override HTMLInputElement.prototype.click to put it on the file input) → click "Add photo/video" → wait for "720 × 1280 0:10 secs" → "Add link" → https://kora247.online → Apply → Share → "Your story has been published". Video stories in Business Suite have only Trim/Crop (no text/mention sticker), so the page tag is not possible there.
Hook detail (12 Dec): the composer's file input is DETACHED, so after setting .files dispatch BOTH 'input' and 'change' events (change alone did nothing). Switch page via the top-left account switcher → search the page name.
Personal profile: facebook.com/stories/create while Facebook is on the personal profile → file_upload the mp4 (gen/story_videos/logoNN.mp4) into the hidden file input → «Share to Story». Desktop offers only Trim/Captions: no link and no tag possible there.
Log: 12 Dec — logo01 → Really ? ✅ (13:30), فرحة ✅ + Kora247.Online ✅ (19:20, with swipe-up link), personal profile ✅ (19:25, no link/tag possible). Next: logo02.

## FACEBOOK PENDING
Resolved 12 Dec 22:17 — owner confirmed identity; all 4 pending stories posted. Posting works normally again.

## HISTORY ARTICLES (owner request 12 Dec 22:48) — PUBLISHED 13 Dec 00:45 (ids hist-*, opinions.py). Facebook posts + pushes for them: WAIT for owner approval (not daily news).
18 «كيف بدأت» articles for قسم المقالات (opinions.py, author "Kora247", photo in assets/maqalat/, card watermark via opinion.py):
01 football-origins, 02 leagues, 03 federations (FIFA/CAF/EFA), 04 worldcup, 05 women, 06 beach, 07 ahly, 08 zamalek, 09 real-madrid, 10 barcelona, 11 man-united, 12 liverpool, 13 bayern, 14 juventus, 15 milan, 16 inter, 17 psg, 18 ajax.
- Texts written by ChatGPT (owner's free account, chats «كتابة مقال عن كرة القدم», «كتابة مقال الزمالك التاريخي», «كتابة مقال عن إنتر ميلان»). Format: TITLE:/KICKER:/intro/##sections. 01 saved in gen/history_drafts/.
- Images: 01-08 by ChatGPT (in those chats); ChatGPT free image limit hit after 8 → owner said use Meta AI (he has a subscription): 09-18 made in Meta AI chat «Early Madrid football match».
- Transfer problem: files were downloaded to the owner's PC Downloads, but (a) Claude desktop device link needs re-login (session_stale_relogin) and (b) Chrome stopped saving after the first few (multiple-downloads prompt). On Downloads now: 02,03,04(wrong text: federations),01 png, 09,10(low-res),11 jpg. Next: after owner re-logs in, re-download the rest (ChatGPT chat images + Meta images), stage, build cards with watermark, add to opinions.py, publish, FB + push.

## ADSENSE
- 13 Dec 01:30: kora247.online added to AdSense pub-4447262074377071, code in every page head (app.py ADSENSE) + ads.txt, ownership verified. Request review NOT pressed: owner said wait ~2 weeks (reminder 27 Dec 20:00).

## INTERNATIONAL COMPETITIONS TAB (13 Dec 2026, owner request)
- Nav «البطولات الدولية» → intl.html (= CAF CL) + intl-<key>.html for: caf-cl, caf-cc, afcon, wcq, world-cup, ucl, uel, uecl, libertadores, sudamericana, intercontinental. Built by intl.py (exec'd from build.py) from intl/data.json; Arabic team names in intl/ar.py (add any new team there or the build fails).
- Data is manual while API-Football is suspended. Refresh method: in Chrome open en.wikipedia.org, fetch pages with the parse API (action=parse&prop=text) in JS, save one text file via <a download> to the owner's Downloads, stage it with device_stage_files, split it and run intl/extract.py (ties/tables/matches parsers). CAF group results lists are in data.json keys cl/cc (tables computed from them). Update INTL_UPDATED date line in intl.py.
- Owner rule (13 Dec): group names stay English letters (المجموعة A), never Arabic letters. Knockouts are shown as bracket charts (intl_bracket.py).
- Refresh after each round: CAF CL/CC MD3 18-20 Dec, Intercontinental final 16 Dec (PSG v Sundowns), UECL MD6 17 Dec, UCL/UEL MD7 19-21 Jan.


## FACEBOOK REELS — AUTOMATIC 3x DAILY (BOBOS approved 19 Dec 2026)
- tools/reel/check.py (inside the live job) starts .github/workflows/reels.yml at 11:00 (أخبار الصباح), 16:00 (أخبار الظهيرة), 23:30 (أخبار المساء, after results) Cairo. The workflow renders a 1080x1920 roundup reel (tools/reel/reel.html + make_reel.py: intro, up to 4 top stories with crests from source club_logos, end card) and posts it to Kora247.Online with FACEBOOK_PAGE_TOKEN (video_reels API). State live/reels.json.
- Data comes from reels.json (built by legal.py from each story's cardspec h1/sub/clubs), so good banner text = good reels. Needs at least 2 stories in the window.
- **MUSIC SINCE 31 Dec 2026 (BOBOS gave two tracks, this replaces the line below):** site assets/sounds/music-news.mp3 = news round-ups, music-matchday.mp3 = match-day reel (make_reel.py track()/audio()). Our whistle opens every reel; news: final whistle just before the stamp; match day: one blast in the middle, NEVER over the clock (ticks + bell stay loud, the music dives under them). The stamp enters exactly on the beat. Do not change without BOBOS.
- BOBOS: keep the SAME music every time (it is our branding): the original generated theme in make_reel.py audio() with fixed seed and beat-aligned scene lengths. Do not change it or the look without BOBOS.
- HOME PAGE (BOBOS 19 Dec): the newest reel replaces the logo video on index.html (app.py _reelbox: 9:16 box, starts muted because browsers forbid autoplay with sound, button «شغّل بالصوت»). reels.yml puts reel-web.mp4 + reel-poster.jpg on branch reels and writes assets/reel.json {sha}; the page loads https://cdn.jsdelivr.net/gh/ehabnofall/kora247-site@<sha>/reel-web.mp4. Fully automatic every day, no account needed. Never commit reel videos to main (repo is already ~600 MB).
- First reel posted 19 Dec 16:43 Cairo (noon slot, post_id 122110767777571894).

## MATCH-DAY REEL — BOBOS 19 Dec 2026 (every day Al Ahly or Zamalek play)
- 09:30 Cairo the reels workflow makes a separate match-day reel (tools/reel/matchday.html + matchday.py, same style and SAME music as the first Zamalek sample BOBOS loved): tonight/today • both crests • club status • table • "why it matters" • kick-off clock + venue • question • end card. Posted as a Facebook Reel with hashtags for the club (#الأهلي #AlAhly / #الزمالك #Zamalek), the opponent and the competition; a copy goes to branch reels as matchday-<club>.mp4 (latest.json: matchday_date + matchday list) for the stories.
- THE FIRST NEWS RUN OF A MATCH DAY (08:40, MAIN or BACKUP) MUST write matchday.json at the site root (/home/claude/kora247-site/matchday.json) before publish.sh, from the sources: {"date":"YYYY-MM-DD","matches":[{"club":"ahly","home":"الأهلي","away":"الرجاء المغربي","comp":"كأس الكونفدرالية","round":"الجولة الثالثة • دور المجموعات","kickoff":"18:00","venue":"استاد القاهرة","status":["الأهلي على القمة","بالعلامة الكاملة"],"chips":["6 نقاط","..."],"table_title":"ترتيب المجموعة","table":[["الأهلي",6],["الرجاء المغربي",3]],"importance":["سطر قصير","سطر قصير"],"question":"هل ...؟","hashtags":["#الأهلي","#الرجاء"]}]}. Short lines (status ≤ 3 words each, importance ≤ 9 words each), only verified facts; leave "table" out if you do not have the real table. If it is missing, an automatic simpler version is built from live/data.json.
- BACKUP story task: also at 10:00 Cairo on match days post matchday-<club>.mp4 (from branch reels, only if latest.json matchday_date is today) as a story on the same 4 places.

## FACEBOOK MONETISATION (13 Dec 2026)
- Kora247.Online: Content monetisation = invitation only → pressed «Notify me». Stars: 1/3 criteria (needs 500 followers for 30 days; page has 29). Subscriptions: 2/3 (needs 5,000 followers). Pressed «Notify me» on both. Branded content tag: eligible (not enabled).

## LIVE SCORES + MATCH PUSHES (15 Dec 2026) — AUTOMATIC, DO NOT TOUCH IN NEWS RUNS
- .github/workflows/live.yml: ONE long GitHub Actions job polls API-Football every 2 min for ~5.5 h, commits live/data.json + live/push.json when something changed, then starts itself again (cron "7,37 * * * *" is only a safety net, GitHub throttles cron). tools/fetch_live.py + tools/push_live.py (+ tools/ar_names.py copy of gen/ar_names.py). Secrets API_FOOTBALL_KEY and ONESIGNAL_API_KEY live in GitHub only.
- Match pushes (owner, 15 Dec): ONLY kick-off, half-time, second-half start, goals, full time; ONLY for Al Ahly, Zamalek, Egypt, and goals by Salah/Marmoush. Nothing else.
- Cloudflare Worker "kora247-live" is NOT used (shared IP got rate-limited by API-Football).
- FACEBOOK NEWS POSTS (owner, 16 Dec 07:32) — AUTOMATIC NOW, DO NOT POST NEWS ON FACEBOOK BY HAND: Facebook pays nothing for link shares, so every new story is posted by tools/post_news_fb.py (inside the live GitHub job, token FACEBOOK_PAGE_TOKEN) as a PHOTO post: the story's banner image (og:image) + caption = hook headline + blank line + «التفاصيل كاملة 👇» + story URL. It posts ~4 minutes after the story appears in news.json (ids starting with m- are ignored), oldest first, max 4 per run, state in live/fbnews.json. A news run only publishes the stories; do NOT open Facebook for them (it would double-post), and skip the Facebook link-preview Scrape Again step.
- Goals on Facebook automatically are NOT possible without a Page access token (owner would have to create it); not set up.
- FACEBOOK GOAL POSTS (15 Dec 2026): tools/push_live.py posts every watched goal to the Kora247.Online page via Graph API using the repo secret FACEBOOK_PAGE_TOKEN (page id 1467601473107029). The owner created the token himself (Graph API Explorer → long-lived user token → me/accounts); the Debugger showed an expiry around Feb 2027, so it MUST BE RENEWED before ~10 Feb 2027 (same steps; the owner pastes the new token into the GitHub secret himself). If Facebook rejects the token the job only prints "facebook post failed" and keeps going. Remind the owner in the first run of Feb 2027.

ENGLISH VERSION (owner, 16 Dec; he asked for EVERYTHING translated, banners too): EN / عربي toggle at the TOP of the header. Files: gen/i18n_en.py (UI dictionaries, writes lang-en.json, lang.js and site/en-news/<id>.json), gen/lang_src.js (client translator, language in localStorage k247lang or ?lang=en; on /news/<id>.html it loads /en-news/<id>.json), gen/news_en/part_*.py (one dict EN[id] per story: t=title, f=[(label,value)], b=[paragraphs], l=[link titles], lu=[(title,text)] lineups, c=dict(h1,sub,big,tag) for the banner; counts MUST match the Arabic lists or the build stops), gen/cards_en.py (English banners -> cards_en/<card>.png -> assets/news/<card>-en-2026-12-10.jpg, swapped in by lang.js). Spelling: Qamsan, Al Ahly, Zamalek.
EVERY NEW STORY must get an English entry: after adding it to articles_new.py, add EN[id] in a new news_en/part_NN.py (same facts, same hook style in English, translated link titles), then publish.sh builds the English banner. Costs extra Claude usage per run (owner knows). 97 stories done on 16 Dec 08:30.
NOT translated yet (still Arabic in English mode): opinion/maqalat articles (opinions.py), legal pages (about, privacy, terms, copyright, contact), app-install page, owner's posting page.
HOME PAGE: hero + 9 stories = 10 news, then a «المزيد من الأخبار» button to akhbar.html (sections.py).
SPEED/CREST WORK (16 Dec): crests are 64px quantized in assets/clubs (built from gen/club_logos), lazy-loaded; tab videos deferred; JPGs shrunk (run optimize_assets.py after every publish).

## MAN OF THE MATCH + RATINGS (19 Dec 2026, BOBOS asked)
- tools/push_live.py: 8-60 min after the final whistle of a watched match (Ahly, Zamalek, Egypt), it calls fixtures/players once per poll and, when ratings exist, posts "⭐ الأعلى تقييمًا بالأرقام" (highest API-Football rating; BOBOS 27 Dec 2026: NEVER "رجل المباراة", that name is only for the official award shown on the club pages; two posts with two different men of the match went out on 27 Dec) + top 3 ratings per team, with a "motm" banner (tools/banner.py). State: live/push.json "motm".
- API-Football has no official MOTM field: we use the highest rating. Plan: Pro, 7500 calls/day, ENDS 15 Jan 2027 (tell BOBOS to renew).
- Match reports for Ahly/Zamalek: add a facts row «رجل المباراة» ONLY with the official award winner, and a line with the best ratings called «الأعلى تقييمًا» (from the motm post, or fixtures/players via a workflow).
- LINE-UPS (BOBOS approved the shirts design 19 Dec): push_live.py asks fixtures/lineups once per poll from 75 min before kick-off of a watched match; when both XIs are out it posts once on Kora247.Online with tools/lineup_banner.py (1080x1350 pitch, team shirts with numbers, kit colours from the API, fallback KITS) + text with XI and subs, and a OneSignal push. State: live/push.json "lu". Player names: tools/players_ar.py (add Arabic names for new players; unknown names stay Latin). Do not change the banner look without asking BOBOS.

## YOUTUBE SHORTS (19 Dec 2026, BOBOS approved)
- Channel: Kora247 (@kora247online, id UCsv1RhnAf-cs-GUhIXGAWvQ), a Brand Account on BOBOS's Google account. Connected in Metricool brand 8722535 (replaced his personal channel there — he said that's fine).
- Our own YouTube API upload is NOT used: unverified API projects get every upload locked to private until a YouTube audit. Audit form still to be filed later (BOBOS's choice).
- Every news run (main and backup): read latest.json on the reels branch (gh api repos/ehabnofall/kora247-site/contents/latest.json?ref=reels). For each roundup or match-day reel of today not yet on YouTube (check Metricool getScheduledPosts for the day), call Metricool createScheduledPost: providers youtube, youtubeData {type:"short", title: hook headline in Arabic (<100 chars) + " | Kora247", madeForKids:false, category:"SPORTS", privacy:"public", tags:[الأهلي, الزمالك, الكرة المصرية, Kora247]}, text = description with the site link https://kora247.online and hashtags, media = https://raw.githubusercontent.com/ehabnofall/kora247-site/reels/reel-latest.mp4 (match-day: matchday-<club>.mp4), date = now + 5 min, brand 9075302 timezone is Europe/Helsinki (same as Cairo, UTC+2): send publicationDate with timezone Europe/Helsinki and the date with +02:00. Post to youtube (and, if BOBOS approves later, instagram REEL / tiktok) on blogId 9075302 only.
- (19 Dec 2026, later) BOBOS is moving Kora247 to its OWN new Metricool account (new email) with the Kora247 YouTube, Facebook page, Instagram and TikTok; his personal channel goes back to the old Metricool account. BOTH Claude accounts (main + backup) must connect the NEW Kora247 Metricool. New Kora247 Metricool brand: blogId 9075302 (Kora247.Online: Facebook page, Instagram kora247_online, TikTok Kora247.online, YouTube Kora247). Brand 8722535 is the OLD personal one: never post Kora247 there.
- (19 Dec 2026) BOBOS: every reel goes to ALL FOUR: Facebook (already automatic via reels.yml Graph API — do NOT also post it to Facebook via Metricool), YouTube Short, Instagram REEL (showReelOnFeed true) and TikTok (PUBLIC_TO_EVERYONE) — the last three in ONE Metricool createScheduledPost on blogId 9075302 (providers youtube + instagram + tiktok, with youtubeData/instagramData/tiktokData). Each news run: post every reel of the day not yet posted (check getScheduledPosts). Sat 19 Dec evening reel: done on all four.

## ARABIC TEAM NAMES — FINAL FIX (19 Dec 2026, BOBOS: "never see Latin names again")
- fetch_live.py now writes data.json "names": an Arabic name for EVERY team (ar_names.py first, then tools/translit_ar.py automatic transliteration), and live.html uses it, so no Latin name can appear. push_live.py posts also fall back to translit.
- Teams of the leagues shown on the live page that were transliterated automatically are listed in live/missing_names.json. EVERY news run (main and backup): read it, add the proper Arabic name to gen/ar_names.py (CLUBS), copy to kora247-site/tools/ar_names.py, and empty missing_names.json ([]) in the same publish.

## REELS AUTO-POST TO ALL FOUR (20 Dec 2026)
- reels.yml now calls tools/reel/mc_post.py after pushing the videos: posts YouTube Short + Instagram Reel + TikTok through the Metricool REST API (blogId 9075302, userId 7237068), caption/title from reel-*.mp4.json written by make_reel.meta().
- Needs GitHub secret METRICOOL_TOKEN (BOBOS adds it himself; never put it in the repo). Without it the step prints "skipped" and the hourly runs keep posting manually.
- Once the token is set and a run log shows "mc_post ... 200/201": STOP posting reels manually through the Metricool connector (would double-post). Check getScheduledPosts instead.
- Reel end screen line is now «تابعنا للمزيد من الأخبار ⚽» (BOBOS asked). Match-day clock has tick + bell sound.
- 20 Dec: Instagram is now FREE + automatic: Instagram kora247_online linked to page Kora247.Online; tools/reel/ig_post.py posts each reel as an IG Reel via Graph API with secret IG_TOKEN (long-lived user token, app "kora247 Posts", BOBOS added it). Metricool free plan = only 20 posts/month and no API (BOBOS won't pay): once a reels run log shows "ig_post ... {'id': ...}", post ONLY YouTube + TikTok via Metricool (drop instagram from providers). Priority for the 20/month: match-day reels first, then evening reels. YouTube free path = finish the audit; TikTok = needs TikTok app audit.
- LINE-UP STORY = WITH THE DRAWING (BOBOS 20 Dec, angry when missing): every official line-up story for Ahly/Zamalek must carry the shirts line-up drawing INSIDE the story. Make it with tools/lineup_banner.make(spec) (build spec like push_live.lineup_post: grid "row:col", col 1 = team's left; names via players_ar), save JPG to kora247-site/assets/inline/<id>.jpg, commit+push main, then add images=[["assets/inline/<file>.jpg","<alt>"]] to the _n() story (build.py renders `images` after the body). If the API has no line-up yet, build it from the official line-up in the sources/BOBOS's screenshots.
- NAME SPELLING (BOBOS 20 Dec): write «أشرف بن شرقي» / «بن شرقي» (two words), never «بنشرقي». Don't edit old stories for this; apply to new ones.
- FUN POST (BOBOS 20 Dec, standing): in every big Ahly/Zamalek match make ONE light, funny engagement post for Kora247.Online (square 1080 image in Kora247 style: dark red gradient, logo-clear.png, kora247.online watermark, Cairo font; caption ending with a question to get comments + 2 hashtags). Show BOBOS the idea/text first and post only after his OK (facebook.com, page profile Kora247.Online). First one: «Coffee Break» joke, 20 Dec v Raja.
- REELS PLAN (BOBOS 20 Dec): 3 reels a day stay. Morning + noon = Facebook + Instagram only (automatic). Evening reel is now «حصيلة اليوم» (whole day, up to 5 stories, make_reel.py slot evening) and goes to ALL FOUR: FB + IG automatic, YouTube + TikTok via Metricool (one createScheduledPost, providers youtube+tiktok). Match-day reels also go to YouTube + TikTok. That keeps Metricool's free 20/month enough.

## POST-MATCH ANALYSIS (standing, BOBOS 20 Dec 2026)
After every Ahly / Zamalek match (and other big Egyptian matches): publish a FULL ANALYSIS story as hero right after full time —
not just a report. Readers love it: it must carry OUR OPINION and CRITICISM. Structure (body paragraphs starting with "## " render
as sub-headings): intro with result + table effect • ## سير المباراة • ## رأينا: ما الذي نجح؟ • ## رأينا: ما الذي يجب إصلاحه؟ •
## الخلاصة • ## تقييمات كورة 247 (من 10). English entry uses the same "## " paragraphs. BOBOS may dictate the headline
(e.g. «الأهلي يعود من بعيد») — use it.
Match data: run workflow match.yml (REST: gh api -X POST repos/ehabnofall/kora247-site/actions/workflows/match.yml/dispatches
-f ref=main -f "inputs[fixture]=<id>"), then read the job log (gh api repos/.../actions/jobs/<job>/logs): STATUS/EV/ST/LU/PL lines
= events, team stats, line-ups, player ratings. Artifacts can't be downloaded here (blob host blocked) — use the log.
Confirm the final whistle (STATUS FT) before publishing; add details from yallakora/filgoal live pages.

## BROWSERS (updated 20 Dec 2026 evening — names shift when Chrome reconnects; check list_connected_browsers)
Now: Browser 1 = Windows (never). Browser 2 = Mac (Metricool/Facebook side). Browser 3 = Mac signed in to YouTube (BOBOS's Google
account; switch account to the Kora247 channel @kora247online before uploading — NEVER upload to the BOBOS channel).
Manual YouTube upload: file_upload limit 3.8 MB → re-encode to 720x1280 ~900k video first; title + #Shorts, "not made for kids", Public.
Ready reels to Facebook + Instagram: put mp4 + mp4.json (caption) on branch reels, then dispatch workflow post_reel.yml (input file).

## (22 Dec: YouTube upload is now AUTOMATIC for reels, Short + 16:9 video — see HANDOVER; the manual steps below are only for hand-made videos)
## YOUTUBE = EVERY VIDEO (BOBOS 20 Dec 2026: «عاوزين اي حد بيفر في اليوتيوب يلاقينا في وشه»)
Goal now is reach, not profit: EVERY reel we make (morning, noon, evening «حصيلة اليوم», match-day, match summaries) goes to the
Kora247 YouTube channel as a Short. Until the YouTube API audit is approved, upload it by hand in Browser 3 (see BROWSERS above):
take the mp4 from branch reels (reel-latest.mp4 / matchday-<club>.mp4 / summary-*.mp4), re-encode to 720x1280 ~900k (<3.8 MB),
YouTube Studio → Upload → title "<what> | <day date> | Kora247 #Shorts", short description + kora247.online + hashtags,
"No, it's not made for kids", Public. Do it in the first news run after each reel. Metricool is then only needed for TikTok.

## EDITORIAL VOICE (standing, BOBOS 20 Dec 2026: «لازم يكون للموقع شخصيه ورأي ونقد لاي حد ولاي فريق»;
## same evening: «مش عاوزها تبقى مبوبه.. المقال المفروض يمشي انسيابي وفي الرأي واضح في الكلام»)
Kora247 has a personality: our opinion — praise where earned, criticism where due, for ANY team or person (Ahly as hard as
Zamalek, Pyramids, the national team, the federation, referees, pros, foreign clubs) — is WOVEN INTO THE WRITING ITSELF.
NO sections, NO sub-headings, NO "رأينا" / "ما الذي نجح" / "تقييمات" blocks, no ratings lists: the article flows as one
continuous piece where the verdict is clear from the words (e.g. «...لكن الحقيقة أن الأهلي فاز بالعزيمة أكثر من الأداء»).
Rules: facts first and accurate (opinion never changes a fact); criticise performance, decisions and numbers, never insult
people, families, religion or origin; no unproven accusations (corruption, match-fixing, doping); bold but fair.
Pure announcements (fixture times, TV channels, squad lists) stay plain. English entry follows the same flowing style.
This REPLACES the section structure in POST-MATCH ANALYSIS above: the analysis is a long flowing article, no "## " headings.

## REEL RULES (BOBOS 20 Dec 2026)
- OUTRO: assets/sounds/outro-kora247.mp3 («هوية» Kora247) closes EVERY reel — make_reel.render() mixes it into the last ~4 s
  automatically; any hand-made video (summaries, cartoons) must end with it too.
- SCORE NEXT TO ITS CREST: with two crests the home crest is on the RIGHT, so the home goals must sit on the right
  (reel.html scoreLR). A wrong-way score (looked like Raja 3-1 Ahly) went out on 20 Dec — CHECK every frame with a score
  before posting anything.

## FLASH FIRST (BOBOS 24 Dec 2026: the Ceramica v Ahly line-up took 20 minutes, "too late for a scoop") — BOTH accounts
- Official line-up of Ahly/Zamalek/Egypt, a signing, a sacking, an official statement, or anything BOBOS sends with "بسرعة": post it FIRST with `python3 tools/flash.py file.json` in kora247-site (3 Facebook pages + site push, about 30 seconds after the command). Target: under 3 minutes from knowing. THEN write the site story with publish.sh.
- Do not wait for the API, for the automatic post or for the other account: flash.py marks the line-up as posted, so the live job never repeats it, and refuses if it is already out. Before a non-line-up flash, check live/fbnews.json and `git log` once (seconds, not minutes) so it is not posted twice.
- JSON format is at the top of tools/flash.py. `dry` = only look at the text and picture. Rows: goalkeeper first, each row left side first. Check numbers and names against the source picture before sending.
- The fact must be official or from a source we trust; speed never means an unchecked rumour.
- LINE-UP LOOK (BOBOS sent his own template 24 Dec 2026, it REPLACES the old two-teams drawing): one picture per team, his pitch + shirts in the team colours + number + name on the blue plate: kora247-site/tools/lineup_team.py (`pair(home, away, info)` -> two PNGs; any formation). Facebook gets both in one post automatically (push_live.py and flash.py). Inside the site story put BOTH pictures as `images` (first Ahly/Zamalek, then the opponent). tools/lineup_banner.py stays only as a fallback. Template source: gen/lineup_src.
- AUTOMATIC LINE-UP (24 Dec 2026, BOBOS wants no hand work): when API-Football has both elevens, the live job posts the two pictures on the 3 pages + site push, then starts lineup_story.yml, which runs gen/auto_lineup.py: Arabic + English story `official-lineup-<fixture>` with both pictures, changes from the last match, bench, published in about 3 minutes (Facebook/push skip that id: the line-up post already went out). News runs must NOT write another line-up story for that match; improve that one if you have something to add. If the API is late (Ceramica v Ahly: it had the line-up only about 15 minutes before kick-off), use tools/flash.py from the official line-up: it posts and starts the same story.
- Player names in Arabic: kora247-site/tools/names_ar.json (every word in the Egyptian league squads) + players_ar.py for special names. New signings: run squads.yml and add missing words. After a new CAF/foreign opponent, check its names.
- publish.sh now draws only new/changed banners (cards_hash.json): about 1-2 minutes instead of 15. FORCE_CARDS=1 after changing logo/crests/look of banners. QA_ALL=1 checks every banner. DRYRUN=1 builds and checks without publishing.


## BEFORE SAYING "DONE" (BOBOS, 26 Dec 2026: slow, mistakes, forgets, does not check before saying finished)
1. Check the WHOLE result, not samples: every frame of an animation, every one of the numbers/pages/leagues, phone AND desktop, Arabic AND English, on the live site after the deploy.
2. Never state something about his screen, Meta, WhatsApp or a video as a fact without checking it first. Not checked = say "not checked yet".
3. When one item has a fault (missing link, cut head), check all its brothers at once and fix them in the same go.
4. Write a decision of his in HANDOVER.md the moment he says it, and read that list again before the final message: is every request in his message answered?
5. Speed: collect his small changes and publish once; do not publish four times for four small edits. Tell him at once if something will take long.
6. Quote marks «» in a headline, banner or text only around words the person really said, word for word. A summary of what he said goes without quote marks (26 Dec 2026: two headlines had to be corrected).

## RED BUTTON ON EVERY PICTURE (BOBOS 26 Dec 2026, angry: «هو انا مش مديك ٢ زرار احمر ؟ ليه بتستخدم القديم ؟»)
- Any label/tag on any picture (news cards, match banners, line-ups, articles, question posts, anything new) = HIS OWN two buttons: site assets/btn/tag-long.png and tag-short.png (`banner._btn(label)` picks one). NEVER a flat red/green/yellow box again.
- Fonts on pictures: Cairo everywhere. Zain ONLY for a player's name (+ number).
- Question posts: kora247-site/tools/question.py makes the picture.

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


## المظهر الأبيض (27 Dec 2026) — BOBOS chose «الابيض»
- The whole site is LIGHT now. gen/theme.py runs as the last step of build.py and turns the old dark colours written by the generators into the light ones. Never go back to dark, never add a dark box: a new dark colour in a generator goes into the maps of theme.py.
- `python3 theme_check.py` (after a build) lists text that is hard to read on every page, Arabic and English; only the WhatsApp video play button may be listed.
- Kept as they are: footer, logo, his red buttons, news banners, round/table PICTURES and the bot's round/table card (dark on purpose, pictures for sharing). Bot window colours are in bot/bot.src.js.


## SEO decisions (BOBOS said yes, 27 Dec 2026)
- Search Console 27 Dec (its data up to 21 Dec): only 10 pages indexed (38 on 19 Dec), 125 discovered not crawled, 43 crawled not indexed. No manual action, no security issue. sitemap.xml had told Google every main page was last changed on 11 Dec: fixed in legal.py (daily pages carry today's date).
- NEWS RUNS: **2 STRONG stories per run, not 3-4.** Longer (5-6 real paragraphs instead of 4), with our own numbers, comparison or opinion that other sites do not have. Hourly times stay :40.
- About 10 indexing requests a day in Search Console, unique articles first (maqalat, league/table pages, our own analysis), not quick news.
- Do NOT apply for AdSense while so few pages are indexed.

### INDEXING QUEUE (mark done with the date; both accounts use this one list, never quick news before it)
- 30 Dec 13:46 UK BOBOS said yes: the daily 00:15 task sends this queue first (articles + table pages), then the rest of maqalat/intl pages, quick news last. It marks "done" here itself.
- done 27 Dec: maqalat/ahmed-radwan, maqalat/hist-ahly, maqalat/hist-football-origins, live.html; both sitemaps resubmitted 27 Dec (sitemap.xml read: 714 pages). Home page is indexed.
- BOBOS 30 Dec 23:06 UK: the most important stories of the day go FIRST, then this queue. Since 30 Dec 22:55 UK the reel stories (10:12, 11:43, 16:43, 00:11 Cairo) and this indexing run come from the BACKUP chat itself (send_later chain "Kora247 stories + indexing (this chat)"); the four old separate tasks are switched off, do not switch them on again.
- done 30 Dec: maqalat/hist-zamalek, league.html, table.html, maqalat/hist-worldcup, maqalat.html; news: abdel-halim-ali-first-words-after-accident, referees-committee-backs-basiouny, ahly-agree-terms-mahmoud-el-gazzar, sami-qamsan-first-seven-matches, moetamad-gamal-never-beaten-enppi
- to do: maqalat/hist-women, maqalat/hist-beach, maqalat/hist-leagues, maqalat/hist-federations, tables.html, cup.html, league-cup.html, pros.html, maqalat/hist-liverpool, maqalat/hist-real-madrid, maqalat/hist-barcelona, then the strongest analysis stories

- TWO LOOKS since 27 Dec: white (default) and dark, the visitor's sun/moon button. Check BOTH after any colour change: `python3 theme_check.py` and `LOOK=dark python3 theme_check.py`, `python3 theme_icons.py`.

- 27 Dec 17:23 (UK): BOBOS gave TWO EMPTY BUTTONS for any future repair or new button: gen/blankbtn/red.png and black.png (1512 wide, transparent). RULE: a new or repaired menu button is made by writing on THESE (Cairo Black, white, icon on the right in Arabic / left in English), saved 460x108 webp in gen/navbtn. Never patch or paint over a finished button again.

- 27 Dec 18:05 (UK) BOBOS: AdSense: "too early, I will not apply now" (do not ask again until many more pages are indexed). INDEXING REQUESTS ARE DONE DAILY BY THE BACKUP ACCOUNT ONLY, from the queue list in CLAUDE.md; the MAIN account must not send any (the ~10 a day quota is shared), it only adds pages to the queue.

- MATCH PAGES (27 Dec): after a report of a match that is not Egyptian, dispatch matches.yml with its fixture id so it gets its page in /matches.html (HANDOVER "MATCH PAGES LIVE").

- Every NEW page needs a visible button/link on the HOME page before you say it is ready (BOBOS 27 Dec: "مش لاقي زر للصفحه من الرئيسية").
