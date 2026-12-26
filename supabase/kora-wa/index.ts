// Kora247 WhatsApp bot (owner BOBOS, Dec 2026).
// The user writes first (e.g. «ابدأ»); the bot answers from https://kora247.online/live/wa.json
// (today's matches, the next Egyptian League round, 8 league tables, last 3 news — built by tools/wa_text.py in the live job).
// Max 6 replies per sender per Cairo day (= 3 full requests); the last allowed reply says so.
// Works for any number of business numbers: the reply goes out from the number that received the message.
//
// Meta setup (WhatsApp > Configuration > Webhook):
//   Callback URL: https://jhgowslwawyoiqevhivz.supabase.co/functions/v1/kora-wa
//   Verify token: the value of KORA_WA_VERIFY_TOKEN ; subscribe to "messages".
// Secrets (the owner sets them in Supabase himself — never in code or chat):
//   KORA_WA_VERIFY_TOKEN   any long random text, typed in Meta too
//   KORA_WA_APP_SECRET     Meta app > App settings > Basic > App secret
//   KORA_WA_TOKEN          permanent (system user) token that can send for the numbers
//   KORA_WA_TOKEN_<id>     optional: a separate token for the number with Phone number ID <id>
//   KORA_WA_SALT           optional: any random text, makes the stored sender hash unguessable

import { createClient } from "npm:@supabase/supabase-js@2";

const env = (k: string) => Deno.env.get(k)?.trim() ?? "";
const LIMIT = 6;
// owner's own number (stored only as its hash): no daily limit
const NO_LIMIT = new Set(["98135e63b573f2b15372aea2ece708f7a6ef7ed1d63db9fa7a1207bb1f46deae"]);
const DATA = "https://kora247.online/live/wa.json";

function secretKey(): string {
  const keys = Deno.env.get("SUPABASE_SECRET_KEYS");
  if (keys) {
    try { const k = JSON.parse(keys)["default"]; if (k) return k; } catch { /* fall through */ }
  }
  return Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!;
}

async function hmacHex(secret: string, data: string): Promise<string> {
  const key = await crypto.subtle.importKey("raw", new TextEncoder().encode(secret),
    { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const sig = await crypto.subtle.sign("HMAC", key, new TextEncoder().encode(data));
  return Array.from(new Uint8Array(sig)).map((b) => b.toString(16).padStart(2, "0")).join("");
}

async function validSignature(raw: string, header: string | null): Promise<boolean> {
  // one app per business portfolio: KORA_WA_APP_SECRET, KORA_WA_APP_SECRET_2 ... _9
  if (!header?.startsWith("sha256=")) return false;
  const given = header.slice(7);
  const names = ["KORA_WA_APP_SECRET", ...[2, 3, 4, 5, 6, 7, 8, 9].map((n) => "KORA_WA_APP_SECRET_" + n)];
  for (const name of names) {
    const secret = env(name);
    if (!secret) continue;
    const hex = await hmacHex(secret, raw);
    if (given.length !== hex.length) continue;
    let diff = 0;
    for (let i = 0; i < hex.length; i++) diff |= hex.charCodeAt(i) ^ given.charCodeAt(i);
    if (diff === 0) return true;
  }
  return false;
}

// Menu rows: id, title (≤24 chars), and the number a user can type instead
const LEAGUES: [string, string][] = [
  ["egypt", "جدول الدوري المصري"], ["pl", "جدول الدوري الإنجليزي"], ["laliga", "جدول الدوري الإسباني"],
  ["seriea", "جدول الدوري الإيطالي"], ["bundes", "جدول الدوري الألماني"],
  ["saudi", "جدول الدوري السعودي"], ["turkey", "جدول الدوري التركي"], ["ligue1", "جدول الدوري الفرنسي"],
];
const ROWS: [string, string][] = [["m", "⚽ مباريات النهارده"], ["r", "📅 مواعيد الجولة القادمة"], ["n", "📰 آخر الأخبار"],
  ...LEAGUES.map(([k, t]) => ["t_" + k, t] as [string, string])];
// WhatsApp lists hold 10 rows at most: the 11th choice (French league) is left out of the list and stays available by number and by name
const LIST_ROWS = ROWS.filter(([id]) => id !== "t_ligue1").slice(0, 10);

const MENU_TEXT = "أهلاً بيك في Kora247 ⚽\nاختار من القائمة، أو ابعت رقم الاختيار\nبالعربي أو بالإنجليزي، مثلاً ١ أو 1:\n" +
  ROWS.map(([, t], i) => `${i + 1}. ${t.replace(/^[⚽📰📅]\s/u, "").replace("مواعيد الجولة", "مواعيد مباريات الجولة")}`).join("\n");

const LAST_NOTE = "\n\n👋 ده آخر رد النهارده، نكمّل بكرة إن شاء الله.\nكل الأخبار على مدار الساعة:\nhttps://kora247.online";

function cairoDay(): string {
  return new Intl.DateTimeFormat("en-CA", { timeZone: "Africa/Cairo" }).format(new Date());
}

function choice(msg: any): string | null {
  if (msg?.type === "interactive") return msg?.interactive?.list_reply?.id ?? msg?.interactive?.button_reply?.id ?? null;
  if (msg?.type !== "text") return null;
  const t = String(msg?.text?.body ?? "").replace(/[\u200b-\u200f\u202a-\u202e\u2066-\u2069\u061c\ufeff]/g, "").trim()
    .replace(/[٠-٩]/g, (d) => String("٠١٢٣٤٥٦٧٨٩".indexOf(d)))
    .replace(/[۰-۹]/g, (d) => String("۰۱۲۳۴۵۶۷۸۹".indexOf(d)));
  const n = parseInt(t, 10);
  if (String(n) === t && n >= 1 && n <= ROWS.length) return ROWS[n - 1][0];
  if (/الفرنسي/.test(t)) return "t_ligue1";
  if (/جول[ةه]|(مباري|ماتش|مواعيد).*(الجاي|القادم|المقبل)/.test(t)) return "r";
  if (/مباري|ماتش|مواعيد/.test(t)) return "m";
  if (/خبر|أخبار|اخبار/.test(t)) return "n";
  return null;   // anything else (ابدأ, hi, ...) -> menu
}

// one token per business portfolio: KORA_WA_TOKEN, KORA_WA_TOKEN_2 ... _9 (or KORA_WA_TOKEN_<phone id>).
// The right one for each number is found by trying, then remembered.
const tokenFor = new Map<string, string>();
async function send(phoneId: string, body: unknown): Promise<boolean> {
  const all = [env("KORA_WA_TOKEN_" + phoneId), tokenFor.get(phoneId) ?? "", env("KORA_WA_TOKEN"),
    ...[2, 3, 4, 5, 6, 7, 8, 9].map((n) => env("KORA_WA_TOKEN_" + n))]
    .map((t) => t.replace(/\s+/g, "")).filter((t, i, a) => t && a.indexOf(t) === i);
  if (!all.length) { console.error("no token"); return false; }
  for (const token of all) {
    const res = await fetch(`https://graph.facebook.com/v25.0/${phoneId}/messages`, {
      method: "POST",
      headers: { Authorization: `Bearer ${token}`, "Content-Type": "application/json" },
      body: JSON.stringify(body),
    });
    if (res.ok) { tokenFor.set(phoneId, token); return true; }
    const err = (await res.text()).slice(0, 300);
    // wrong token for this number -> try the next one; any other error -> stop
    if (!/OAuth|permission|does not exist|Unsupported post request|\b(100|190|200|10)\b/.test(err)) {
      console.error("send", res.status, err); return false;
    }
  }
  console.error("send: no token works for number", phoneId);
  return false;
}

function menu(to: string, last: boolean) {
  return {
    messaging_product: "whatsapp", to, type: "interactive",
    interactive: {
      type: "list",
      body: { text: MENU_TEXT + (last ? LAST_NOTE : "") },
      footer: { text: "kora247.online" },
      action: {
        button: "القائمة",
        sections: [{ title: "Kora247", rows: LIST_ROWS.map(([id, title]) => ({ id, title })) }],
      },
    },
  };
}

let cache: { at: number; data: any } | null = null;
async function data(): Promise<any> {
  if (cache && Date.now() - cache.at < 60_000) return cache.data;
  const r = await fetch(DATA + "?t=" + Math.floor(Date.now() / 60_000), { cache: "no-store" });
  if (!r.ok) throw new Error("wa.json " + r.status);
  cache = { at: Date.now(), data: await r.json() };
  return cache.data;
}

async function answer(id: string): Promise<string> {
  const d = await data();
  if (id === "m") return d.matches;
  if (id === "r") return d.round?.text ?? "مواعيد الجولة القادمة لسه ما اتحددتش.\nhttps://kora247.online/league.html";
  if (id === "n") return d.news;
  if (id.startsWith("t_")) {
    const t = d.tables?.[id.slice(2)];
    return t ? t.text : "الجدول ده مش متاح دلوقتي.\nhttps://kora247.online/tables.html";
  }
  return "";
}

Deno.serve(async (req) => {
  const url = new URL(req.url);
  if (req.method === "GET") {
    const token = env("KORA_WA_VERIFY_TOKEN") || env("TOKEN_WA_VERIFY_TOKEN");
    if (token && url.searchParams.get("hub.mode") === "subscribe" && url.searchParams.get("hub.verify_token") === token) {
      return new Response(url.searchParams.get("hub.challenge") ?? "", { status: 200 });
    }
    return new Response("forbidden", { status: 403 });
  }
  if (req.method !== "POST") return new Response("bad request", { status: 405 });

  const raw = await req.text();
  if (!(await validSignature(raw, req.headers.get("x-hub-signature-256")))) {
    console.error("bad signature");
    return new Response("forbidden", { status: 403 });
  }
  let body: any;
  try { body = JSON.parse(raw); } catch { return new Response("ok"); }

  const admin = createClient(env("SUPABASE_URL"), secretKey(), { auth: { persistSession: false } });
  const day = cairoDay();

  for (const entry of body?.entry ?? []) {
    for (const change of entry?.changes ?? []) {
      const phoneId = String(change?.value?.metadata?.phone_number_id ?? "");
      for (const msg of change?.value?.messages ?? []) {
        const from = String(msg?.from ?? "");
        if (!from || !phoneId) continue;
        const hash = await hmacHex(env("KORA_WA_SALT") || "kora247", from);
        const free = NO_LIMIT.has(hash);
        const { data: n, error } = free ? { data: 1, error: null } : await admin.rpc("kora_wa_hit", { p_hash: hash, p_day: day, p_limit: LIMIT });
        if (error) { console.error("kora_wa_hit", error.message); continue; }
        if (n === -1) continue;              // over today's limit: stay silent (costs nothing)
        const last = n === LIMIT;
        const id = choice(msg);
        try {
          if (!id) { await send(phoneId, menu(from, last)); continue; }
          // league table: a picture (tools/table_img.py) with a short caption; the text below stays as the fallback
          if (id === "r" || id.startsWith("t_")) {
            const d = await data(), t = id === "r" ? d.round : d.tables?.[id.slice(2)];   // the round: tools/round_img.py
            if (t?.img && t?.cap && await send(phoneId, { messaging_product: "whatsapp", to: from, type: "image",
              image: { link: t.img, caption: (t.cap + (last ? LAST_NOTE : "")).slice(0, 1000) } })) continue;
          }
          let text = await answer(id);
          if (!text) { await send(phoneId, menu(from, last)); continue; }
          if (last) text += LAST_NOTE;
          await send(phoneId, { messaging_product: "whatsapp", to: from, type: "text",
            text: { body: text.slice(0, 4000), preview_url: false } });
        } catch (e) {
          console.error("answer", String(e));
        }
      }
    }
  }
  return new Response("ok");   // always 200 so Meta does not retry
});
