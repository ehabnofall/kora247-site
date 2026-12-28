package online.kora247.app;
import android.app.Activity; import android.os.Bundle; import android.widget.*; import android.view.*; import org.json.*; import java.util.*;
/** Test build only: draws the widget with real data, with a live match and finished matches, at 3 sizes. */
public class WidgetPreview extends Activity {
  @Override protected void onCreate(Bundle b) { super.onCreate(b); LinearLayout l = new LinearLayout(this); l.setOrientation(LinearLayout.VERTICAL); l.setBackgroundColor(0xFF5577AA); l.setPadding(20, 90, 20, 20); setContentView(l);
    new Thread(() -> { try { String raw = null; for (int q = 0; raw == null; q++) try { raw = MatchesWidget.get(MatchesWidget.SITE + "/live/data.json"); } catch (Exception e) { if (q > 5) throw e; Thread.sleep(2000); } JSONObject d = new JSONObject(raw); Prefs.save(this, "ahly,gouna", true); List<MatchesWidget.Match> real = MatchesWidget.parse(d, Arrays.asList("ahly", "gouna"));
      JSONArray a = d.getJSONArray("fixtures"); int n = 0; for (int i = 0; i < a.length(); i++) { JSONObject x = a.getJSONObject(i); if (x.optInt("league_id") != 233) continue; String[] s = {"2H", "HT", "FT", "NS"}; x.put("status", s[n % 4]); x.put("elapsed", 67); x.put("gh", 2); x.put("ga", n % 3); n++; }
      List<MatchesWidget.Match> fake = MatchesWidget.parse(d, Arrays.asList("ahly", "gouna")); LockScore.show(this, fake, System.currentTimeMillis()); int W = (int) (l.getWidth() / getResources().getDisplayMetrics().density) - 14;
      int T = W > 500 ? 480 : 240; RemoteViews[] v = {MatchesWidget.build(this, real, W, 200), MatchesWidget.build(this, fake, W, T), MatchesWidget.build(this, real, W, 112)}; int[] h = {200, T, 112};
      runOnUiThread(() -> { for (int i = 0; i < 3; i++) { FrameLayout f = new FrameLayout(this); LinearLayout.LayoutParams p = new LinearLayout.LayoutParams(-1, (int) (h[i] * getResources().getDisplayMetrics().density)); p.bottomMargin = 24; l.addView(f, p); f.addView(v[i].apply(this, f)); } });
    } catch (Exception e) { android.util.Log.e("Kora247", "preview", e); } }).start(); }
}
