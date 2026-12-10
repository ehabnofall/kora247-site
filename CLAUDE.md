# Kora247.online – instructions for Claude

Owner: BOBOS (Egyptian singer/composer). Always reply to him in **Egyptian Arabic**. Write his name only as "BOBOS" in Latin letters; never write his real name anywhere.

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

## Adding news (hourly task)
- Add each new item as a dict at the END of `NEW` in `articles_new.py` (format documented at the top of that file). Unique `id` and `card`.
- Sections: `league` (الدوري المصري), `cup` (كأس مصر), `leaguecup` (كأس الرابطة/كأس عاصمة مصر), `pros` (المحترفون), `national` (المنتخبات), `world` (أفريقيا والعالم: big foreign clubs/national teams popular in Egypt).
- Update data when it changes: league table `TABLE_FULL`, latest results `TODAY`/`YESTERDAY`, `DATE_AR` in `data.py`; round fixtures `R11` in `sections.py`; cup bracket, League Cup groups, national team tables in `articles2.py`.
- `sitemap.xml` is rebuilt automatically; Google Search Console (owner's account) reads it, so new pages get indexed without extra steps.

## Owner's rules (he insisted on these)
- **Formal Arabic (فصحى)** like professional news sites. No colloquial Egyptian in articles or images.
- **Every news item has its own page**; no other articles open under it.
- Match reports must be **detailed**: scorers with minutes and assists, how goals were scored, cards (yellow/red) with minutes, injuries, VAR decisions, saves, missed chances, substitutions, lineups when available, possession/stats when a source publishes them. Never invent a number; leave out what you cannot verify.
- **Do not show sources** on the site, and **no "ليه الخبر ده مهم؟ / why it matters"** box.
- Images: branded cards made by `cards.py` (logo + watermark + kora247.online). **No photos of real players**; no logos downloaded from the web.
- Write scores in prose with words or "team N، team N" to avoid right-to-left mix-ups.
- Ask the owner before changing the look of the site. Never type passwords or verification codes; if a site asks for a login, stop and tell him.
- Facebook page "Kora247.Online": news may be posted without asking (daily news exception), but never post on the page "Really ?".
- Commit author: `Kora247 <noreply@kora247.online>`.
