# HANDOVER — read this FIRST, every session (written Sun 20 Dec 2026, 23:00 Cairo)

From the main account to the BACKUP account (Mon–Thu runs). BOBOS (site owner) asked for this file so the backup account
does NOT undo or change anything added on Fri–Sun, and follows every new rule. Everything here is BOBOS's own instruction
unless marked "tech". When this file and an older line in CLAUDE.md disagree, THIS FILE WINS (newer). Never remove a rule
here; add your own dated section at the bottom when you change something, so the main account can follow on Friday.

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
  - Evening reel = «حصيلة اليوم» (whole day, 5 stories). Morning + noon reels → Facebook + Instagram only.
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
- Hero is always Ahly or Zamalek. Headlines = hooks in formal Arabic. Spell «أشرف بن شرقي / بن شرقي» as TWO words.
- One fun post per big Ahly/Zamalek match (like the «coffee break» joke) — SHOW BOBOS FIRST, never post it alone.

## 3. Videos / YouTube (BOBOS, 20 Dec)
- Goal now = REACH: «اي حد بيفر في اليوتيوب يلاقينا في وشه». EVERY reel goes to the Kora247 YouTube channel as a Short.
- Until the YouTube API audit is approved: upload BY HAND in Claude in Chrome — the Mac Chrome signed in to YouTube
  (on 20 Dec it was "Browser 3"; names shift, check `list_connected_browsers`; NEVER the Windows one). The Google account
  opens on BOBOS's personal channel — SWITCH ACCOUNT to «Kora247 @kora247online» first. NEVER upload to the BOBOS channel.
  file_upload limit 3.8 MB → re-encode to 720x1280 ~600–900k. Title "... | Kora247 #Shorts", "not made for kids", Public.
  If your session has no browser access, tell BOBOS in one line instead of skipping silently.
- Metricool (free plan, 20 posts/month) is now ONLY for TikTok (evening reel + match-day reels), blogId 9075302,
  provider tiktok, tiktokData.title required; check getScheduledPosts first. BOBOS refused paid plans.
- Facebook/Instagram posts other than the automatic news reels/stories need BOBOS's approval (except daily news).

## 4. Coming up this week (for the backup runs)
- Wed 23 Dec: Zamalek v Talaea El Gaish 8 pm (Suez Canal Authority stadium) → post-match analysis (hero).
  Same evening Smouha v Pyramids 8 pm; Saudi Super Cup final Al Nassr v Al Ahli (Kuwait).
- Thu 24 Dec: Ceramica Cleopatra v Al Ahly 8 pm (Arab Contractors stadium) → post-match analysis (hero).
  Our preview already argued Ahly must show a clear attacking idea, not wait for the 89th minute (Raja game). Stay consistent.
- Confederation Cup Group A after 3 rounds: Ahly 9, Primeiro de Agosto 6, Raja 1, ASKO Kara 1.
- Deportivo v Real Madrid (Sun 20 Dec, 22:00) result — published in the 23:40 run if available; if not, publish it.
- API-Football renewal before 15 Jan 2027; Facebook token renewal ~Feb 2027.

## 5. Changes log (add yours below, dated)
- 20 Dec (main): everything above.
