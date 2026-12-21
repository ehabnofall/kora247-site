// Kora247 matches: today's important football, plus Al Ahly on the Lock Screen.
const LIVE = "https://jhgowslwawyoiqevhivz.supabase.co/functions/v1/kora-live";
const SITE = "https://kora247.online/live/data.json";
const PAGE = "https://kora247.online/live.html";
const LOGO = "https://kora247.online/assets/logo-clear.png";
const crestUrl = slug => "https://kora247.online/assets/clubs/" + slug + ".png";
// Leagues that matter, the first is the most important.
const LEAGUES = [233, 714, 895, 12, 20, 6, 1, 2, 39, 140, 135, 78, 61, 3, 307, 203, 48, 45, 143, 137, 81, 66, 29];
const AHLY = "Al Ahly";
const LIVE_ST = ["1H", "HT", "2H", "ET", "BT", "P", "LIVE", "INT", "SUSP"], DONE_ST = ["FT", "AET", "PEN", "AWD", "WO"], OFF_ST = ["PST", "CANC", "ABD"];
const INK = "#F4F4F5", GRAY = "#F4F4F5B3", CARD = "#FFFFFF17", RED = "#C8191E";
const FULL = { maxWidth: "infinity", maxHeight: "infinity" };

const FORMATS = new Map(), formatOf = (locale, options) => { const key = locale + JSON.stringify(options); if (!FORMATS.has(key)) FORMATS.set(key, new Intl.DateTimeFormat(locale, options)); return FORMATS.get(key); };
// A Cairo wall-clock time ("2026-12-21", "22:00") as ms.
const cairoMs = (date, time) => {
  const m = /^(\d{4})-(\d{2})-(\d{2})/.exec(date || ""), c = /^(\d{1,2}):(\d{2})/.exec(time || "");
  if (!m || !c) return null;
  const wall = Date.UTC(+m[1], +m[2] - 1, +m[3], +c[1], +c[2]), p = {};
  for (const { type, value } of formatOf("en-US", { timeZone: "Africa/Cairo", hourCycle: "h23", year: "numeric", month: "numeric", day: "numeric", hour: "numeric", minute: "numeric" }).formatToParts(new Date(wall))) p[type] = +value;
  return wall - (Date.UTC(p.year, p.month - 1, p.day, p.hour, p.minute) - wall);
};
const partsAt = (ms, ctx, options) => { const p = {}; for (const { type, value } of formatOf("en-US", { timeZone: ctx.timeZone, ...options }).formatToParts(new Date(ms))) p[type] = value; return p; };
const clock = (ms, ctx) => { const h12 = ctx.units?.hours !== 24, p = partsAt(ms, ctx, { hour: "numeric", minute: "2-digit", hourCycle: h12 ? "h12" : "h23" }); return { time: p.hour + ":" + p.minute, half: h12 ? p.dayPeriod || "" : "" }; };
const dayText = (ms, ctx, order) => { const p = partsAt(ms, ctx, { weekday: "short", day: "numeric", month: "short" }); return order === "us" ? p.weekday + ", " + p.month + " " + p.day : p.weekday + " " + p.day + " " + p.month; };
const stateOf = (m, now) => LIVE_ST.includes(m.st) ? "live" : DONE_ST.includes(m.st) ? "done" : OFF_ST.includes(m.st) ? "off" : m.ts && now >= m.ts ? "started" : "next";
const num = v => (typeof v === "number" ? v : 0);

const getJson = async (url, name) => { const r = await fetch(url); if (!r.ok) throw new Error("HTTP " + r.status + " for " + name + ": " + (await r.text()).slice(0, 200)); return r.json(); };
const short = name => String(name || "").replace(/\s(SC|FC|Club)$/i, "");

// What the Lock Screen says of Al Ahly: today's match with its score, else the next one.
const ahlyOf = ctx => {
  const a = ctx.state.ahly, n = ctx.state.next, use = a && ctx.now < num(a.ts) + 12 * 3600000 ? a : n && num(n.ts) > ctx.now - 3 * 3600000 ? n : null;
  if (!use || !use.ts) return null;
  const kind = stateOf(use, ctx.now), c = clock(use.ts, ctx), score = num(use.us) + "–" + num(use.them);
  return { kind, home: use.home, opp: use.opp, one: use.opp.split(" ")[0], score, day: partsAt(use.ts, ctx, { weekday: "short" }).weekday,
    hour: c.time.replace(/^(\d+):00$/, c.half ? "$1" : "$1:00") + (c.half ? " " + c.half : ""), when: dayText(use.ts, ctx) + ", " + c.time + (c.half ? " " + c.half : ""),
    min: use.st === "HT" ? "HT" : use.el ? use.el + "'" : "Live" };
};

const t = (s, font, weight, o = {}) => Text(String(s), { font, weight, color: INK, lineLimit: 1, ...o });

// A crest, or the first letter of the club when we have no picture.
const crest = (slug, name, size) => slug
  ? Image(crestUrl(slug), { mode: "fit", media: true, width: size, height: size, label: name })
  : ZStack({ width: size, height: size, label: name }, Circle({ fill: "#FFFFFF26", width: size, height: size }), t(String(name).replace(/^ال/, "").slice(0, 1), size > 34 ? 20 : 13, "bold"));

// The middle of a match: the score or the time (away stands left, home right, as in Arabic) and the state under it.
const middle = (m, ctx) => {
  const k = stateOf(m, ctx.now), c = m.ts ? clock(m.ts, ctx) : { time: m.time || "–", half: "" }, scored = k === "live" || k === "done";
  return { big: scored ? num(m.ga) + " - " + num(m.gh) : k === "off" ? "–" : c.time, live: k === "live",
    small: k === "live" ? (m.st === "HT" ? "HT" : m.st === "P" ? "PEN" : m.el ? m.el + "'" : "LIVE") : k === "done" ? "FT" : k === "off" ? "مؤجلة" : k === "started" ? "بدأت" : c.half, chip: k !== "next" };
};
const stateChip = (x, font = 13) => x.small
  ? t(x.small, font, "semibold", { height: 18, padding: { horizontal: x.chip ? 7 : 0 }, background: x.live ? RED : x.chip ? "#1B1B1D" : "clear", cornerRadius: 6, color: x.chip ? "#FFFFFF" : GRAY })
  : null;
// Both crests stand at the same height, also when 1 of the names needs a second line.
const side = (name, slug, size, font, gap, lines) => VStack({ spacing: gap, maxWidth: "infinity", height: size + gap + (lines > 1 ? 44 : 18), frameAlign: "top" }, crest(slug, name, size), t(name, font, "semibold", lines > 1 ? { lineLimit: 2, textAlign: "center" } : { minScale: 0.85 }));
const card = (m, ctx, h, size, big, font, gap) => { const x = middle(m, ctx), lines = h > 80 && big > 30 && Math.max(m.a.length, m.h.length) > 11 ? 2 : 1; if ((m.a + " " + m.h).split(" ").some(w => w.length > 8)) font = 13;   // a long word stays whole
  return Link(PAGE, HStack({ spacing: 2, height: h, maxWidth: "infinity", padding: { horizontal: 4 }, background: CARD, cornerRadius: 16 },
    side(m.a, m.ac, size, font, gap, lines), VStack({ spacing: 2, width: big > 30 ? 100 : 84 }, t(x.big, big, "bold", { minScale: 0.7, accentable: true, contentTransition: "numericText" }), stateChip(x)), side(m.h, m.hc, size, font, gap, lines))); };

// The red card: the countdown to the next kick-off, what is on now, or the end of the day.
const footer = (ctx, h, font) => {
  const all = ctx.state.matches || [], on = all.filter(m => stateOf(m, ctx.now) === "live"), next = all.filter(m => stateOf(m, ctx.now) === "next" && m.ts).sort((a, b) => a.ts - b.ts)[0], a = ahlyOf(ctx);
  const top = o => t(o, (font > 17 ? 17 : 15), "semibold", { minScale: 0.8 }), line = m => t(m.h + " - " + m.a, font, "bold", { minScale: 0.7 });
  const body = next && !on.length ? [HStack({ spacing: 5 }, Text({ date: next.ts, style: "timer", font: (font > 17 ? 17 : 15), weight: "bold", monospacedDigit: true, color: INK, fixedSize: true }), top(all.some(m => stateOf(m, ctx.now) === "done") ? "المباراة القادمة بعد" : "أول مباراة بعد")), line(next)]
    : on.length ? [top(on.length > 1 ? "مباشر الآن : " + on.length + " مباريات" : "مباشر الآن"), line(on[0])]
    : [top("انتهت مباريات اليوم"), t(a && a.kind === "next" ? "الأهلي القادمة : " + a.when : "مباريات جديدة غدًا", font, "bold", { minScale: 0.7 })];
  return VStack({ spacing: 4, height: h, maxWidth: "infinity", background: "#8A1F1F", cornerRadius: 16, border: { color: "#C2413F", width: 1 }, padding: { horizontal: 12 } }, body);
};

const header = (ctx, h, logo, pages) => HStack({ spacing: 0, height: h, maxWidth: "infinity" },
  Image(LOGO, { mode: "fit", media: true, width: Math.round(logo * 2.6), height: logo, label: "Kora247" }), Spacer({ minLength: 4 }),
  t(dayText(ctx.state.day || ctx.now, ctx, "us"), 15, "semibold", { color: GRAY, fixedSize: true }),
  pages > 1 ? Button({ action: "more" }, Icon("caret-right", { label: "More matches", font: 17, weight: "semibold", color: INK, width: 32, height: 32 })) : null,
  Button({ action: "refresh" }, Icon("arrow-clockwise", { label: "Refresh", font: 17, color: GRAY, width: 32, height: 32, frameAlign: "trailing" })));

// No important match today, or no data yet.
const empty = ctx => { const a = ahlyOf(ctx), soon = a && a.kind === "next", big = ctx.family === "small" ? 34 : 28;
  return VStack({ spacing: 4, ...FULL }, Icon("soccer-ball", { font: big, style: "duotone", color: INK, fill: RED }),
    t(ctx.state.loaded ? "لا مباريات اليوم" : "لحظات", 13, "semibold"),
    soon ? t("Ahly " + (a.home ? "v " : "@ ") + a.one, 13, "semibold", { minScale: 0.8 }) : null, soon ? t(a.day + " " + a.hour, 13, "regular", { color: GRAY }) : null); };

widget = {
  layout: 2,
  refreshMinutes: 10,
  initialState: { matches: [], next: null, ahly: null, day: 0, loaded: 0, page: 0 },
  async load(ctx) {
    const [live, site] = await Promise.all([getJson(LIVE, "live scores").catch(e => ({ failed: e })), getJson(SITE, "site data").catch(e => ({ failed: e }))]);
    // The live function can stand still on an older copy: take it only if it is as new as the site's own file.
    const ok = d => Array.isArray(d?.fixtures) && d.fixtures.length > 0, from = ok(live) && (!ok(site) || String(live.updated || "") >= String(site.updated || "")) ? live : site;
    if (!Array.isArray(from?.fixtures)) throw live?.failed || site?.failed || new Error("no fixtures in the reply");
    const names = site?.names || {}, crests = site?.crests || {}, date = String(from.updated || site?.updated || "").slice(0, 10);
    const rows = from.fixtures.filter(f => f && f.home && f.away).map(f => ({ id: f.id, lg: LEAGUES.indexOf(f.league_id), ts: cairoMs(date, f.time), time: String(f.time || ""), st: String(f.status || "NS"), el: num(f.elapsed), gh: num(f.gh), ga: num(f.ga), hn: String(f.home), an: String(f.away) }));
    ctx.state.matches = rows.filter(m => m.lg >= 0).map(({ hn, an, ...m }) => ({ ...m, h: String(names[hn] || hn), a: String(names[an] || an), hc: crests[hn] || "", ac: crests[an] || "" })).sort((x, y) => x.lg - y.lg || num(x.ts) - num(y.ts)).slice(0, 24);
    const m = rows.find(r => r.hn === AHLY || r.an === AHLY), home = m?.hn === AHLY, n = site?.next;
    ctx.state.ahly = m ? { ts: m.ts, st: m.st, el: m.el, home, opp: short(home ? m.an : m.hn), us: home ? m.gh : m.ga, them: home ? m.ga : m.gh } : null;
    if (n && typeof n.ts === "number") ctx.state.next = { ts: n.ts * 1000, st: String(n.status || "NS"), el: 0, home: !!n.is_home, opp: short(n.opponent), us: 0, them: 0 };
    // The date over the matches is the day of the matches in Cairo, not the day of the phone.
    ctx.state.day = cairoMs(date, "14:00") || 0;
    ctx.state.loaded = ctx.now;
  },
  // A new picture at each kick-off, so that the countdown moves on to the next match.
  timeline(ctx) {
    const at = [...new Set([...(ctx.state.matches || []).map(m => m.ts), ctx.state.next?.ts].filter(x => x && x > ctx.now))].sort((a, b) => a - b).slice(0, 8);
    return at.map(x => ({ at: x + 1000, state: {} }));
  },
  relevantNow(ctx) { return (ctx.state.matches || []).some(m => stateOf(m, ctx.now) === "live"); },
  actions: {
    async refresh(ctx) { await widget.load(ctx); },
    more(ctx) { ctx.state.page = (num(ctx.state.page) + 1) % 24; },
  },
  leftOut: { small: ["refresh"] },
  render(ctx) {
    const f = ctx.family, per = { small: 1, medium: 1 }[f] || 3, rank = { live: 0, started: 1, next: 1, done: 2, off: 3 };
    const all = [...(ctx.state.matches || [])].sort((a, b) => rank[stateOf(a, ctx.now)] - rank[stateOf(b, ctx.now)] || a.lg - b.lg || num(a.ts) - num(b.ts));
    const pages = Math.max(1, Math.ceil(all.length / per)), page = num(ctx.state.page) % pages, shown = all.slice(page * per, page * per + per);
    const root = { containerBackground: { linear: ["#1B1B1D", "#5E1614"], from: "top", to: "bottom" }, tint: RED, color: INK, lineGap: 3, ...FULL };
    if (f === "small") {
      if (!shown.length) return VStack({ ...root, padding: 4 }, empty(ctx));
      const m = shown[0], x = middle(m, ctx);
      const k = stateOf(m, ctx.now), scored = k === "live" || k === "done";
      const line = (name, slug, goals) => HStack({ spacing: 6, height: 34, maxWidth: "infinity" }, crest(slug, name, 26), t(name, 13, "semibold", { lineLimit: 2, minScale: 0.8, maxWidth: "infinity", frameAlign: "leading" }), scored ? t(goals, 28, "bold", { accentable: true, contentTransition: "numericText", fixedSize: true }) : null);
      return VStack({ ...root, spacing: 0, padding: 4 }, line(m.h, m.hc, m.gh), line(m.a, m.ac, m.ga), Spacer({ minLength: 0 }),
        HStack({ spacing: 4, height: 52, align: "bottom" }, VStack({ align: "leading", spacing: 0, height: 52, maxWidth: "infinity", frameAlign: "bottomLeading" }, scored ? null : t(x.big, 28, "bold", { minScale: 0.7, accentable: true }), stateChip(x)),
          pages > 1 ? Button({ action: "more" }, Icon("caret-right", { label: "Next match", font: 17, weight: "semibold", color: INK, width: 32, height: 32, frameAlign: "bottomTrailing" })) : null));
    }
    if (f === "medium") {
      return VStack({ ...root, spacing: 4 }, header(ctx, 32, 28, pages), shown.length ? card(shown[0], ctx, 94, 40, 34, 15, 4) : empty(ctx));
    }
    const H = ctx.height - 32, xl = f === "extraLarge", wide = f === "extraWide", head = xl ? 44 : 36, gap = 8;
    if (!shown.length) { const a = ahlyOf(ctx), soon = a && a.kind === "next";
      return VStack({ ...root, spacing: gap }, header(ctx, head, head - 4, 1),
        VStack({ spacing: 12, ...FULL, background: CARD, cornerRadius: 16, padding: 16 }, Icon("soccer-ball", { font: xl ? 120 : 64, style: "duotone", color: INK, fill: RED }), t(ctx.state.loaded ? "لا توجد مباريات مهمة اليوم" : "المباريات في الطريق", 20, "bold", { lineLimit: 2, textAlign: "center" })),
        VStack({ spacing: 6, height: 92, maxWidth: "infinity", background: "#8A1F1F", cornerRadius: 16, border: { color: "#C2413F", width: 1 }, padding: { horizontal: 12 } }, t("مباراة الأهلي القادمة", 15, "semibold"), t(soon ? a.opp : "قريبًا", 17, "bold", { minScale: 0.8 }), soon ? t(a.when, 15, "semibold", { minScale: 0.9 }) : null)); }
    const foot = xl ? 92 : 58, room = H - head - gap * (wide ? 1 : 2) - (wide ? 0 : foot), h = Math.floor((room - gap * 2) / 3);
    const cards = VStack({ spacing: gap, ...FULL, frameAlign: "top" }, shown.map(m => card(m, ctx, h, xl ? 44 : 28, xl ? 34 : 28, xl ? 15 : 13, xl ? 6 : 2)));
    if (wide) { const a = ahlyOf(ctx);
      return VStack({ ...root, spacing: gap }, header(ctx, head, head - 4, pages), HStack({ spacing: 32, ...FULL }, cards, VStack({ spacing: gap, ...FULL }, footer(ctx, Math.floor((room - gap) / 2), 20),
        VStack({ spacing: 6, height: Math.floor((room - gap) / 2), maxWidth: "infinity", background: CARD, cornerRadius: 16, padding: 12 }, t("Al Ahly", 17, "semibold"), t(a ? (a.home ? "vs " : "at ") + a.opp : "Next match soon", 20, "bold", { minScale: 0.7 }), t(a ? (a.kind === "live" ? a.score + "  " + a.min : a.kind === "done" ? "FT " + a.score : a.when) : " ", 15, "regular", { color: GRAY }))))); }
    return VStack({ ...root, spacing: gap }, header(ctx, head, head - 4, pages), cards, footer(ctx, foot, xl ? 20 : 17));
  },
  extraWide: ctx => widget.render(ctx),
  lockScreen: {
    rectangular: ctx => { const a = ahlyOf(ctx), line = (s, o) => Text(s, { font: 15, lineLimit: 1, minScale: 0.7, ...o });
      return VStack({ align: "leading", spacing: 0, maxWidth: "infinity", frameAlign: "leading" }, line("Al Ahly SC", { weight: "semibold" }),
        a ? HStack({ spacing: 4 }, Icon(a.home ? "house" : "airplane-tilt", { font: 14, style: "fill", label: a.home ? "Home against" : "Away at" }), line(a.opp)) : line("Next match soon"),
        line(!a ? "Kora247" : a.kind === "live" ? a.score + "  " + a.min : a.kind === "done" ? "FT  " + a.score : a.kind === "started" ? "Kicked off" : a.when, { weight: a && a.kind === "live" ? "semibold" : "regular", monospacedDigit: true })); },
    circular: ctx => { const a = ahlyOf(ctx), line = (s, font, weight) => Text(s, { font, weight, lineLimit: 1, minScale: 0.6 });
      return VStack({ spacing: 0 }, line("Ahly", 12, "semibold"), line(!a ? "–" : a.kind === "live" || a.kind === "done" ? a.score : a.kind === "started" ? "On" : a.day, 17, "bold"), line(!a ? "soon" : a.kind === "live" ? a.min : a.kind === "done" ? "FT" : a.hour, 12, "medium")); },
    inline: ctx => { const a = ahlyOf(ctx); if (!a) return Text("Al Ahly: next soon");
      const base = a.kind === "live" || a.kind === "done" ? "Ahly " + a.score + " " + a.one.slice(0, 9) + " " + (a.kind === "done" ? "FT" : a.min) : "Ahly " + (a.home ? "v " : "@ ") + a.one.slice(0, 9) + " " + a.day, full = base + " " + a.hour.replace(" ", "");
      return Text(a.kind === "next" && full.length <= 24 ? full : base); },
  },
};
