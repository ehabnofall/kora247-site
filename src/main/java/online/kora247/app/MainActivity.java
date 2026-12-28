package online.kora247.app;
import android.content.pm.PackageManager; import android.os.Bundle; import com.google.androidbrowserhelper.trusted.TwaLauncher;
public class MainActivity extends com.google.androidbrowserhelper.trusted.LauncherActivity {
  static final String CHROME = "com.android.chrome";
  @Override protected void onCreate(Bundle b) { super.onCreate(b); MatchesWidget.later(this, 4000); PushMessage.channels(this); PushMessage.topics(getApplicationContext()); }
  /** Always Chrome when the phone has it: with Samsung's own browser as default the alerts were accepted but never shown (BOBOS's phone, 28 Dec 2026). */
  @Override protected TwaLauncher createTwaLauncher() {
    try { if (getPackageManager().getApplicationInfo(CHROME, 0).enabled) return new TwaLauncher(this, CHROME); } catch (PackageManager.NameNotFoundException e) { /* no Chrome: the default browser */ }
    return super.createTwaLauncher(); }
}
