package online.kora247.app;

import android.app.AlarmManager; import android.app.PendingIntent; import android.appwidget.AppWidgetManager; import android.appwidget.AppWidgetProvider;
import android.content.ComponentName; import android.content.Context; import android.content.Intent;
import android.graphics.*; import android.net.Uri; import android.os.Bundle; import android.os.SystemClock; import android.view.View; import android.widget.RemoteViews;
import org.json.*; import java.io.*; import java.net.HttpURLConnection; import java.net.URL; import java.text.SimpleDateFormat; import java.util.*;

/** Home-screen widget: today's top matches. Every number comes from the site's own live files. */
public class MatchesWidget extends AppWidgetProvider {
  static final String TICK = "online.kora247.app.TICK", SITE = "https://kora247.online";
  static final String LIVE = "https://jhgowslwawyoiqevhivz.supabase.co/functions/v1/kora-live";
  static final List<String> ON = Arrays.asList("1H","HT","2H","ET","BT","P","LIVE","INT","SUSP"), DONE = Arrays.asList("FT","AET","PEN");
  /** order of importance: same competitions as the site's live page */
  static final int[] TOP = {233,714,895,12,20,6,29,1,2,3,39,140,135,78,61,307,48,45,143,137,81,66,203};

  static class Match { long id, ts, end; String home, away, hc, ac, st; int gh, ga, min, rank; boolean mine; boolean live() { return ON.contains(st); } boolean done() { return DONE.contains(st); } }

  @Override public void onUpdate(Context c, AppWidgetManager m, int[] ids) { refresh(c); }
  @Override public void onAppWidgetOptionsChanged(Context c, AppWidgetManager m, int id, Bundle o) { refresh(c); }
  static AlarmManager alarm(Context c) { return (AlarmManager) c.getSystemService(Context.ALARM_SERVICE); }
  static PendingIntent tick(Context c, int n) { return PendingIntent.getBroadcast(c, n, new Intent(c, Tick.class).setAction(TICK + n), PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE); }
  static void later(Context c, long ms) { alarm(c).set(AlarmManager.RTC, System.currentTimeMillis() + ms, tick(c, 1)); }

  void refresh(Context ctx) {
    final Context c = ctx.getApplicationContext(); final PendingResult r = goAsync();
    new Thread(() -> { try { work(c); } catch (Throwable t) { android.util.Log.e("Kora247", "widget", t); } finally { if (r != null) r.finish(); } }).start();
  }

  static void work(Context c) {
    AppWidgetManager m = AppWidgetManager.getInstance(c); int[] ids = m.getAppWidgetIds(new ComponentName(c, MatchesWidget.class));
    List<String> my = Prefs.clubs(c); if (ids.length == 0 && my.isEmpty()) return;
    File cache = new File(c.getFilesDir(), "live.json"); List<Match> list = null; boolean fresh = false;
    try { String s = get(SITE + "/live/data.json?t=" + System.currentTimeMillis()); JSONObject d = new JSONObject(s);
      try { JSONObject k = new JSONObject(get(LIVE)); if ("api".equals(k.optString("source")) && k.optJSONArray("fixtures") != null && k.getJSONArray("fixtures").length() > 0 && k.optString("updated").compareTo(d.optString("updated")) >= 0) { d.put("fixtures", k.get("fixtures")); d.put("updated", k.get("updated")); } } catch (Exception e) { /* the site's file is enough */ }
      list = parse(c, d, my); fresh = true; try (FileOutputStream o = new FileOutputStream(cache)) { o.write(d.toString().getBytes("UTF-8")); }
    } catch (Exception e) { try { list = parse(c, new JSONObject(read(new FileInputStream(cache))), my); } catch (Exception x) { /* first run with no network */ } }
    // screen on: every minute while a match is played; otherwise at the next kick-off or in 20 minutes. RTC (no wake-up): costs nothing while the phone sleeps
    long now = System.currentTimeMillis(), next = now + (fresh ? 20 : 3) * 60000L;
    if (list != null) for (Match x : list) { if (x.live()) next = Math.min(next, now + 60000L); else if (!x.done() && x.ts > now) next = Math.min(next, x.ts + 45000L); else if (!x.done() && now - x.ts < 1800000L) next = Math.min(next, now + 60000L); }
    alarm(c).set(AlarmManager.RTC, next, tick(c, 1));
    // my clubs: also wake up for their kick-off, and about every 10 minutes while they play, so the lock screen is right even on a sleeping phone
    long wake = 0; if (list != null && !my.isEmpty() && Prefs.lock(c)) for (Match x : list) { if (!x.mine || x.done()) continue; long w = x.live() || (x.ts <= now && now - x.ts < 1800000L) ? now + 600000L : x.ts > now ? x.ts + 60000L : 0; if (w > 0 && (wake == 0 || w < wake)) wake = w; }
    if (wake > 0) { if (android.os.Build.VERSION.SDK_INT >= 23) alarm(c).setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, wake, tick(c, 2)); else alarm(c).set(AlarmManager.RTC_WAKEUP, wake, tick(c, 2)); } else alarm(c).cancel(tick(c, 2));
    try { LockScore.show(c, list, now); } catch (Exception e) { android.util.Log.e("Kora247", "lock", e); }
    for (int id : ids) { Bundle o = m.getAppWidgetOptions(id);
      int w = o.getInt(AppWidgetManager.OPTION_APPWIDGET_MIN_WIDTH, 320), h = o.getInt(AppWidgetManager.OPTION_APPWIDGET_MAX_HEIGHT, 200);
      m.updateAppWidget(id, build(c, list, w <= 0 ? 320 : w, h <= 0 ? 200 : h)); }
  }

  static List<Match> parse(Context c, JSONObject d, List<String> my) throws Exception { heads(d);
    JSONObject ended = d.optJSONObject("ended"), names = d.optJSONObject("names"), crests = d.optJSONObject("crests"); if (names == null) names = new JSONObject(); if (crests == null) crests = new JSONObject();
    JSONObject own = d.optJSONObject("own");   // {match id: [home club, away club]}: the site says which clubs can be followed, so a new club needs no new app (BOBOS 1 Jan 2027)
    SimpleDateFormat f = new SimpleDateFormat("yyyy-MM-dd HH:mm", Locale.US); f.setTimeZone(TimeZone.getTimeZone("Africa/Cairo"));
    String day = d.getString("updated").substring(0, 10); JSONArray a = d.getJSONArray("fixtures"); List<Match> l = new ArrayList<>();
    for (int i = 0; i < a.length(); i++) { JSONObject x = a.getJSONObject(i); int rank = -1, lid = x.optInt("league_id");
      for (int q = 0; q < TOP.length; q++) if (TOP[q] == lid) rank = q;
      String h = x.optString("home"), w = x.optString("away"), st = x.optString("status");
      JSONArray of = own == null ? null : own.optJSONArray("" + x.optLong("id"));
      if ((lid == 10 && (h + w).matches(".*U\\d\\d.*")) || (rank < 0 && of == null) || "PST".equals(st) || "CANC".equals(st)) continue;
      if (h.equals("Al Ahly") || w.equals("Al Ahly") || h.equals("Zamalek SC") || w.equals("Zamalek SC")) rank = -10; else if (h.equals("Egypt") || w.equals("Egypt")) rank = -9; else if (h.equals("Pyramids FC") || w.equals("Pyramids FC")) rank = -5;
      boolean egy = lid == 233 || lid == 714 || lid == 895 || lid == 12 || lid == 20 || lid == 6 || lid == 29 || lid == 1 || lid == 10; String sh = egy ? Prefs.SLUG.get(h) : null, sw = egy ? Prefs.SLUG.get(w) : null;
      if (of != null) { sh = of.optString(0); sw = of.optString(1); }   // "" = a club nobody can follow
      int k1 = sh == null ? -1 : my.indexOf(sh), k2 = sw == null ? -1 : my.indexOf(sw), k = k1 < 0 ? k2 : k2 < 0 ? k1 : Math.min(k1, k2); if (k >= 0) rank = -100 + k; else if (rank < 0 && rank > -5) continue;   // my clubs come first
      Match m = new Match(); m.mine = k >= 0; m.id = x.optLong("id"); m.st = st; m.rank = rank; m.gh = x.optInt("gh"); m.ga = x.optInt("ga"); m.min = x.optInt("elapsed");
      m.home = names.optString(h, h); m.away = names.optString(w, w); JSONObject sn = d.optJSONObject("short");   // a long club name is written short here (site: tools/short_names.py, BOBOS 28 Dec)
      if (sn != null) { String a1 = sn.optString(h, m.home), a2 = sn.optString(w, m.away); if (!a1.equals(a2)) { m.home = a1; m.away = a2; } }
      if (En.on(c)) { m.home = En.club(h); m.away = En.club(w); }
      m.hc = crests.optString(h, ""); m.ac = crests.optString(w, "");
      try { m.ts = f.parse(day + " " + x.optString("time")).getTime(); } catch (Exception e) { m.ts = 0; } m.end = ended == null ? 0 : ended.optLong("" + m.id) * 1000; if (m.end == 0) m.end = m.ts + 115 * 60000L; l.add(m); }
    return l;
  }

  /** the n most important, then in play first, coming next, finished last: the last one to finish on top (BOBOS) */
  static List<Match> pick(List<Match> all, int n) {
    List<Match> l = new ArrayList<>(all); Collections.sort(l, (a, b) -> a.rank != b.rank ? a.rank - b.rank : Long.compare(a.ts, b.ts));
    if (l.size() > n) l = new ArrayList<>(l.subList(0, n));
    Collections.sort(l, (a, b) -> { int x = a.live() ? 0 : a.done() ? 2 : 1, y = b.live() ? 0 : b.done() ? 2 : 1; return x != y ? x - y : x == 2 && a.end != b.end ? Long.compare(b.end, a.end) : a.ts != b.ts ? Long.compare(a.ts, b.ts) : a.rank - b.rank; });
    return l;
  }

  static RemoteViews build(Context c, List<Match> all, int w, int h) {
    RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.widget); v.removeAllViews(R.id.rows);
    int n = Math.max(1, Math.min(6, (h - 52) / 46)); List<Match> l = all == null ? new ArrayList<>() : pick(all, n);
    float rowH = Math.min(Math.max(76f, w * .22f), (h - 52f) / Math.max(1, l.isEmpty() ? 1 : Math.max(l.size(), Math.min(n, 2)))); long now = System.currentTimeMillis();
    Match next = null; boolean live = false; for (Match x : l) { live |= x.live(); if (!x.done() && !x.live() && x.ts > now && (next == null || x.ts < next.ts)) next = x; }
    boolean count = !live && next != null && next.ts - now < 24 * 3600000L;
    v.setImageViewBitmap(R.id.head, text(c, count ? En.s(c, HEAD[1], "First match in") : En.s(c, HEAD[0], "Today's matches"), 18, Color.WHITE));
    v.setViewVisibility(R.id.clock, count ? View.VISIBLE : View.GONE);
    if (count) { v.setChronometer(R.id.clock, SystemClock.elapsedRealtime() + (next.ts - now), null, true); if (android.os.Build.VERSION.SDK_INT >= 24) v.setChronometerCountDown(R.id.clock, true); }
    for (Match x : l) { RemoteViews r = new RemoteViews(c.getPackageName(), R.layout.row);
      r.setImageViewBitmap(R.id.pic, row(c, x, w - 20, rowH)); r.setContentDescription(R.id.pic, x.home + " " + (x.live() || x.done() ? x.gh + " - " + x.ga : "") + " " + x.away);
      v.addView(R.id.rows, r); }
    if (l.isEmpty()) { RemoteViews r = new RemoteViews(c.getPackageName(), R.layout.row); r.setImageViewBitmap(R.id.pic, text(c, all == null ? En.s(c, "افتح الإنترنت لتظهر المباريات", "Go online to see the matches") : En.s(c, "لا توجد مباريات مهمة اليوم", "No big matches today"), 17, Color.WHITE)); v.addView(R.id.rows, r); }
    Intent i = new Intent(Intent.ACTION_VIEW, Uri.parse(SITE + "/m/?a=3#matches"), c, MainActivity.class);
    v.setOnClickPendingIntent(R.id.root, PendingIntent.getActivity(c, 2, i, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE));
    return v;
  }

  /** the titles come from the site (live/data.json "widget": [today, before the first match]), so a new wording needs no new app */
  static String[] HEAD = {"مباريات اليوم", "أول مباراة بعد"};
  static void heads(JSONObject d) { JSONArray a = d.optJSONArray("widget"); if (a != null) for (int i = 0; i < 2; i++) { String s = a.optString(i).trim(); if (!s.isEmpty() && s.length() <= 24) HEAD[i] = s; } }
  static final Map<String, Typeface> TF = new HashMap<>();
  static Typeface tf(Context c, String n) { Typeface t = TF.get(n); if (t == null) { t = Typeface.createFromAsset(c.getAssets(), "cairo-" + n + ".ttf"); TF.put(n, t); } return t; }
  /** Arabic words in the Arabic font, everything else in the Latin one (the Arabic file has no Latin letters) */
  static Typeface face(Context c, String s, String w) { return tf(c, (s != null && s.matches("(?s).*[\\u0600-\\u06FF].*") ? "arabic-" : "latin-") + w); }
  static float px(Context c) { return Math.min(3f, c.getResources().getDisplayMetrics().density); }

  static Bitmap text(Context c, String s, float dp, int col) { float d = px(c); Paint p = new Paint(Paint.ANTI_ALIAS_FLAG); p.setTypeface(face(c, s, "900")); p.setTextSize(dp * d); p.setColor(col);
    Bitmap b = Bitmap.createBitmap((int) Math.ceil(p.measureText(s)) + 4, (int) (36 * d), Bitmap.Config.ARGB_8888); new Canvas(b).drawText(s, 2, 18 * d - (p.ascent() + p.descent()) / 2, p); return b; }

  static Bitmap row(Context c, Match m, float wd, float hd) {
    if (En.on(c)) { Match o = m; m = new Match(); m.id = o.id; m.ts = o.ts; m.st = o.st; m.min = o.min; m.home = o.away; m.away = o.home; m.hc = o.ac; m.ac = o.hc; m.gh = o.ga; m.ga = o.gh; }   // English reads from the left: the home club stands there
    float d = px(c); int W = (int) (wd * d), H = (int) (hd * d); Bitmap b = Bitmap.createBitmap(W, H, Bitmap.Config.ARGB_8888); Canvas k = new Canvas(b); Paint p = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.FILTER_BITMAP_FLAG);
    float g = Math.max(1, Math.min(2.1f, Math.min(hd / 60, wd / 300))); d *= g; hd /= g;   // a tablet's wide row: everything grows with it
    float gap = 2.5f * d; RectF box = new RectF(0, gap, W, H - gap); p.setColor(m.live() ? 0x33FFFFFF : 0x1FFFFFFF); k.drawRoundRect(box, 13 * d, 13 * d, p);
    if (m.live()) { p.setStyle(Paint.Style.STROKE); p.setStrokeWidth(1.3f * d); p.setColor(0xAA22E55C); box.inset(d, d); k.drawRoundRect(box, 12 * d, 12 * d, p); p.setStyle(Paint.Style.FILL); }
    float cx = W / 2f, cy = H / 2f, mid = 43 * d, cr = Math.min(hd - 14, 34) * d;
    crest(c, k, p, m.hc, W - 8 * d - cr, cy - cr / 2, cr); crest(c, k, p, m.ac, 8 * d, cy - cr / 2, cr);         // home on the right, as on the site
    float room = cx - mid - 8 * d - cr - 6 * d;
    name(c, k, p, m.home, cx + mid + room / 2, cy, room, d); name(c, k, p, m.away, cx - mid - room / 2, cy, room, d);
    p.setTextAlign(Paint.Align.CENTER);
    if (m.live() || m.done()) { p.setTypeface(tf(c, "latin-900")); p.setColor(Color.WHITE); p.setTextSize(21 * d); score(k, p, "" + m.ga, "" + m.gh, cx, cy + 2 * d);   // drawn left to right: away left, home right
      p.setTextSize(12 * d); if (m.done()) { p.setColor(0xFFC9CBD2); p.setTypeface(tf(c, En.s(c, "arabic-700", "latin-700"))); k.drawText(En.s(c, "انتهت", "FT"), cx, cy + 17 * d, p); }
      else { p.setColor(0xFF22E55C); String t = m.st.equals("HT") ? En.s(c, "استراحة", "HT") : m.st.equals("P") ? En.s(c, "ركلات", "Pens") : m.min > 0 ? m.min + "'" : ""; p.setTypeface(t.matches(".*[\\u0600-\\u06FF].*") ? tf(c, "arabic-700") : tf(c, "latin-900")); k.drawText(t, cx, cy + 17 * d, p); } }
    else { java.text.DateFormat f = new SimpleDateFormat("h:mm", Locale.US); Calendar cal = Calendar.getInstance(); cal.setTimeInMillis(m.ts); p.setTypeface(tf(c, "latin-900")); p.setColor(0xFFFFD21F); p.setTextSize(20 * d); k.drawText(f.format(new Date(m.ts)), cx, cy + 3 * d, p);
      p.setTypeface(tf(c, En.s(c, "arabic-700", "latin-700"))); p.setTextSize(11.5f * d); p.setColor(0xFFE6E6E6); k.drawText(cal.get(Calendar.AM_PM) == Calendar.PM ? En.s(c, "مساءً", "PM") : En.s(c, "صباحًا", "AM"), cx, cy + 17 * d, p); }
    return b;
  }
  /** the dash stands exactly in the middle, both numbers equally far from it, whatever their width (BOBOS: symmetry) */
  static void score(Canvas k, Paint p, String left, String right, float cx, float y) { p.setTextAlign(Paint.Align.CENTER); float z = p.getTextSize(), o = Math.max(p.measureText(left), p.measureText(right)) / 2 + z * .42f; k.drawText("-", cx, y, p); k.drawText(left, cx - o, y, p); k.drawText(right, cx + o, y, p); }
  static void name(Context c, Canvas k, Paint p, String s, float x, float cy, float room, float d) {
    p.setTypeface(face(c, s, "900")); p.setColor(Color.WHITE); p.setTextAlign(Paint.Align.CENTER); float z = 16; p.setTextSize(z * d); int cut = s.length() > 6 ? s.lastIndexOf(' ') : -1;
    if (p.measureText(s) > room && cut > 0) { String a = s.substring(0, cut), b = s.substring(cut + 1); z = 13; do p.setTextSize(z * d); while (Math.max(p.measureText(a), p.measureText(b)) > room && (z -= .5f) > 8); k.drawText(a, x, cy - 2 * d, p); k.drawText(b, x, cy + 13 * d, p); return; }
    while (p.measureText(s) > room && z > 8) p.setTextSize((z -= .5f) * d); k.drawText(s, x, cy - (p.ascent() + p.descent()) / 2, p); }

  /** the site can turn every crest into a plain disc in the club's colours (m/disc.json, gen/appweb/CRESTS); flags stay */
  static boolean disc(Context c, Canvas k, String slug, float x, float y, float s) { if (slug.isEmpty() || slug.startsWith("flag-") || slug.equals("egypt")) return false; JSONObject j = Shell.discs(c); if (j == null) return false;
    JSONArray a = j.optJSONArray(slug); int one = Color.parseColor(a == null ? "#6a7180" : a.optString(0, "#6a7180")), two = Color.parseColor(a == null ? "#ffffff" : a.optString(1, "#ffffff")); float r = s * .43f, mx = x + s / 2, my = y + s / 2; Paint q = new Paint(Paint.ANTI_ALIAS_FLAG); Path o = new Path(); o.addCircle(mx, my, r, Path.Direction.CW);
    k.save(); k.clipPath(o); q.setColor(one); k.drawRect(x, y, x + s, y + s, q); q.setColor(two); k.drawRect(mx - s * .12f, y, mx + s * .12f, y + s, q); k.restore(); q.setStyle(Paint.Style.STROKE); q.setStrokeWidth(s * .05f); q.setColor(Color.WHITE); k.drawCircle(mx, my, r, q); return true; }
  static void crest(Context c, Canvas k, Paint p, String slug, float x, float y, float s) { if (disc(c, k, slug, x, y, s)) return; Bitmap b = slug.isEmpty() ? null : load(c, slug); if (b == null) return;
    float r = Math.min(s / b.getWidth(), s / b.getHeight()), w = b.getWidth() * r, h = b.getHeight() * r; p.setColor(Color.WHITE); k.drawBitmap(b, null, new RectF(x + (s - w) / 2, y + (s - h) / 2, x + (s + w) / 2, y + (s + h) / 2), p); }
  static Bitmap load(Context c, String slug) { slug = slug.replaceAll("[^A-Za-z0-9_-]", "");
    try (InputStream i = c.getAssets().open("crests/" + slug + ".webp")) { return BitmapFactory.decodeStream(i); } catch (IOException e) { /* not in the app: from the site */ }
    File f = new File(c.getCacheDir(), slug + ".png"); if (!f.exists()) try { HttpURLConnection u = (HttpURLConnection) new URL(SITE + "/assets/clubs/" + slug + ".png").openConnection(); u.setConnectTimeout(3000); u.setReadTimeout(3000); if (u.getResponseCode() != 200) return null; Bitmap b = BitmapFactory.decodeStream(u.getInputStream()); if (b == null) return null; try (FileOutputStream o = new FileOutputStream(f)) { b.compress(Bitmap.CompressFormat.PNG, 100, o); } return b; } catch (Exception e) { return null; }
    return BitmapFactory.decodeFile(f.getPath()); }

  static String get(String u) throws IOException { HttpURLConnection h = (HttpURLConnection) new URL(u).openConnection(); h.setConnectTimeout(4000); h.setReadTimeout(4000); h.setUseCaches(false); if (h.getResponseCode() != 200) throw new IOException("" + h.getResponseCode()); return read(h.getInputStream()); }
  static String read(InputStream in) throws IOException { try (InputStream i = in) { ByteArrayOutputStream o = new ByteArrayOutputStream(); byte[] b = new byte[16384]; int n; while ((n = i.read(b)) > 0) o.write(b, 0, n); return o.toString("UTF-8"); } }
}
