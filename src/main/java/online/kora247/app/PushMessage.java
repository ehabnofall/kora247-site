package online.kora247.app;
import android.app.*; import android.content.*; import android.graphics.*; import android.net.Uri; import android.os.Build;
import com.google.firebase.messaging.*; import java.net.*; import java.util.*;
/** Alerts come straight to the app (Firebase topics «club-kind»), no browser. kind x = only refresh the widget and the lock-screen score. */
public class PushMessage extends FirebaseMessagingService {
  static final String[][] CH = {{"g", "الأهداف"}, {"l", "التشكيل"}, {"b", "قبل المباراة"}, {"s", "بداية ونهاية المباراة"}, {"n", "الأخبار"}};

  @Override public void onMessageReceived(RemoteMessage r) { Map<String, String> d = r.getData(); String k = d.get("k"); if (k == null) return;
    if (!k.equals("x")) show(this, k, d.get("t"), d.get("b"), d.get("u"), d.get("g"), d.get("i"));
    if ("xgs".contains(k)) try { MatchesWidget.work(getApplicationContext()); } catch (Throwable t) { android.util.Log.e("Kora247", "refresh", t); } }

  static void show(Context c, String k, String title, String text, String url, String tag, String img) {
    NotificationManager m = (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE); Notification.Builder b;
    if (Build.VERSION.SDK_INT >= 26) { for (String[] x : CH) m.createNotificationChannel(new NotificationChannel(x[0], x[1], x[0].equals("n") ? NotificationManager.IMPORTANCE_DEFAULT : NotificationManager.IMPORTANCE_HIGH)); b = new Notification.Builder(c, k); }
    else b = new Notification.Builder(c).setPriority(Notification.PRIORITY_HIGH).setDefaults(Notification.DEFAULT_ALL);
    Uri u = Uri.parse(url == null || !url.startsWith(MatchesWidget.SITE + "/") ? MatchesWidget.SITE + "/m/?a=2" : url);
    b.setSmallIcon(R.drawable.ic_notify).setColor(0xFFD01015).setContentTitle(title).setContentText(text).setAutoCancel(true).setShowWhen(true).setVisibility(Notification.VISIBILITY_PUBLIC)
     .setLargeIcon(BitmapFactory.decodeResource(c.getResources(), R.drawable.push_logo)).setStyle(new Notification.BigTextStyle().bigText(text))
     .setContentIntent(PendingIntent.getActivity(c, u.hashCode(), new Intent(Intent.ACTION_VIEW, u, c, MainActivity.class), PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE));
    if (img != null && img.startsWith(MatchesWidget.SITE + "/")) try { HttpURLConnection h = (HttpURLConnection) new URL(img).openConnection(); h.setConnectTimeout(4000); h.setReadTimeout(4000); Bitmap p = BitmapFactory.decodeStream(h.getInputStream()); if (p != null) b.setStyle(new Notification.BigPictureStyle().bigPicture(p).setSummaryText(text)); } catch (Exception e) { /* text only */ }
    m.notify(tag == null || tag.isEmpty() ? "" + System.currentTimeMillis() : tag, 3, b.build()); }

  /** subscribe to exactly the chosen topics; what fails (no network) is tried again at the next start */
  static void topics(Context c) { SharedPreferences p = Prefs.p(c); Set<String> want = new HashSet<>(), have = p.getStringSet("have", new HashSet<>());
    for (String x : Prefs.raw(c)) { String[] a = x.split(":"); if (a.length > 1) for (char k : a[1].toCharArray()) want.add(a[0] + "-" + k); want.add(a[0] + "-x"); }
    for (String t : want) if (!have.contains(t)) FirebaseMessaging.getInstance().subscribeToTopic(t).addOnCompleteListener(z -> { if (z.isSuccessful()) mark(c, t, true); });
    for (String t : have) if (!want.contains(t)) FirebaseMessaging.getInstance().unsubscribeFromTopic(t).addOnCompleteListener(z -> { if (z.isSuccessful()) mark(c, t, false); }); }
  static synchronized void mark(Context c, String t, boolean on) { SharedPreferences p = Prefs.p(c); Set<String> s = new HashSet<>(p.getStringSet("have", new HashSet<>())); if (on) s.add(t); else s.remove(t); p.edit().putStringSet("have", s).commit(); android.util.Log.i("Kora247", (on ? "+" : "-") + t); }
}
