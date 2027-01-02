package online.kora247.app;
import android.app.Activity; import android.os.*; import android.speech.tts.*; import android.util.Log; import java.io.File; import java.util.*; import java.util.concurrent.*;
/** Test build only: lines of assets/say.json in the English voices, each in its own file (v_<voice>_<n>.wav). */
public class VoiceList extends Activity {
  @Override protected void onCreate(Bundle b) { super.onCreate(b); new Thread(() -> { try { CountDownLatch up = new CountDownLatch(1); TextToSpeech[] t = new TextToSpeech[1]; t[0] = new TextToSpeech(this, s -> up.countDown(), "com.google.android.tts"); up.await(20, TimeUnit.SECONDS); t[0].setLanguage(Locale.UK);
    Map<String, CountDownLatch> w = new ConcurrentHashMap<>(); t[0].setOnUtteranceProgressListener(new UtteranceProgressListener() { @Override public void onStart(String i) {} @Override public void onDone(String i) { w.get(i).countDown(); } @Override public void onError(String i) { Log.i("Kora247", "vl error " + i); w.get(i).countDown(); } @Override public void onError(String i, int c) { Log.i("Kora247", "vl error " + i + " " + c); w.get(i).countDown(); } });
    org.json.JSONArray a = new org.json.JSONArray(new String(Loud.all(getAssets().open("say.json")), "UTF-8"));
    for (String n : new String[]{"en-gb-x-gba-network", "en-gb-x-rjs-network", "en-gb-x-gba-local"}) for (Voice v : t[0].getVoices()) if (v.getName().equals(n)) for (int i = 0; i < a.length(); i++) { String id = "v_" + n + "_" + i; CountDownLatch c = new CountDownLatch(1); w.put(id, c); t[0].setVoice(v); t[0].synthesizeToFile(a.getString(i), null, new File(getFilesDir(), id + ".wav"), id); c.await(25, TimeUnit.SECONDS); }
    Log.i("Kora247", "vl END"); } catch (Exception e) { Log.e("Kora247", "vl", e); } }).start(); }
}
