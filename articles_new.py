# Hourly news goes here. Append new dicts at the END (newest last).
# Required keys: id (unique slug), date_ar (e.g. "الاثنين 14 ديسمبر 2026"), date_iso ("2026-12-14"),
# section: league | cup | leaguecup | pros | national | world, tag, title, facts [(label, value)], body [paragraphs],
# card: unique image key, cardspec: dict(tag=..., date=..., big="2-1" or "", h1="line1<br>line2", sub="...")
# Optional: lineups [(title, text)], links [(id, title)], club="ahly"|"zamalek" (marks an Ahly/Zamalek story), hero=True (big top story on the home page — ONLY allowed for Al Ahly or Zamalek stories; other clubs never lead the page)
NEW = []
