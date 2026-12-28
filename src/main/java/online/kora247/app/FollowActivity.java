package online.kora247.app;
import android.Manifest; import android.app.Activity; import android.content.Intent; import android.content.pm.PackageManager; import android.net.Uri; import android.os.Build; import android.os.Bundle; import android.provider.Settings;
/** The app page tells the phone what was chosen: kora247://follow?t=ahly:glbn,zamalek:g&ls=1 (first = main club; letters = kinds of alerts). set=1 opens the phone's alert settings of the app. */
public class FollowActivity extends Activity {
  @Override protected void onCreate(Bundle b) { super.onCreate(b); Uri u = getIntent().getData(); boolean set = false;
    if (u != null) { set = "1".equals(u.getQueryParameter("set")); String t = u.getQueryParameter("t"); if (t != null && t.matches("[a-z:,-]{0,600}")) { Prefs.save(this, t, !"0".equals(u.getQueryParameter("ls"))); PushMessage.topics(getApplicationContext()); MatchesWidget.later(this, 500); } }
    boolean no = Build.VERSION.SDK_INT >= 33 && checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED;
    if (set && Build.VERSION.SDK_INT >= 26 && !(no && shouldShowRequestPermissionRationale(Manifest.permission.POST_NOTIFICATIONS))) { startActivity(new Intent(Settings.ACTION_APP_NOTIFICATION_SETTINGS).putExtra(Settings.EXTRA_APP_PACKAGE, getPackageName())); done(); }
    else if (no && b == null) requestPermissions(new String[]{Manifest.permission.POST_NOTIFICATIONS}, 1);
    else done(); }
  @Override public void onRequestPermissionsResult(int r, String[] p, int[] g) { done(); }
  void done() { finish(); overridePendingTransition(0, 0); }
}
