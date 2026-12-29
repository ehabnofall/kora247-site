package online.kora247.app;
import android.app.*; import android.content.*; import android.media.*; import android.os.*; import android.speech.tts.*; import java.util.*; import java.util.concurrent.*;
/** What an alert does besides its card and its sound: lights the screen, and reads the alert aloud in Arabic (BOBOS 28 Dec 2026). */
class Loud {
  static boolean on(Context c, String k) { return Prefs.p(c).getBoolean("o_" + k, k.equals("wake")); }
  @SuppressWarnings("deprecation") static void wake(Context c) { if (!on(c, "wake")) return; try { PowerManager p = (PowerManager) c.getSystemService(Context.POWER_SERVICE); if (p.isInteractive() || quiet(c)) return;
    p.newWakeLock(PowerManager.SCREEN_BRIGHT_WAKE_LOCK | PowerManager.ACQUIRE_CAUSES_WAKEUP | PowerManager.ON_AFTER_RELEASE, "kora247:alert").acquire(7000); } catch (RuntimeException e) { android.util.Log.e("Kora247", "wake", e); } }
  /** do not disturb: neither light nor voice */
  static boolean quiet(Context c) { NotificationManager m = (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE); return m.getCurrentInterruptionFilter() > NotificationManager.INTERRUPTION_FILTER_ALL || Build.VERSION.SDK_INT >= 24 && !m.areNotificationsEnabled(); }

  /** «⚽ هدف الأهلي!» + «الأهلي 1، الاتحاد 0 • د23» -> words a voice can read */
  static String words(String k, String t, String b) { String x = "n".equals(k) ? "خبر جديد: " + b : t + "، " + b;
    return x.replaceAll("•?\\s*د\\s?(\\d+)(?!\\p{L})", "، الدقيقة $1").replace("×", "ضد").replace("•", "،").replaceAll("[^\\p{L}\\p{M}\\p{N}،:؟. ]", " ").replaceAll("\\s+", " ").replaceAll("( ?،)+", "،").trim(); }
  static final Object LINE = new Object();
  /** waits for our own sound, then speaks; runs on the thread of the alert, so one after the other */
  static void say(Context c, String k, String t, String b) { AudioManager a = (AudioManager) c.getSystemService(Context.AUDIO_SERVICE); if (!on(c, "say") || a.getRingerMode() != AudioManager.RINGER_MODE_NORMAL || quiet(c)) return;
    PowerManager.WakeLock w = ((PowerManager) c.getSystemService(Context.POWER_SERVICE)).newWakeLock(PowerManager.PARTIAL_WAKE_LOCK, "kora247:say"); w.acquire(20000);
    try { SystemClock.sleep("g".equals(k) ? 3200 : 2200); speak(c, words(k, t, b), null); } finally { if (w.isHeld()) w.release(); } }
  /** r gets false when the phone has no Arabic voice */
  static void speak(Context c, String text, java.util.function.Consumer<Boolean> r) { synchronized (LINE) { CountDownLatch up = new CountDownLatch(1), end = new CountDownLatch(1); int[] ok = {-9}; TextToSpeech[] v = new TextToSpeech[1]; boolean good = false;
    try { v[0] = new TextToSpeech(c.getApplicationContext(), s -> { ok[0] = s; up.countDown(); });
      if (up.await(6, TimeUnit.SECONDS) && ok[0] == TextToSpeech.SUCCESS) { int l = v[0].setLanguage(new Locale("ar", "EG")); if (l < 0) l = v[0].setLanguage(new Locale("ar")); good = l >= 0; }
      android.util.Log.i("Kora247", "voice " + ok[0] + " " + good + " " + text); if (r != null) r.accept(good); if (!good) return;
      v[0].setAudioAttributes(new AudioAttributes.Builder().setUsage(AudioAttributes.USAGE_NOTIFICATION).setContentType(AudioAttributes.CONTENT_TYPE_SPEECH).build());
      v[0].setOnUtteranceProgressListener(new UtteranceProgressListener() { @Override public void onStart(String i) {} @Override public void onDone(String i) { end.countDown(); } @Override public void onError(String i) { end.countDown(); } });
      v[0].speak(text, TextToSpeech.QUEUE_FLUSH, null, "k"); end.await(11, TimeUnit.SECONDS);
    } catch (InterruptedException e) { Thread.currentThread().interrupt(); } catch (RuntimeException e) { android.util.Log.e("Kora247", "voice", e); } finally { if (v[0] != null) v[0].shutdown(); } } }
  /** the switch was just turned on: let him hear it, or send him to get the Arabic voice */
  static void first(MainActivity m) { new Thread(() -> speak(m, "تمام، هقرا لك التنبيهات بالصوت ده", g -> { if (!g) Prefs.p(m).edit().putBoolean("o_say", false).commit();
    m.runOnUiThread(() -> { m.js("window.k247Say&&k247Say(" + g + ")"); if (!g) try { m.startActivity(new Intent(TextToSpeech.Engine.ACTION_INSTALL_TTS_DATA)); } catch (ActivityNotFoundException e) { /* the message on the screen is enough */ } }); })).start(); }
  static void test(Context c) { PowerManager.WakeLock w = ((PowerManager) c.getSystemService(Context.POWER_SERVICE)).newWakeLock(PowerManager.PARTIAL_WAKE_LOCK, "kora247:test"); w.acquire(40000);
    new Thread(() -> { SystemClock.sleep(8000); Map<String, String> d = new HashMap<>(); String[] x = {"hs", "ahly", "as", "ittihad", "hn", "الأهلي", "an", "الاتحاد", "m", "0 - 1", "s", "د23"}; for (int i = 0; i < x.length; i += 2) d.put(x[i], x[i + 1]);
      String t = "⚽ تجربة: هدف الأهلي!", b = "الأهلي 1، الاتحاد 0 • د23"; PushMessage.show(c, "g", t, b, null, "try", null, d); Loud.wake(c); Loud.say(c, "g", t, b); if (w.isHeld()) w.release(); }).start(); }
}
