package online.kora247.app;
import android.os.Bundle;
public class MainActivity extends com.google.androidbrowserhelper.trusted.LauncherActivity {
  @Override protected void onCreate(Bundle b) { super.onCreate(b); MatchesWidget.later(this, 4000); }
}
