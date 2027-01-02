package online.kora247.app;
import android.app.Activity; import android.os.*; import org.json.*; import java.util.*;
/** Test build only: real alerts of the sender (assets/en.json) taken exactly as from Firebase, in the language given by the extra «l». */
public class EnPreview extends Activity {
  @Override protected void onCreate(Bundle b) { super.onCreate(b); String l = getIntent().getStringExtra("l"); Prefs.p(this).edit().putString("lang", l == null ? "en" : l).putBoolean("o_say", true).putString("voice", getIntent().getStringExtra("v") == null ? "raneem" : getIntent().getStringExtra("v")).commit(); PushMessage.channels(this);
    new Thread(() -> { try { JSONArray a = new JSONArray(new String(Loud.all(getAssets().open("en.json")), "UTF-8")); for (int i = 0; i < a.length(); i++) { JSONObject j = a.getJSONObject(i); Map<String, String> d = new HashMap<>(); for (Iterator<String> k = j.keys(); k.hasNext(); ) { String n = k.next(); d.put(n, j.getString(n)); } PushMessage.take(getApplicationContext(), d); } android.util.Log.i("Kora247", "en END"); } catch (Exception e) { android.util.Log.e("Kora247", "en", e); } }).start(); }
}
