package online.kora247.app;
import android.app.*; import android.content.*; import android.graphics.*; import android.os.*; import android.view.View; import android.widget.RemoteViews; import java.util.*;
/** The match as a glass bubble in the notification: the ground takes the two clubs' colours (home on the right, like everywhere), crests, score, minute (BOBOS 28 Dec 2026). */
class Card {
  static final Map<String, Integer> COL = new HashMap<>();
  static { Object[] o = {"ahly",0xFFC8141C,"zamalek",0xFFD5DAE4,"pyramids",0xFF3F9BD0,"ittihad",0xFF128A3E,"masry",0xFF0E7A34,"ismaily",0xFFE8B800,"ceramica",0xFFC96A12,"zed",0xFF16875F,"mokawloon",0xFFD9B414,"nbe",0xFF3C8C3C,"smouha",0xFF2A4FB0,"ghazl-mahalla",0xFFC01A1A,"wadi-degla",0xFFD8B40E,"canal",0xFF1F5FA8,"talaea-elgaish",0xFFB81C1C,"abuqir",0xFF2F63B8,"montakhab-suez",0xFF1C3FB8,"petrol-asyut",0xFF1E86D8,"gouna",0xFFE06A1E,"flag-egypt",0xFFC01A1A,"egypt",0xFFC01A1A}; for (int i = 0; i < o.length; i += 2) COL.put((String) o[i], (Integer) o[i + 1]); }
  /** the strongest colour of the crest, for clubs not in the list */
  static int color(Context c, String slug) { Integer k = COL.get(slug); if (k != null) return k; Bitmap b = slug == null || slug.isEmpty() ? null : MatchesWidget.load(c, slug); if (b == null) return 0xFF4A4F5C;
    Bitmap s = Bitmap.createScaledBitmap(b, 32, 32, true); float[] sum = new float[12], h = new float[3]; float[][] rgb = new float[12][3]; float grey = 0;
    for (int y = 0; y < 32; y++) for (int x = 0; x < 32; x++) { int p = s.getPixel(x, y); if (Color.alpha(p) < 160) continue; Color.colorToHSV(p, h); if (h[1] < .3f || h[2] < .2f) { grey += .25f; continue; } int i = (int) (h[0] / 30) % 12; float w = h[1] * h[2]; sum[i] += w; rgb[i][0] += w * Color.red(p); rgb[i][1] += w * Color.green(p); rgb[i][2] += w * Color.blue(p); }
    int m = 0; for (int i = 1; i < 12; i++) if (sum[i] > sum[m]) m = i; int r = sum[m] < 6 ? 0xFF5A6070 : Color.rgb((int) (rgb[m][0] / sum[m]), (int) (rgb[m][1] / sum[m]), (int) (rgb[m][2] / sum[m])); COL.put(slug, r); return r; }
  static int mix(int a, int b, float t) { return Color.argb(255, (int) (Color.red(a) * (1 - t) + Color.red(b) * t), (int) (Color.green(a) * (1 - t) + Color.green(b) * t), (int) (Color.blue(a) * (1 - t) + Color.blue(b) * t)); }
  static int deep(int c) { float l = (.3f * Color.red(c) + .59f * Color.green(c) + .11f * Color.blue(c)) / 255; return mix(c, 0xFF000000, l > .7f ? .42f : l > .5f ? .3f : .12f); }

  /** the ground of the WHOLE notification (BOBOS 28 Dec: no frame around it): the layouts let it run far over their edges and the phone cuts it to its own rounded shape */
  static Bitmap ground(Context c, String hs, String as) { int W = 480, H = 160; Bitmap b = Bitmap.createBitmap(W, H, Bitmap.Config.ARGB_8888); Canvas k = new Canvas(b); Paint p = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.DITHER_FLAG); int hc = deep(color(c, hs)), ac = deep(color(c, as)), ink = 0xFF15161C;
    p.setShader(new LinearGradient(0, H * .3f, W, H * .7f, new int[]{ac, ac, mix(ac, ink, .55f), ink, mix(hc, ink, .55f), hc, hc}, new float[]{0, .12f, .33f, .5f, .67f, .88f, 1}, Shader.TileMode.CLAMP)); p.setAlpha(236); k.drawRect(0, 0, W, H, p); p.setAlpha(255);
    p.setShader(new LinearGradient(0, 0, 0, H, new int[]{0x30FFFFFF, 0x24FFFFFF, 0x05FFFFFF, 0x26000000}, new float[]{0, .35f, .55f, 1}, Shader.TileMode.CLAMP)); k.drawRect(0, 0, W, H, p); return b; }

  /** size: 0 = folded (one line), 1 = pop-up, 2 = open */
  static Bitmap draw(Context c, int size, String hs, String as, String hn, String an, String mid, String title, String sub, boolean clock) {
    float d = MatchesWidget.px(c), W = (size == 2 ? 376 : 324) * d, H = (size == 0 ? 48 : size == 1 ? 84 : title != null ? 136 : 118) * d; Bitmap b = Bitmap.createBitmap((int) W, (int) H, Bitmap.Config.ARGB_8888); Canvas k = new Canvas(b); Paint p = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.FILTER_BITMAP_FLAG);
    p.setTextAlign(Paint.Align.CENTER);
    float cx = W / 2; p.setShadowLayer(3 * d, 0, d, 0xB0000000);
    if (size == 0) { float cr = 32 * d, y = (H - cr) / 2; MatchesWidget.crest(c, k, p, hs, W - 7 * d - cr, y, cr); MatchesWidget.crest(c, k, p, as, 7 * d, y, cr); boolean two = clock || title != null || (sub != null && !sub.isEmpty());
      float room = cx - 38 * d - 42 * d; MatchesWidget.name(c, k, p, hn, cx + 38 * d + room / 2, H / 2, room, d); MatchesWidget.name(c, k, p, an, cx - 38 * d - room / 2, H / 2, room, d); text(c, k, p, mid, cx, two ? 23 * d : H / 2 + 8 * d, 21, 64 * d, true, d);
      if (sub != null && sub.endsWith("'") && title == null && !clock) { pill(k, p, cx, H - 18 * d, 46 * d, 15 * d, d); text(c, k, p, sub, cx + 5 * d, H - 6.5f * d, 11.5f, 40 * d, true, d); return b; }
      if (two && !clock) text(c, k, p, title != null ? title.contains("هدف ") ? "هدف!" : title.replaceAll("[^\\u0600-\\u06FF0-9 ]", "").replace("تجربة", "").trim() : sub, cx, 39 * d, 11, 72 * d, false, d); return b; }
    float top = 0; if (title != null) { top = (size == 1 ? 22 : 28) * d; p.clearShadowLayer(); p.setTypeface(MatchesWidget.tf(c, "arabic-900")); p.setTextSize((size == 1 ? 13 : 15.5f) * d); float w = Math.min(W * .74f, p.measureText(title) + 44 * d); Path t = new Path(); t.moveTo(cx - w / 2, d); t.lineTo(cx + w / 2, d); t.lineTo(cx + w / 2 - 13 * d, top); t.lineTo(cx - w / 2 + 13 * d, top); t.close(); p.setColor(0x3DFFFFFF); k.drawPath(t, p); p.setShadowLayer(3 * d, 0, d, 0xB0000000); text(c, k, p, title, cx, top - (size == 1 ? 6.5f : 8.5f) * d, size == 1 ? 13 : 15.5f, w - 24 * d, false, d); }
    float cr = (size == 1 ? 36 : 58) * d, y = title != null ? top + (size == 1 ? -8 : -10) * d : (size == 1 ? 8 : 14) * d, side = (size == 1 ? 46 : 58) * d, hx = W - side, ax = side; if (title != null && size == 2) y = 24 * d; if (title != null && size == 1) y = 14 * d;
    MatchesWidget.crest(c, k, p, hs, hx - cr / 2, y, cr); MatchesWidget.crest(c, k, p, as, ax - cr / 2, y, cr); float ny = y + cr + (size == 1 ? 14 : 19) * d; text(c, k, p, hn, hx, ny, size == 1 ? 13 : 16, (size == 1 ? 80 : 98) * d, false, d); text(c, k, p, an, ax, ny, size == 1 ? 13 : 16, (size == 1 ? 80 : 98) * d, false, d);
    float my = size == 1 ? (title != null ? 52 : 44) * d : (title != null ? 74 : 60) * d; text(c, k, p, mid, cx, my, (size == 1 ? 28 : 40) * (mid.equals("×") ? 1.4f : 1), 116 * d, true, d);
    if (sub != null && sub.endsWith("'") && !clock) { float w = (size == 1 ? 58 : 74) * d, z = (size == 1 ? 20 : 27) * d, by = H - (size == 1 ? 8 : 13) * d; pill(k, p, cx, by - z, w, z, d); text(c, k, p, sub, cx + 6 * d, by - z * .29f, size == 1 ? 13 : 17, 60 * d, true, d); return b; }
    if (sub != null && !sub.isEmpty() && !clock) text(c, k, p, sub, cx, my + (size == 1 ? 19 : 28) * d, size == 1 ? 12.5f : 15, (size == 1 ? 96 : 106) * d, false, d);
    return b; }
  static void pill(Canvas k, Paint p, float cx, float y, float w, float h, float d) { p.clearShadowLayer(); RectF o = new RectF(cx - w / 2, y, cx + w / 2, y + h); p.setColor(0x59000000); k.drawRoundRect(o, h / 2, h / 2, p); p.setStyle(Paint.Style.STROKE); p.setStrokeWidth(d); p.setColor(0x40FFFFFF); k.drawRoundRect(o, h / 2, h / 2, p); p.setStyle(Paint.Style.FILL); p.setColor(0xFF22E55C); k.drawCircle(cx - w / 2 + h * .5f, y + h / 2, h * .16f, p); }
  static void text(Context c, Canvas k, Paint p, String s, float x, float y, float z, float room, boolean num, float d) { if (s == null) return; p.setTypeface(MatchesWidget.tf(c, num && !s.matches(".*[\\u0600-\\u06FF].*") ? "latin-900" : "arabic-900")); p.setColor(Color.WHITE); p.setTextAlign(Paint.Align.CENTER); do p.setTextSize(z * d); while (p.measureText(s) > room && (z -= .5f) > 9); k.drawText(s, x, y, p); }

  static RemoteViews view(Context c, int size, String hs, String as, String hn, String an, String mid, String title, String sub, long clock) {
    RemoteViews v = new RemoteViews(c.getPackageName(), size == 0 ? R.layout.card0 : size == 1 ? R.layout.card1 : R.layout.card2); v.setImageViewBitmap(R.id.ground, ground(c, hs, as)); v.setImageViewBitmap(R.id.pic, draw(c, size, hs, as, hn, an, mid, title, sub, clock > 0)); v.setContentDescription(R.id.pic, (title == null ? "" : title + " ") + hn + " " + mid + " " + an);
    v.setViewVisibility(R.id.chip, clock > 0 ? View.VISIBLE : View.GONE); if (clock > 0) v.setChronometer(R.id.clock, SystemClock.elapsedRealtime() - clock, null, true); return v; }
  /** clock = milliseconds already played, 0 = no running minute */
  static void on(Context c, Notification.Builder b, String hs, String as, String hn, String an, String mid, String title, String sub, long clock) {
    b.setStyle(new Notification.DecoratedCustomViewStyle()).setCustomContentView(view(c, 0, hs, as, hn, an, mid, title, sub, clock)).setCustomHeadsUpContentView(view(c, 1, hs, as, hn, an, mid, title, sub, clock)).setCustomBigContentView(view(c, 2, hs, as, hn, an, mid, title, sub, clock)); }
}
