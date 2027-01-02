package online.kora247.app;
import android.content.*; import android.media.*; import android.os.*; import android.speech.tts.*; import org.json.JSONObject; import java.util.*; import java.util.concurrent.*;
/** The app in English (BOBOS 2 Jan 2027): an alert brings its English in the field «en» ({t, b, hn, an, s, v}, tools/push_app.py english()), and the PHONE ITSELF reads it, no recordings (his order). Arabic keeps our two recorded voices (Loud). */
class En {
  static boolean on(Context c) { return "en".equals(Prefs.p(c).getString("lang", "ar")); }
  static String s(Context c, String ar, String en) { return on(c) ? en : ar; }
  static final Map<String, String> CLUB = new HashMap<>();
  static { String[] x = {"Pyramids FC","Pyramids","Zamalek SC","Zamalek","Ceramica Cleopatra","Ceramica","Future FC","Modern Sport","Masr","ZED","AL Masry","Al Masry","El Mokawloon","Al Mokawloon","National Bank of Egypt","National Bank","Smouha SC","Smouha","Ghazl El Mehalla","Ghazl El Mahalla","Olympic El Qanah","Canal","El Geish","Tala'ea El Gaish","Abu Qair Semad","Abu Qir","Petrojet","Suez","Asyut Petrol","Petrol Asyut","El Gouna FC","El Gouna"}; for (int i = 0; i < x.length; i += 2) CLUB.put(x[i], x[i + 1]); }
  static String club(String n) { String k = CLUB.get(n); return k == null ? n : k; }
  /** the English words take the place of the Arabic ones; the kind of sound is chosen before, from the Arabic title */
  static void over(Context c, Map<String, String> d) { d.put("ch", "" + PushMessage.channel(d.get("k"), d.get("t"))); String e = d.get("en"); if (!on(c) || e == null) return;
    try { JSONObject j = new JSONObject(e); for (String k : new String[]{"t", "b", "hn", "an", "s", "v", "i"}) if (j.has(k)) d.put(k, j.getString(k)); d.put("say", j.optString("v")); } catch (org.json.JSONException x) { android.util.Log.e("Kora247", "en", x); } }
  /** a woman's and a man's voice, in the same order as رنيم and باسل; Google keeps each twice: -network (natural, needs the internet) and -local */
  static final String[] WOMAN = {"en-us-x-iog", "en-gb-x-gba", "en-gb-x-gbc", "en-gb-x-gbg", "en-us-x-sfg", "en-us-x-tpf"}, MAN = {"en-gb-x-rjs", "en-gb-x-gbb", "en-gb-x-gbd", "en-us-x-iom", "en-us-x-tpd"};
  static List<Voice> voices(Context c, TextToSpeech t) { List<Voice> l = new ArrayList<>(); try { Map<String, Voice> m = new HashMap<>(); Set<Voice> all = t.getVoices(); if (all != null) for (Voice v : all) m.put(v.getName(), v);
      List<String> names = new ArrayList<>(Arrays.asList("basel".equals(Loud.who(c)) ? MAN : WOMAN)); String own = Prefs.p(c).getString("en_" + Loud.who(c), ""); if (!own.isEmpty()) { names.remove(own); names.add(0, own); }
      for (String b : names) for (String k : new String[]{"-network", "-local"}) if (m.containsKey(b + k)) l.add(m.get(b + k)); } catch (RuntimeException e) { /* an engine without a list */ } return l.size() > 3 ? l.subList(0, 3) : l; }
  static void speak(Context c, String text) { synchronized (Loud.LINE) { CountDownLatch up = new CountDownLatch(1); int[] ok = {-9}; TextToSpeech[] v = new TextToSpeech[1];
    try { String g = "com.google.android.tts"; boolean has = false; try { has = c.getPackageManager().getApplicationInfo(g, 0).enabled; } catch (android.content.pm.PackageManager.NameNotFoundException e) { /* the phone's own voice */ }
      TextToSpeech.OnInitListener r = s -> { ok[0] = s; up.countDown(); }; v[0] = has ? new TextToSpeech(c.getApplicationContext(), r, g) : new TextToSpeech(c.getApplicationContext(), r);
      if (!up.await(6, TimeUnit.SECONDS) || ok[0] != TextToSpeech.SUCCESS || v[0].setLanguage(Locale.UK) < 0 && v[0].setLanguage(Locale.ENGLISH) < 0) { android.util.Log.i("Kora247", "english voice: none " + ok[0]); return; }
      v[0].setAudioAttributes(new AudioAttributes.Builder().setUsage(AudioAttributes.USAGE_NOTIFICATION).setContentType(AudioAttributes.CONTENT_TYPE_SPEECH).build());
      List<Voice> l = new ArrayList<>(voices(c, v[0])); l.add(null);
      for (Voice x : l) { if (x == null) v[0].setLanguage(Locale.UK); else if (v[0].setVoice(x) != TextToSpeech.SUCCESS) continue;
        CountDownLatch end = new CountDownLatch(1); boolean[] bad = {false}; Bundle o = new Bundle(); o.putString("networkTimeoutMs", "4000"); o.putString("networkRetriesCount", "0");
        v[0].setOnUtteranceProgressListener(new UtteranceProgressListener() { @Override public void onStart(String i) {} @Override public void onDone(String i) { end.countDown(); } @Override public void onError(String i) { bad[0] = true; end.countDown(); } @Override public void onError(String i, int code) { bad[0] = true; end.countDown(); } });
        if (v[0].speak(text, TextToSpeech.QUEUE_FLUSH, o, "k") != TextToSpeech.SUCCESS) continue; end.await(18, TimeUnit.SECONDS); android.util.Log.i("Kora247", "english said by " + (x == null ? "the phone" : x.getName()) + " " + !bad[0] + ": " + text); if (!bad[0]) break; }
    } catch (InterruptedException e) { Thread.currentThread().interrupt(); } catch (RuntimeException e) { android.util.Log.e("Kora247", "english voice", e); } finally { if (v[0] != null) v[0].shutdown(); } } }
}
