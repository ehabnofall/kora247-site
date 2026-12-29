package online.kora247.app;
import android.app.*; import android.content.*; import android.media.*; import android.os.*; import android.speech.tts.*; import java.util.*; import java.util.concurrent.*;
/** What an alert does besides its card and its sound: lights the screen, and reads the alert aloud in Arabic (BOBOS 28 Dec 2026). */
class Loud {
  static boolean on(Context c, String k) { return Prefs.p(c).getBoolean("o_" + k, k.equals("wake")); }
  @SuppressWarnings("deprecation") static void wake(Context c) { if (!on(c, "wake")) return; try { PowerManager p = (PowerManager) c.getSystemService(Context.POWER_SERVICE); if (p.isInteractive() || quiet(c)) return;
    p.newWakeLock(PowerManager.SCREEN_BRIGHT_WAKE_LOCK | PowerManager.ACQUIRE_CAUSES_WAKEUP | PowerManager.ON_AFTER_RELEASE, "kora247:alert").acquire(7000); } catch (RuntimeException e) { android.util.Log.e("Kora247", "wake", e); } }
  /** do not disturb: neither light nor voice */
  static boolean quiet(Context c) { NotificationManager m = (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE); return m.getCurrentInterruptionFilter() > NotificationManager.INTERRUPTION_FILTER_ALL || Build.VERSION.SDK_INT >= 24 && !m.areNotificationsEnabled(); }

  static final String[] NUM = {"صفر", "واحد", "اثنين", "ثلاثة", "أربعة", "خمسة", "ستة", "سبعة", "ثمانية", "تسعة", "عشرة"};
  /** what the voice says when the alert brought no words of its own («v», written by tools/push_app.py): «كورة توينتي فور سفن. هدف. الأهلي واحد، الاتحاد صفر» (BOBOS 29 Dec) */
  static String words(String k, String t, String b) { t = t == null ? "" : t; b = b == null ? "" : b; String x = "n".equals(k) ? "خبر جديد. " + b : (t.contains("هدف ") ? "هدف" : t) + ". " + b.split("•")[0];
    x = "كورا توينتي فور سِفِن. " + x.replace("تجربة:", "").replace("×", "ضد").replaceAll("[^\\p{L}\\p{M}\\p{N}،:؟. ]", " "); StringBuffer o = new StringBuffer(); java.util.regex.Matcher m = java.util.regex.Pattern.compile("(?<!\\d)(10|\\d)(?!\\d)").matcher(x);
    while (m.find()) m.appendReplacement(o, NUM[Integer.parseInt(m.group(1))]); return m.appendTail(o).toString().replaceAll("\\s+", " ").replaceAll(" ([،.])", "$1").trim(); }
  /** the two voices, named by BOBOS (29 Dec): رنيم and باسل. Google keeps each of them twice: -network (natural, needs the internet) and -local */
  static String base(Context c) { return "basel".equals(Prefs.p(c).getString("voice", "raneem")) ? "ar-xa-x-ard" : "ar-xa-x-arc"; }
  static Voice find(TextToSpeech t, String n) { try { Set<Voice> all = t.getVoices(); if (all != null) for (Voice v : all) if (v.getName().equals(n)) return v; } catch (RuntimeException e) { /* an engine without a list */ } return null; }
  static final Object LINE = new Object();
  /** waits for our own sound, then speaks; runs on the thread of the alert, so one after the other */
  static void say(Context c, String k, String t, String b, String v) { AudioManager a = (AudioManager) c.getSystemService(Context.AUDIO_SERVICE); if (!on(c, "say") || a.getRingerMode() != AudioManager.RINGER_MODE_NORMAL || quiet(c)) return;
    PowerManager.WakeLock w = ((PowerManager) c.getSystemService(Context.POWER_SERVICE)).newWakeLock(PowerManager.PARTIAL_WAKE_LOCK, "kora247:say"); w.acquire(26000);
    try { SystemClock.sleep("g".equals(k) ? 3200 : 2200); speak(c, v == null || v.isEmpty() ? words(k, t, b) : v, null); } finally { if (w.isHeld()) w.release(); } }
  /** r gets false when the phone has no Arabic voice */
  static void speak(Context c, String text, java.util.function.Consumer<Boolean> r) { speak(c, text, r, false); }
  static void speak(Context c, String text, java.util.function.Consumer<Boolean> r, boolean now) { synchronized (LINE) { CountDownLatch up = new CountDownLatch(1); int[] ok = {-9}; TextToSpeech[] v = new TextToSpeech[1]; boolean good = false;
    try { String g = "com.google.android.tts"; boolean has = false; try { has = c.getPackageManager().getApplicationInfo(g, 0).enabled; } catch (android.content.pm.PackageManager.NameNotFoundException e) { /* the phone's own voice */ }   // Google's voice reads Arabic best
      v[0] = has ? new TextToSpeech(c.getApplicationContext(), s -> { ok[0] = s; up.countDown(); }, g) : new TextToSpeech(c.getApplicationContext(), s -> { ok[0] = s; up.countDown(); });
      if (up.await(6, TimeUnit.SECONDS) && ok[0] == TextToSpeech.SUCCESS) { int l = v[0].setLanguage(new Locale("ar", "EG")); if (l < 0) l = v[0].setLanguage(new Locale("ar")); good = l >= 0; }
      android.util.Log.i("Kora247", "voice " + ok[0] + " " + good + " " + base(c) + " " + text); if (!good) { Prefs.p(c).edit().putBoolean("o_say", false).commit(); if (r != null) r.accept(false); if (now) try { c.startActivity(new Intent(TextToSpeech.Engine.ACTION_INSTALL_TTS_DATA).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)); } catch (RuntimeException e) { /* the message on the screen is enough */ } return; }
      v[0].setAudioAttributes(new AudioAttributes.Builder().setUsage(AudioAttributes.USAGE_NOTIFICATION).setContentType(AudioAttributes.CONTENT_TYPE_SPEECH).build());
      boolean said = false, own = false;
      for (String kind : new String[]{"-network", "-local", ""}) { Voice x = kind.isEmpty() ? null : find(v[0], base(c) + kind); if (!kind.isEmpty() && x == null) continue; if (x != null) { if (v[0].setVoice(x) != TextToSpeech.SUCCESS) continue; own = true; } else v[0].setLanguage(new Locale("ar"));
        CountDownLatch end = new CountDownLatch(1); boolean[] bad = {false}; Bundle o = new Bundle(); o.putString("networkTimeoutMs", "4000"); o.putString("networkRetriesCount", "0");
        v[0].setOnUtteranceProgressListener(new UtteranceProgressListener() { @Override public void onStart(String i) {} @Override public void onDone(String i) { end.countDown(); } @Override public void onError(String i) { bad[0] = true; end.countDown(); } @Override public void onError(String i, int code) { bad[0] = true; end.countDown(); } });
        if (v[0].speak(text, TextToSpeech.QUEUE_FLUSH, o, "k") != TextToSpeech.SUCCESS) continue; if (r != null && !said) { r.accept(own); said = true; } end.await(16, TimeUnit.SECONDS); android.util.Log.i("Kora247", "voice said by " + base(c) + kind + " " + !bad[0]); if (!bad[0]) break; }
    } catch (InterruptedException e) { Thread.currentThread().interrupt(); } catch (RuntimeException e) { android.util.Log.e("Kora247", "voice", e); } finally { if (v[0] != null) v[0].shutdown(); } } }
  /** the switch was just turned on, or another voice was chosen: it introduces itself. No Arabic at all: off again, and he is sent to get it */
  static void first(MainActivity m) { boolean man = base(m).endsWith("ard"); new Thread(() -> speak(m, Prefs.p(m).getString(man ? "intro_basel" : "intro_raneem", "أنا " + (man ? "باسل" : "رنيم") + "، وهقرا التنبيهات من كورا توينتي فور سِفِن."), g -> m.runOnUiThread(() -> m.js("window.k247Say&&k247Say(" + g + ")")), true)).start(); }
  static void test(Context c, String v) { PowerManager.WakeLock w = ((PowerManager) c.getSystemService(Context.POWER_SERVICE)).newWakeLock(PowerManager.PARTIAL_WAKE_LOCK, "kora247:test"); w.acquire(40000);
    new Thread(() -> { SystemClock.sleep(8000); Map<String, String> d = new HashMap<>(); String[] x = {"hs", "ahly", "as", "ittihad", "hn", "الأهلي", "an", "الاتحاد", "m", "0 - 1", "s", "د23"}; for (int i = 0; i < x.length; i += 2) d.put(x[i], x[i + 1]);
      String t = "⚽ تجربة: هدف الأهلي!", b = "الأهلي 1، الاتحاد 0 • د23"; PushMessage.show(c, "g", t, b, null, "try", null, d); Loud.wake(c); Loud.say(c, "g", t, b, v); if (w.isHeld()) w.release(); }).start(); }
}
