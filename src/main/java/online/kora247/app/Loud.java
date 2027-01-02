package online.kora247.app;
import android.app.*; import android.content.*; import android.media.*; import android.os.*; import java.util.*;
/** What an alert does besides its card and its sound: lights the screen, and reads the alert aloud in Arabic with our two recorded voices (BOBOS 28 Dec 2026). */
class Loud {
  static boolean on(Context c, String k) { return Prefs.p(c).getBoolean("o_" + k, k.equals("wake")); }
  @SuppressWarnings("deprecation") static void wake(Context c) { if (!on(c, "wake")) return; try { PowerManager p = (PowerManager) c.getSystemService(Context.POWER_SERVICE); if (p.isInteractive() || quiet(c)) return;
    p.newWakeLock(PowerManager.SCREEN_BRIGHT_WAKE_LOCK | PowerManager.ACQUIRE_CAUSES_WAKEUP | PowerManager.ON_AFTER_RELEASE, "kora247:alert").acquire(7000); } catch (RuntimeException e) { android.util.Log.e("Kora247", "wake", e); } }
  /** do not disturb: neither light nor voice */
  static boolean quiet(Context c) { NotificationManager m = (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE); return m.getCurrentInterruptionFilter() > NotificationManager.INTERRUPTION_FILTER_ALL || Build.VERSION.SDK_INT >= 24 && !m.areNotificationsEnabled(); }

  /** The voices are RECORDINGS (BOBOS 1 Jan 2027: no machine reading of the phone): assets/voice/<raneem|basel>/<id>.pcm, 24 kHz mono 16 bit, one for every phrase and club.
      The words come with the alert, field «q»: ids in their order, «_200» = 200 ms of silence (tools/push_app.py clips()). A club recorded later is fetched once from the site (m/v/). */
  static final Object LINE = new Object();
  static String who(Context c) { return "basel".equals(Prefs.p(c).getString("voice", "raneem")) ? "basel" : "raneem"; }
  static boolean ids(String q) { return q != null && q.length() < 200 && q.matches("[a-z0-9_ -]+"); }
  /** an alert without «q»: its kind only */
  static String plain(String k, String t) { t = t == null ? "" : t; return "brand" + ("n".equals(k) ? "" : " _180 " + ("g".equals(k) ? t.contains("أُلغي") ? "cancel" : "goal" : "l".equals(k) ? "lineup" : "b".equals(k) ? "soon" : t.contains("انتهت") ? "end" : "start")); }
  static byte[] all(java.io.InputStream i) throws java.io.IOException { try (java.io.InputStream s = i) { java.io.ByteArrayOutputStream o = new java.io.ByteArrayOutputStream(); byte[] b = new byte[16384]; for (int n; (n = s.read(b)) > 0 && o.size() < 800000; ) o.write(b, 0, n); return o.toByteArray(); } }
  static byte[] clip(Context c, String v, String id) {
    try { return all(c.getAssets().open("voice/" + v + "/" + id + ".pcm")); } catch (java.io.IOException e) { /* newer than this app */ }
    java.io.File f = new java.io.File(c.getFilesDir(), "say-" + v + "-" + id + ".pcm"); try { if (f.length() > 4000) return all(new java.io.FileInputStream(f));
      java.net.HttpURLConnection h = (java.net.HttpURLConnection) new java.net.URL(MatchesWidget.SITE + "/m/v/" + v + "/" + id + ".pcm").openConnection(); h.setConnectTimeout(3000); h.setReadTimeout(4000); if (h.getResponseCode() != 200) return new byte[0];
      byte[] b = all(h.getInputStream()); if (b.length % 2 == 0 && b.length > 4000) { try (java.io.FileOutputStream o = new java.io.FileOutputStream(f)) { o.write(b); } return b; } } catch (java.io.IOException e) { android.util.Log.i("Kora247", "voice: no " + id); }
    return new byte[0]; }
  /** waits for our own sound, then speaks; runs on the thread of the alert, so one after the other */
  static void say(Context c, String k, String t, String q, String en) { AudioManager a = (AudioManager) c.getSystemService(Context.AUDIO_SERVICE); if (!on(c, "say") || a.getRingerMode() != AudioManager.RINGER_MODE_NORMAL || quiet(c)) return;
    PowerManager.WakeLock w = ((PowerManager) c.getSystemService(Context.POWER_SERVICE)).newWakeLock(PowerManager.PARTIAL_WAKE_LOCK, "kora247:say"); w.acquire(26000);
    try { SystemClock.sleep("g".equals(k) ? 3200 : 2200); if (en != null && !en.isEmpty() && En.on(c)) En.speak(c, en); else speak(c, ids(q) ? q : plain(k, t)); } finally { if (w.isHeld()) w.release(); } }
  static void speak(Context c, String q) { synchronized (LINE) { AudioTrack t = null; AudioManager a = (AudioManager) c.getSystemService(Context.AUDIO_SERVICE); String v = who(c);
    try { java.io.ByteArrayOutputStream o = new java.io.ByteArrayOutputStream(); int miss = 0;
      for (String x : q.trim().split(" +")) if (x.startsWith("_")) { try { o.write(new byte[48 * Math.min(1000, Integer.parseInt(x.substring(1)))]); } catch (NumberFormatException e) { /* no silence */ } } else { byte[] b = clip(c, v, x); if (b.length == 0) miss++; o.write(b); }
      byte[] s = o.toByteArray(); android.util.Log.i("Kora247", "voice " + v + " " + s.length / 48 + " ms, missing " + miss + ": " + q); if (s.length < 4000) return;
      AudioFormat f = new AudioFormat.Builder().setEncoding(AudioFormat.ENCODING_PCM_16BIT).setSampleRate(24000).setChannelMask(AudioFormat.CHANNEL_OUT_MONO).build();
      int buf = Math.max(24000, AudioTrack.getMinBufferSize(24000, AudioFormat.CHANNEL_OUT_MONO, AudioFormat.ENCODING_PCM_16BIT) * 2);
      t = new AudioTrack(new AudioAttributes.Builder().setUsage(AudioAttributes.USAGE_NOTIFICATION).setContentType(AudioAttributes.CONTENT_TYPE_SPEECH).build(), f, buf, AudioTrack.MODE_STREAM, AudioManager.AUDIO_SESSION_ID_GENERATE);
      a.requestAudioFocus(null, AudioManager.STREAM_NOTIFICATION, AudioManager.AUDIOFOCUS_GAIN_TRANSIENT_MAY_DUCK); t.play(); int n = 0; while (n < s.length) { int r = t.write(s, n, s.length - n); if (r <= 0) break; n += r; } t.stop();
      for (int i = 0; i < 40 && t.getPlaybackHeadPosition() < s.length / 2; i++) SystemClock.sleep(60); SystemClock.sleep(120); android.util.Log.i("Kora247", "voice said " + n + " of " + s.length + ", heard " + t.getPlaybackHeadPosition() * 2);
    } catch (java.io.IOException | RuntimeException e) { android.util.Log.e("Kora247", "voice", e); } finally { a.abandonAudioFocus(null); if (t != null) t.release(); } } }
  /** the switch was just turned on, or another voice was chosen: it introduces itself */
  static void first(MainActivity m) { new Thread(() -> { m.runOnUiThread(() -> m.js("window.k247Say&&k247Say(true)")); if (En.on(m)) { En.speak(m, "This is your alert voice, from Kora twenty-four seven."); return; } String q = Prefs.p(m).getString("intro_" + who(m), ""); speak(m.getApplicationContext(), ids(q) ? q : "intro"); }).start(); }
  static void test(Context c, String v) { PowerManager.WakeLock w = ((PowerManager) c.getSystemService(Context.POWER_SERVICE)).newWakeLock(PowerManager.PARTIAL_WAKE_LOCK, "kora247:test"); w.acquire(40000);
    new Thread(() -> { SystemClock.sleep(8000); Map<String, String> d = new HashMap<>(); String[] x = {"hs", "ahly", "as", "ittihad", "hn", "الأهلي", "an", "الاتحاد", "m", "0 - 1", "s", "د23"}; for (int i = 0; i < x.length; i += 2) d.put(x[i], x[i + 1]);
      String t = "⚽ تجربة: هدف الأهلي!", b = "الأهلي 1، الاتحاد 0 • د23"; d.put("k", "g"); d.put("t", t); d.put("b", b); d.put("en", "{\"t\":\"⚽ Test: goal for Al Ahly!\",\"b\":\"Al Ahly 1, Al Ittihad 0 • 23'\",\"hn\":\"Al Ahly\",\"an\":\"Al Ittihad\",\"s\":\"23'\",\"v\":\"Kora twenty-four seven. Goal! Al Ahly, one. Al Ittihad, zero.\"}"); En.over(c, d);
      PushMessage.show(c, "g", d.get("t"), d.get("b"), null, "try", null, d); Loud.wake(c); Loud.say(c, "g", t, ids(v) ? v : "brand _180 goal _250 ahly _40 n1 _200 ittihad _40 n0", d.get("say")); if (w.isHeld()) w.release(); }).start(); }
}
