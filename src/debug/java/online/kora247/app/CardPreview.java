package online.kora247.app;
import android.app.Activity; import android.os.Bundle; import android.widget.*;
/** Test build only: the notification cards in their three sizes. */
public class CardPreview extends Activity {
  @Override protected void onCreate(Bundle b) { super.onCreate(b); LinearLayout l = new LinearLayout(this); l.setOrientation(LinearLayout.VERTICAL); l.setBackgroundColor(0xFFF2F2F4); float d = getResources().getDisplayMetrics().density; l.setPadding((int) (30 * d), 90, (int) (30 * d), 0); setContentView(l);
    String[][] t = {{"ahly","ittihad","الأهلي","الاتحاد السكندري","0 - 1",null,"","1"},{"ahly","ittihad","الأهلي","الاتحاد السكندري","0 - 1","⚽ هدف الأهلي!","ياسين مرعي • د23","0"},{"zamalek","ismaily","الزمالك","الإسماعيلي","×","📋 التشكيل الرسمي","","0"},{"pyramids","petrojet","بيراميدز","بتروجيت","2 - 2",null,"67'","0"}};
    int[][] o = {{0,2},{0,0},{1,1},{1,0},{1,2},{2,0},{2,1},{3,2}};
    for (int[] x : o) { String[] a = t[x[0]]; RemoteViews v = Card.view(this, x[1], a[0], a[1], a[2], a[3], a[4], a[5], a[6], a[7].equals("1") ? 37 * 60000L : 0); FrameLayout f = new FrameLayout(this); LinearLayout.LayoutParams p = new LinearLayout.LayoutParams((int) ((x[1] == 2 ? 344 : 276) * d), -2); p.bottomMargin = 22; l.addView(f, p); f.addView(v.apply(this, f)); } }
}
