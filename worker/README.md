# kora247-live (Cloudflare Worker)
Cron every minute -> API-Football -> KV `STATE` (same JSON shape as live/data.json) + OneSignal pushes for goals / full time
(Al Ahly, Zamalek, Egypt, goals by Salah / Marmoush). GET returns the stored JSON (CORS open); GET /status shows key presence only.
Secrets (set in Cloudflare, never here): API_FOOTBALL_KEY, ONESIGNAL_API_KEY. KV binding name: STATE. Cron: `* * * * *`.
Cloudflare free plan: ~1000 KV writes/day -> the code writes only on change or every 3 minutes.
