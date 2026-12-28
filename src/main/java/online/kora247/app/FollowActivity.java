package online.kora247.app;
import android.app.Activity; import android.net.Uri; import android.os.Bundle;
/** The app page tells the phone which clubs were chosen (kora247://follow?t=ahly,zamalek&ls=1): for the widget and the lock-screen score. */
public class FollowActivity extends Activity {
  @Override protected void onCreate(Bundle b) { super.onCreate(b); Uri u = getIntent().getData();
    if (u != null) { String t = u.getQueryParameter("t"); if (t != null && t.matches("[a-z,-]{0,400}")) Prefs.save(this, t, !"0".equals(u.getQueryParameter("ls"))); MatchesWidget.later(this, 500); }
    finish(); overridePendingTransition(0, 0); }
}
