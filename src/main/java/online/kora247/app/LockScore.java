package online.kora247.app;
import android.app.*; import android.content.*; import android.graphics.*; import android.net.Uri; import android.os.Build; import java.util.*;
/** The score of my clubs on the lock screen while they play: one quiet notification per match, the minute runs by itself. */
class LockScore {
  static final String CH = "live2";   // high like the alerts, so that the newest post of the score stands ABOVE them (BOBOS 28 Dec); silent, never pops up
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
    if (Build.VERSION.SDK_INT >= 26) { NotificationChannel ch = new NotificationChannel(CH, En.s(c, "النتيجة على شاشة القفل", "Score on the lock screen"), NotificationManager.IMPORTANCE_HIGH); ch.setSound(null, null); ch.enableVibration(false); ch.setShowBadge(false); ch.setLockscreenVisibility(Notification.VISIBILITY_PUBLIC); m.deleteNotificationChannel("live"); m.createNotificationChannel(ch); b = new Notification.Builder(c, CH); }
    else b = new Notification.Builder(c);
    String score = x.home + "  " + x.gh + " - " + x.ga + "  " + x.away; boolean run = x.st.equals("1H") || x.st.equals("2H"), ht = x.st.equals("HT");
    b.setSmallIcon(R.drawable.ic_notify).setColor(0xFFD01015).setContentTitle(score).setContentText(x.done() ? En.s(c, "انتهت المباراة", "Full-time") : ht ? En.s(c, "استراحة بين الشوطين", "Half-time") : x.st.equals("P") ? En.s(c, "ركلات الترجيح", "Penalties") : x.st.equals("2H") ? En.s(c, "الشوط الثاني", "Second half") : x.st.equals("1H") ? En.s(c, "الشوط الأول", "First half") : En.s(c, "المباراة مستمرة", "Match in play"))
     .setGroup("m" + x.id).setOnlyAlertOnce(true).setOngoing(!x.done()).setAutoCancel(x.done()).setVisibility(Notification.VISIBILITY_PUBLIC).setCategory(Build.VERSION.SDK_INT >= 28 ? Notification.CATEGORY_EVENT : Notification.CATEGORY_STATUS)
     .setContentIntent(PendingIntent.getActivity(c, (int) x.id, new Intent(Intent.ACTION_VIEW, Uri.parse(MatchesWidget.SITE + "/m/?a=3#match/" + x.id), c, MainActivity.class), PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE));
    boolean tick = run && x.min > 0 && x.min < (x.st.equals("1H") ? 45 : 60); b.setShowWhen(false).setWhen(System.currentTimeMillis()); if (Build.VERSION.SDK_INT >= 26) b.setGroupAlertBehavior(Notification.GROUP_ALERT_SUMMARY);
    Card.on(c, b, x.hc, x.ac, x.home, x.away, x.ga + " - " + x.gh, null, x.done() ? En.s(c, "انتهت", "Full-time") : ht ? En.s(c, "استراحة", "Half-time") : x.st.equals("P") ? En.s(c, "ركلات الترجيح", "Penalties") : run && x.min > 0 ? (x.st.equals("1H") && x.min >= 45 ? "45+'" : x.min >= 90 ? "90+'" : x.min + "'") : En.s(c, "مباشر", "Live"), tick ? x.min * 60000L : 0);   // drawn left to right: away left, home right
    if (x.done() && Build.VERSION.SDK_INT >= 26) b.setTimeoutAfter(3 * 3600000L);
    return b.build();
  }
}
