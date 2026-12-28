package online.kora247.app;
import android.Manifest; import android.app.Activity; import android.content.pm.PackageManager; import android.net.Uri; import android.os.Build; import android.os.Bundle;
/** The app page tells the phone which clubs were chosen (kora247://follow?t=ahly,zamalek&ls=1): for the widget and the lock-screen score. Asks once for the alerts permission of the app itself. */
public class FollowActivity extends Activity {
  @Override protected void onCreate(Bundle b) { super.onCreate(b); Uri u = getIntent().getData();
    if (u != null) { String t = u.getQueryParameter("t"); if (t != null && t.matches("[a-z,-]{0,400}")) Prefs.save(this, t, !"0".equals(u.getQueryParameter("ls"))); MatchesWidget.later(this, 500); }
    if (Build.VERSION.SDK_INT >= 33 && checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED && b == null) requestPermissions(new String[]{Manifest.permission.POST_NOTIFICATIONS}, 1);
    else done(); }
  @Override public void onRequestPermissionsResult(int r, String[] p, int[] g) { done(); }
  void done() { finish(); overridePendingTransition(0, 0); }
}
