package online.kora247.app;
import android.app.*; import android.content.*; import android.graphics.*; import android.net.Uri; import android.os.Build;
import com.google.firebase.messaging.*; import java.net.*; import java.util.*;
/** Alerts come straight to the app (Firebase topics «club-kind»), no browser. kind x = only refresh the widget and the lock-screen score. */
public class PushMessage extends FirebaseMessagingService {
  /** one channel per sound: the goal cheer and the referee's whistles are the ones of the site's match page, the others are the tones BOBOS chose (all his files).
      Android never changes the sound of a channel that exists: a new sound needs new channel names (goal2, goal3 ...). */
  static final Object[][] CH = {{"goal4", "الأهداف", R.raw.goal, "Goals"}, {"start4", "بداية المباراة", R.raw.whistle_start, "Kick-off"}, {"end4", "نهاية المباراة", R.raw.whistle_end, "Full-time"}, {"lineup4", "التشكيل", R.raw.lineup, "Line-ups"}, {"before4", "قبل المباراة", R.raw.before, "Before the match"}, {"news4", "الأخبار", R.raw.news, "News"}, {"cancel4", "إلغاء هدف", R.raw.cancelled, "Goal disallowed"}};
  static final String[] OLD = {"g", "l", "b", "s", "n", "goal2", "start2", "end2", "lineup2", "before2", "news2", "goal3", "start3", "end3", "lineup3", "before3", "news3"};
  static int channel(String k, String title) { String t = title == null ? "" : title; return k.equals("g") ? t.contains("أُلغي") ? 6 : 0 : k.equals("s") ? t.contains("انتهت") ? 2 : 1 : k.equals("l") ? 3 : k.equals("b") ? 4 : 5; }
  static Uri sound(Context c, Object[] ch) { return Uri.parse("android.resource://" + c.getPackageName() + "/" + ch[2]); }
  static void channels(Context c) { if (Build.VERSION.SDK_INT < 26) return; NotificationManager m = (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE);
    for (String o : OLD) m.deleteNotificationChannel(o);
    android.media.AudioAttributes a = new android.media.AudioAttributes.Builder().setUsage(android.media.AudioAttributes.USAGE_NOTIFICATION).setContentType(android.media.AudioAttributes.CONTENT_TYPE_SONIFICATION).build();
    for (Object[] x : CH) { NotificationChannel n = new NotificationChannel((String) x[0], En.on(c) ? (String) x[3] : (String) x[1], x[0].equals("news4") ? NotificationManager.IMPORTANCE_DEFAULT : NotificationManager.IMPORTANCE_HIGH); n.setSound(sound(c, x), a); n.enableVibration(true); m.createNotificationChannel(n); } }

  @Override public void onMessageReceived(RemoteMessage r) { take(this, new HashMap<>(r.getData())); }
  static void take(Context x, Map<String, String> d) { String k = d.get("k"), t0 = d.get("t"); if (k == null) return; if (!k.equals("x")) En.over(x, d);
    if (!k.equals("x")) show(x, k, d.get("t"), d.get("b"), d.get("u"), d.get("g"), d.get("i"), d);
    if (!k.equals("x")) Loud.wake(x);
    try { MatchesWidget.work(x.getApplicationContext()); } catch (Throwable t) { android.util.Log.e("Kora247", "refresh", t); }   // after the alert: the lock-screen score goes back on top of it
    if (!k.equals("x")) Loud.say(x.getApplicationContext(), k, t0, d.get("q"), d.get("say")); }

  static void show(Context c, String k, String title, String text, String url, String tag, String img, Map<String, String> d) {
    NotificationManager m = (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE); Notification.Builder b;
    Object[] ch = CH[d.get("ch") == null ? channel(k, title) : Integer.parseInt(d.get("ch"))]; channels(c);
    if (Build.VERSION.SDK_INT >= 26) b = new Notification.Builder(c, (String) ch[0]); else b = new Notification.Builder(c).setPriority(Notification.PRIORITY_HIGH).setDefaults(Notification.DEFAULT_VIBRATE).setSound(sound(c, ch));
    Uri u = Uri.parse(url == null || !url.startsWith(MatchesWidget.SITE + "/") ? MatchesWidget.SITE + "/m/?a=3" : url.replace("/m/?a=2", "/m/?a=3"));
    b.setSmallIcon(R.drawable.ic_notify).setColor(0xFFD01015).setContentTitle(title).setContentText(text).setGroup("a" + (tag == null || tag.isEmpty() ? "" + System.currentTimeMillis() : tag)).setAutoCancel(true).setShowWhen(true).setVisibility(Notification.VISIBILITY_PUBLIC)
     .setStyle(new Notification.BigTextStyle().bigText(text))
     .setContentIntent(PendingIntent.getActivity(c, u.hashCode(), new Intent(Intent.ACTION_VIEW, u, c, MainActivity.class), PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE));
    if (k.equals("n")) b.setContentTitle(text).setContentText(En.s(c, "اضغط لقراءة الخبر", "Tap to read the story")).setStyle(new Notification.BigTextStyle().bigText(En.s(c, "اضغط لقراءة الخبر", "Tap to read the story")).setBigContentTitle(text));
    String hs = d.get("hs"), as = d.get("as"); if (hs != null && as != null) try { Card.on(c, b, hs, as, d.get("hn"), d.get("an"), d.get("m"), title, d.get("s"), 0); } catch (Throwable e) { android.util.Log.e("Kora247", "card", e); }
    if (img != null && img.startsWith(MatchesWidget.SITE + "/")) try { HttpURLConnection h = (HttpURLConnection) new URL(img).openConnection(); h.setConnectTimeout(4000); h.setReadTimeout(4000); Bitmap p = BitmapFactory.decodeStream(h.getInputStream()); if (p != null) b.setLargeIcon(p).setStyle(new Notification.BigPictureStyle().bigPicture(p).bigLargeIcon((Bitmap) null).setBigContentTitle(text)); } catch (Exception e) { /* text only */ }
    m.notify(tag == null || tag.isEmpty() ? "" + System.currentTimeMillis() : tag, 3, b.build()); }

  /** the app is open: its alerts are read, so the number on the icon goes away (the lock-screen score, id 7, stays) */
  static void seen(Context c) { NotificationManager m = (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE); try { for (android.service.notification.StatusBarNotification n : m.getActiveNotifications()) if (n.getId() != 7) m.cancel(n.getTag(), n.getId()); } catch (RuntimeException e) { /* nothing to clear */ } }

  static Set<String> want(Context c) { Set<String> w = new HashSet<>(); for (String x : Prefs.raw(c)) { String[] a = x.split(":"); if (a.length > 1) for (char k : a[1].toCharArray()) w.add(a[0] + "-" + k); w.add(a[0] + "-x"); } return w; }
  /** subscribe to exactly the chosen topics; what fails (no network) is tried again at the next start */
  static void topics(Context c) { SharedPreferences p = Prefs.own(c); Set<String> want = want(c), have = p.getStringSet("have", new HashSet<>());
    for (String t : want) if (!have.contains(t)) FirebaseMessaging.getInstance().subscribeToTopic(t).addOnCompleteListener(z -> { if (z.isSuccessful()) mark(c, t, true); });
    for (String t : have) if (!want.contains(t)) FirebaseMessaging.getInstance().unsubscribeFromTopic(t).addOnCompleteListener(z -> { if (z.isSuccessful()) mark(c, t, false); }); }
  static synchronized void mark(Context c, String t, boolean on) { SharedPreferences p = Prefs.own(c); Set<String> s = new HashSet<>(p.getStringSet("have", new HashSet<>())); if (on) s.add(t); else s.remove(t); p.edit().putStringSet("have", s).commit(); android.util.Log.i("Kora247", (on ? "+" : "-") + t); }
}
