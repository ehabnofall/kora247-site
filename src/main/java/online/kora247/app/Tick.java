package online.kora247.app;
import android.content.*;
/** the clock of the widget and of the lock-screen score */
public class Tick extends BroadcastReceiver {
  @Override public void onReceive(Context c, Intent i) { final PendingResult r = goAsync(); final Context a = c.getApplicationContext();
    new Thread(() -> { try { MatchesWidget.work(a); } catch (Throwable t) { android.util.Log.e("Kora247", "tick", t); } finally { r.finish(); } }).start(); }
}
