package online.kora247.app;
import android.content.*; import android.net.Uri; import android.util.Log; import android.webkit.*; import java.io.*; import java.net.*; import java.security.MessageDigest; import java.util.*; import org.json.JSONObject;
/** The app's screens (html, script, fonts, crests). They are packed in the app (assets/shell) and open with no internet; a newer set published on the site is fetched quietly
    and used from the next start, so small repairs need no new APK. Every file must match the fingerprint in m/shell.json. "n" = the oldest app that can run the set. */
class Shell {
  static final int CAN = 1; static File dir; static Set<String> in; static volatile boolean ready; static long asked; static final Map<String, String> MIME = new HashMap<>();
  static { MIME.put("html", "text/html"); MIME.put("js", "text/javascript"); MIME.put("css", "text/css"); MIME.put("json", "application/json"); MIME.put("webp", "image/webp"); MIME.put("png", "image/png"); MIME.put("woff2", "font/woff2"); }
  static byte[] all(InputStream i) throws IOException { try (InputStream x = i) { ByteArrayOutputStream o = new ByteArrayOutputStream(); byte[] b = new byte[16384]; int n; while ((n = x.read(b)) > 0) o.write(b, 0, n); return o.toByteArray(); } }
  static JSONObject packed(Context c) throws Exception { return new JSONObject(new String(all(c.getAssets().open("shell/m/shell.json")), "UTF-8")); }
  /** choose the set for this start */
  static synchronized void open(Context c) { ready = false; dir = null; in = new HashSet<>();
    try { JSONObject j = packed(c); File d = new File(c.getFilesDir(), "shell"), f = new File(d, "m/shell.json");
      if (f.exists()) { JSONObject k = new JSONObject(new String(all(new FileInputStream(f)), "UTF-8")); if (k.getLong("t") > j.getLong("t") && k.optInt("n", 1) <= CAN) { j = k; dir = d; } }
      for (Iterator<String> i = j.getJSONObject("files").keys(); i.hasNext(); ) in.add(i.next()); } catch (Exception e) { Log.e("Kora247", "shell", e); dir = null; } }
  static WebResourceResponse serve(Context c, WebResourceRequest r) { Uri u = r.getUrl(); if (!"kora247.online".equals(u.getHost()) || !"GET".equals(r.getMethod()) || u.getPath() == null) return null;
    String p = u.getPath().substring(1); if (p.equals("m/")) p = "m/index.html"; if (p.equals("favicon.ico")) p = "assets/icon-192.png"; if (in == null || !in.contains(p)) return null;
    try { InputStream i = null; if (dir != null) { File f = new File(dir, p); if (f.exists()) i = new FileInputStream(f); } if (i == null) i = c.getAssets().open("shell/" + p); String m = MIME.get(p.substring(p.lastIndexOf('.') + 1));
      return new WebResourceResponse(m, m != null && (m.startsWith("text") || m.endsWith("json")) ? "utf-8" : null, 200, "OK", Collections.singletonMap("Cache-Control", "no-store"), i); } catch (IOException e) { return null; } }
  /** m/disc.json: the colours when the crests are switched off, else null */
  static JSONObject discs(Context c) { try { if (in == null) open(c); File f = dir == null ? null : new File(dir, "m/disc.json"); JSONObject j = new JSONObject(new String(all(f != null && f.exists() ? new FileInputStream(f) : c.getAssets().open("shell/m/disc.json")), "UTF-8")); return j.optInt("on") == 1 ? j.optJSONObject("c") : null; } catch (Exception e) { return null; } }
  static byte[] get(String u) throws IOException { HttpURLConnection h = (HttpURLConnection) new URL(u).openConnection(); h.setConnectTimeout(8000); h.setReadTimeout(15000); h.setUseCaches(false); try { if (h.getResponseCode() != 200) throw new IOException("" + h.getResponseCode()); return all(h.getInputStream()); } finally { h.disconnect(); } }
  static String md5(byte[] b) throws Exception { StringBuilder s = new StringBuilder(); for (byte x : MessageDigest.getInstance("MD5").digest(b)) s.append(String.format(Locale.ROOT, "%02x", x)); return s.toString(); }
  static void wipe(File f) { File[] l = f.listFiles(); if (l != null) for (File x : l) wipe(x); f.delete(); }
  /** look for a newer set; it is put in place complete or not at all */
  static void fresh(Context c) { if (ready || System.currentTimeMillis() - asked < 60000) return; asked = System.currentTimeMillis(); new Thread(() -> { File n = new File(c.getFilesDir(), "shell-new");
    try { String base = MatchesWidget.SITE + "/", q = "?t=" + System.currentTimeMillis(); byte[] raw = get(base + "m/shell.json" + q); JSONObject j = new JSONObject(new String(raw, "UTF-8")), have = dir == null ? packed(c) : new JSONObject(new String(all(new FileInputStream(new File(dir, "m/shell.json"))), "UTF-8"));
      if (j.getLong("t") <= have.getLong("t") || j.optInt("n", 1) > CAN) return;
      wipe(n); JSONObject f = j.getJSONObject("files"), g = have.getJSONObject("files");
      for (Iterator<String> i = f.keys(); i.hasNext(); ) { String p = i.next(), h = f.getString(p); if (!p.matches("(m|assets)/[\\w/.-]+") || p.contains("..")) throw new IOException(p);
        byte[] b = null; if (h.equals(g.optString(p))) { File o = dir == null ? null : new File(dir, p); b = all(o != null && o.exists() ? new FileInputStream(o) : c.getAssets().open("shell/" + p)); if (!h.equals(md5(b))) b = null; }
        if (b == null) { b = get(base + p + q); if (!h.equals(md5(b))) throw new IOException("other " + p); }
        put(new File(n, p), b); }
      put(new File(n, "m/shell.json"), raw); File d = new File(c.getFilesDir(), "shell"); synchronized (Shell.class) { File o = new File(c.getFilesDir(), "shell-old"); wipe(o); d.renameTo(o); if (n.renameTo(d)) { if (dir != null) dir = d; ready = true; Log.i("Kora247", "new screens ready"); } else o.renameTo(d); wipe(o); }
    } catch (Exception e) { Log.i("Kora247", "screens: " + e); wipe(n); } }).start(); }
  static void put(File f, byte[] b) throws IOException { f.getParentFile().mkdirs(); try (FileOutputStream o = new FileOutputStream(f)) { o.write(b); } }
}
