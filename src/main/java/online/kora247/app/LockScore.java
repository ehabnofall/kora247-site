package online.kora247.app;
import android.app.*; import android.content.*; import android.graphics.*; import android.net.Uri; import android.os.Build; import java.util.*;
/** The score of my clubs on the lock screen while they play: one quiet notification per match, the minute runs by itself. */
class LockScore {
  static final String CH = "live";
  static void show(Context c, List<MatchesWidget.Match> l, long now) {
    NotificationManager m = (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE); SharedPreferences p = Prefs.p(c); Set<String> was = new HashSet<>(p.getStringSet("on", new HashSet<>())), is = new HashSet<>();
    List<String> t = Prefs.clubs(c); boolean ok = Prefs.lock(c) && !t.isEmpty() && (Build.VERSION.SDK_INT < 24 || m.areNotificationsEnabled());
    if (l != null) for (MatchesWidget.Match x : l) { if (!x.mine) continue; String id = "" + x.id;
      if (ok && x.live()) { is.add(id); m.notify(id, 7, make(c, m, x, now)); was.remove(id); }
      else if (ok && x.done() && was.remove(id)) m.notify(id, 7, make(c, m, x, now)); }   // the last word: final score, can be swiped away
    if (!ok || l != null) for (String id : was) m.cancel(id, 7);
    p.edit().putStringSet("on", is).apply();
  }
  static Notification make(Context c, NotificationManager m, MatchesWidget.Match x, long now) {
    Notification.Builder b;
    if (Build.VERSION.SDK_INT >= 26) { NotificationChannel ch = new NotificationChannel(CH, "النتيجة على شاشة القفل", NotificationManager.IMPORTANCE_DEFAULT); ch.setSound(null, null); ch.enableVibration(false); ch.setShowBadge(false); ch.setLockscreenVisibility(Notification.VISIBILITY_PUBLIC); m.createNotificationChannel(ch); b = new Notification.Builder(c, CH); }
    else b = new Notification.Builder(c);
    String score = x.home + "  " + x.gh + " - " + x.ga + "  " + x.away; boolean run = x.st.equals("1H") || x.st.equals("2H"), ht = x.st.equals("HT");
    b.setSmallIcon(R.drawable.ic_notify).setColor(0xFFD01015).setContentTitle(score).setContentText(x.done() ? "انتهت المباراة" : ht ? "استراحة بين الشوطين" : x.st.equals("P") ? "ركلات الترجيح" : x.st.equals("2H") ? "الشوط الثاني" : x.st.equals("1H") ? "الشوط الأول" : "المباراة مستمرة")
     .setLargeIcon(crests(c, x)).setOnlyAlertOnce(true).setOngoing(!x.done()).setAutoCancel(x.done()).setVisibility(Notification.VISIBILITY_PUBLIC).setCategory(Build.VERSION.SDK_INT >= 28 ? Notification.CATEGORY_EVENT : Notification.CATEGORY_STATUS)
     .setContentIntent(PendingIntent.getActivity(c, (int) x.id, new Intent(Intent.ACTION_VIEW, Uri.parse(MatchesWidget.SITE + "/m/?a=3#match/" + x.id), c, MainActivity.class), PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE));
    boolean tick = run && x.min > 0 && x.min < (x.st.equals("1H") ? 45 : 60); b.setShowWhen(false);
    Card.on(c, b, x.hc, x.ac, x.home, x.away, x.ga + " - " + x.gh, null, x.done() ? "انتهت" : ht ? "استراحة" : x.st.equals("P") ? "ركلات الترجيح" : run && x.min > 0 ? (x.st.equals("1H") && x.min >= 45 ? "45+'" : x.min >= 90 ? "90+'" : x.min + "'") : "مباشر", tick ? x.min * 60000L : 0);   // drawn left to right: away left, home right
    if (x.done() && Build.VERSION.SDK_INT >= 26) b.setTimeoutAfter(3 * 3600000L);
    return b.build();
  }
  static Bitmap crests(Context c, MatchesWidget.Match x) { int s = 192; Bitmap b = Bitmap.createBitmap(s, s, Bitmap.Config.ARGB_8888); Canvas k = new Canvas(b); Paint p = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.FILTER_BITMAP_FLAG);
    MatchesWidget.crest(c, k, p, x.hc, 88, 6, 102); MatchesWidget.crest(c, k, p, x.ac, 2, 84, 102); return b; }
}
