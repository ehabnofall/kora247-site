package online.kora247.app;
import android.app.Activity; import android.appwidget.AppWidgetManager; import android.content.ComponentName; import android.os.Build; import android.os.Bundle; import android.widget.Toast;
/** Long press on the app icon, or the button in the app -> the phone asks "add the matches to your screen?" */
public class AddWidgetActivity extends Activity {
  @Override protected void onCreate(Bundle b) { super.onCreate(b); if (b == null) add(this); finish(); }
  static void add(Activity a) { boolean ok = false;
    if (Build.VERSION.SDK_INT >= 26) { AppWidgetManager m = a.getSystemService(AppWidgetManager.class); ok = m.isRequestPinAppWidgetSupported() && m.requestPinAppWidget(new ComponentName(a, MatchesWidget.class), null, null); }
    if (!ok) Toast.makeText(a, En.s(a, "اضغط مطولًا على شاشة الموبايل، ثم الأدوات، ثم اختر Kora247", "Press and hold your home screen, then Widgets, then choose Kora247"), Toast.LENGTH_LONG).show(); }
}
