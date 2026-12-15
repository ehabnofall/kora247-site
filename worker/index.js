// Kora247 live worker.
// - cron (every minute): pulls live matches from API-Football, keeps data in KV (same JSON shape as live/data.json),
//   and sends OneSignal push notifications for goals / full time of Al Ahly, Zamalek, Egypt, and goals by Salah / Marmoush.
// - HTTP GET: returns the stored JSON (CORS open) so live.html can poll it every minute.
// Secrets (set in Cloudflare, never in the repo): API_FOOTBALL_KEY, ONESIGNAL_API_KEY. KV binding: STATE.

const API = "https://v3.football.api-sports.io/";
const ONESIGNAL_APP_ID = "5d0fc148-c4e9-4061-ae34-ab470f7bdf69";
const SITE = "https://kora247.online";
const EGYPT_LEAGUE = 233;

const LIVE_ST = new Set(["1H", "HT", "2H", "ET", "BT", "P", "LIVE", "INT", "SUSP"]);
const DONE_ST = new Set(["FT", "AET", "PEN"]);

// teams that get goal + full-time pushes (exact API-Football names)
const WATCH_TEAMS = new Set(["Al Ahly", "Zamalek SC", "Zamalek", "Egypt"]);
// players: a goal by them (in any match) gets a push
const WATCH_PLAYERS = [/\bM(ohamed|\.)?\s*Salah\b/i, /\bMarmoush\b/i];

const AR = {
  "Al Ahly": "الأهلي", "Zamalek SC": "الزمالك", "Zamalek": "الزمالك", "Egypt": "منتخب مصر",
  "Pyramids FC": "بيراميدز", "Al Masry": "المصري", "Ismaily SC": "الإسماعيلي", "Smouha SC": "سموحة", "Smouha": "سموحة",
  "Future FC": "مودرن سبورت", "Modern Sport FC": "مودرن سبورت", "Masr": "زد", "ZED FC": "زد",
  "Ceramica Cleopatra": "سيراميكا كليوباترا", "ENPPI": "إنبي", "Al Ittihad": "الاتحاد السكندري", "El Mokawloon": "المقاولون العرب",
  "National Bank of Egypt": "البنك الأهلي", "Ghazl El Mahalla": "غزل المحلة", "Wadi Degla": "وادي دجلة", "El Gouna FC": "الجونة",
  "Olympic El Qanah": "القناة", "Abu Qair Semad": "أبو قير للأسمدة", "Petrol Asyut": "بترول أسيوط", "Petrojet": "بتروجت",
  "Tala'ea El Gaish": "طلائع الجيش", "Trabzonspor": "طرابزون سبور", "Manchester City": "مانشستر سيتي", "Fenerbahce": "فنربخشة",
  "Liverpool": "ليفربول", "Real Madrid": "ريال مدريد", "Barcelona": "برشلونة",
};
const ar = (n) => AR[n] || n;

async function api(env, path) {
  const r = await fetch(API + path, { headers: { "x-apisports-key": env.API_FOOTBALL_KEY } });
  return r.json();
}

function cairoNow() {
  const d = new Date(Date.now() + 2 * 3600 * 1000); // Egypt is UTC+2 in winter; the API call also passes the timezone name
  return d;
}
const pad = (n) => String(n).padStart(2, "0");

function mapFixture(f) {
  return {
    id: f.fixture.id, time: (f.fixture.date || "").slice(11, 16), status: f.fixture.status.short,
    elapsed: f.fixture.status.elapsed, league_id: f.league.id, league: f.league.name, country: f.league.country,
    round: f.league.round, home: f.teams.home.name, away: f.teams.away.name, gh: f.goals.home, ga: f.goals.away,
  };
}

async function push(env, text, url) {
  if (!env.ONESIGNAL_API_KEY) return { skipped: "no onesignal key" };
  const r = await fetch("https://api.onesignal.com/notifications?c=push", {
    method: "POST",
    headers: { "Content-Type": "application/json", Authorization: "Key " + env.ONESIGNAL_API_KEY },
    body: JSON.stringify({
      app_id: ONESIGNAL_APP_ID, target_channel: "push", included_segments: ["Total Subscriptions"],
      headings: { en: "Kora247", ar: "Kora247" }, contents: { en: text, ar: text }, url: url || SITE + "/live.html",
    }),
  });
  return { status: r.status };
}

function isWatchedPlayer(name) { return WATCH_PLAYERS.some((re) => re.test(name || "")); }

// look at live fixtures (with events) and send pushes for NEW goals / full time
async function notify(env, liveResponse, prevState) {
  const state = prevState || {};
  const sent = [];
  for (const f of liveResponse) {
    const id = f.fixture.id;
    const home = f.teams.home.name, away = f.teams.away.name;
    const watched = WATCH_TEAMS.has(home) || WATCH_TEAMS.has(away);
    const st = state[id] || { ev: [], done: false, seeded: false };
    const goals = (f.events || []).filter((e) => e.type === "Goal" && e.detail !== "Missed Penalty");
    const score = `${ar(home)} ${f.goals.home ?? 0}-${f.goals.away ?? 0} ${ar(away)}`;
    for (const e of goals) {
      const key = `${e.time.elapsed}:${e.time.extra || 0}:${e.player && e.player.id}:${e.detail}`;
      if (st.ev.includes(key)) continue;
      st.ev.push(key);
      if (!st.seeded) continue; // first time we see this fixture: remember existing goals, do not push them
      const star = isWatchedPlayer(e.player && e.player.name);
      if (watched || star) {
        const who = e.player && e.player.name ? e.player.name : "";
        const pen = e.detail === "Penalty" ? " (ركلة جزاء)" : e.detail === "Own Goal" ? " (هدف عكسي)" : "";
        const txt = `⚽ جووول! ${score}${who ? " • " + who : ""}${pen} د${e.time.elapsed}`;
        await push(env, txt); sent.push(txt);
      }
    }
    st.seeded = true;
    state[id] = st;
  }
  return { state, sent };
}

async function finalPush(env, fixtures, state) {
  const sent = [];
  for (const f of fixtures) {
    if (!DONE_ST.has(f.status)) continue;
    const st = state[f.id];
    if (!st || st.done) continue; // only matches we followed live
    st.done = true;
    if (WATCH_TEAMS.has(f.home) || WATCH_TEAMS.has(f.away)) {
      const txt = `🏁 نهاية المباراة: ${ar(f.home)} ${f.gh ?? 0}-${f.ga ?? 0} ${ar(f.away)}`;
      await push(env, txt); sent.push(txt);
    }
  }
  return sent;
}

const TOP = new Set([233, 714, 895, 12, 20, 6, 29, 1, 2, 3, 39, 140, 135, 78, 61, 307, 203, 10]); // leagues shown on live.html
const sig = (d) => JSON.stringify([d.fixtures.map((f) => [f.id, f.status, f.gh, f.ga]), d.egypt_table.map((r) => [r.team, r.p, r.pts])]);

async function refresh(env, minute) {
  // Cloudflare free plan allows ~1000 KV writes a day: write only on a real change or every 3 minutes
  const raw = await env.STATE.get("data");
  const data = raw ? JSON.parse(raw) : { updated: "", errors: {}, fixtures: [], egypt_table: [], egypt_season: 2026, wrote: 0 };
  const oldSig = sig(data);
  const stateRaw = await env.STATE.get("push");
  let pstate = stateRaw ? JSON.parse(stateRaw) : {};
  const now = cairoNow();
  const day = `${now.getUTCFullYear()}-${pad(now.getUTCMonth() + 1)}-${pad(now.getUTCDate())}`;
  const out = { calls: 0, sent: [] };

  // 1) live matches every minute (one call; includes events)
  const live = await api(env, "fixtures?live=all&timezone=Africa/Cairo"); out.calls++;
  data.errors.live = live.errors;
  const liveList = live.response || [];
  const n = await notify(env, liveList, pstate); pstate = n.state; out.sent.push(...n.sent);

  // 2) whole day list every 5 minutes, when the day changed, or right after a followed match left the live list
  const liveIds = new Set(liveList.map((f) => f.fixture.id));
  const justEnded = Object.entries(pstate).some(([id, st]) => !st.done && !liveIds.has(Number(id)));
  let allDay = [];
  if (minute % 5 === 0 || justEnded || !data.fixtures.length || data.day !== day) {
    const d = await api(env, `fixtures?date=${day}&timezone=Africa/Cairo`); out.calls++;
    data.errors.fixtures = d.errors;
    if (d.response) { allDay = d.response.map(mapFixture); data.fixtures = allDay.filter((f) => TOP.has(f.league_id)); data.day = day; }
  }
  // 3) merge fresh live data (shown leagues only) into the stored day list
  const byId = new Map(data.fixtures.map((f) => [f.id, f]));
  for (const f of liveList) { if (TOP.has(f.league.id)) byId.set(f.fixture.id, { ...(byId.get(f.fixture.id) || {}), ...mapFixture(f) }); }
  data.fixtures = [...byId.values()];
  // full-time pushes use the unfiltered list (matches of Egypt / Ahly / Zamalek outside the shown leagues too)
  out.sent.push(...(await finalPush(env, allDay.length ? allDay : data.fixtures, pstate)));
  const keys = Object.keys(pstate); if (keys.length > 60) for (const k of keys.slice(0, keys.length - 60)) delete pstate[k];

  // 4) Egyptian league table every 10 minutes
  if (minute % 10 === 0 || !data.egypt_table.length) {
    const season = now.getUTCMonth() + 1 >= 8 ? now.getUTCFullYear() : now.getUTCFullYear() - 1;
    const t = await api(env, `standings?league=${EGYPT_LEAGUE}&season=${season}`); out.calls++;
    data.errors.standings = t.errors;
    const rows = [];
    for (const lg of t.response || []) for (const grp of lg.league.standings) for (const r of grp) {
      const a = r.all;
      rows.push({ rank: r.rank, team: r.team.name, p: a.played, w: a.win, d: a.draw, l: a.lose, gf: a.goals.for, ga: a.goals.against, gd: r.goalsDiff, pts: r.points });
    }
    if (rows.length) { data.egypt_table = rows; data.egypt_season = season; }
  }
  data.updated = `${day} ${pad(now.getUTCHours())}:${pad(now.getUTCMinutes())}`;
  const nowMs = Date.now();
  if (sig(data) !== oldSig || nowMs - (data.wrote || 0) >= 3 * 60 * 1000) {
    data.wrote = nowMs;
    await env.STATE.put("data", JSON.stringify(data)); out.wroteData = true;
  }
  const newState = JSON.stringify(pstate);
  if (newState !== stateRaw) await env.STATE.put("push", newState);
  return out;
}

const CORS = { "Access-Control-Allow-Origin": "*", "Content-Type": "application/json; charset=utf-8", "Cache-Control": "public, max-age=20" };

export default {
  async scheduled(event, env, ctx) {
    const minute = new Date(event.scheduledTime).getUTCMinutes();
    ctx.waitUntil(refresh(env, minute).catch(async (e) => { await env.STATE.put("lasterror", String(e && e.stack || e)); }));
  },
  async fetch(request, env) {
    const url = new URL(request.url);
    if (request.method === "OPTIONS") return new Response(null, { headers: { ...CORS, "Access-Control-Allow-Methods": "GET" } });
    if (url.pathname === "/status") {
      return new Response(JSON.stringify({ lasterror: await env.STATE.get("lasterror"), hasKey: !!env.API_FOOTBALL_KEY, hasPush: !!env.ONESIGNAL_API_KEY }), { headers: CORS });
    }
    const raw = await env.STATE.get("data");
    return new Response(raw || JSON.stringify({ updated: "", fixtures: [], egypt_table: [] }), { headers: CORS });
  },
};
