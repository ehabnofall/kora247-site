package online.kora247.app;
import android.app.Activity; import android.appwidget.AppWidgetManager; import android.content.ComponentName; import android.os.Build; import android.os.Bundle;
/** Long press on the app icon -> "add the matches to your screen". */
public class AddWidgetActivity extends Activity {
  @Override protected void onCreate(Bundle b) { super.onCreate(b);
    if (Build.VERSION.SDK_INT >= 26) { AppWidgetManager m = getSystemService(AppWidgetManager.class);
      if (m.isRequestPinAppWidgetSupported()) m.requestPinAppWidget(new ComponentName(this, MatchesWidget.class), null, null); }
    finish(); }
}
