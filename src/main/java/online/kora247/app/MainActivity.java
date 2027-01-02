package online.kora247.app;
import android.Manifest; import android.app.Activity; import android.content.*; import android.content.pm.*; import android.graphics.Color; import android.net.Uri; import android.os.*; import android.provider.Settings; import android.view.*; import android.webkit.*; import android.widget.*;
import androidx.swiperefreshlayout.widget.SwipeRefreshLayout; import org.json.JSONObject;
/** The app itself: its screens live inside the app (Shell), no browser and no page of the website is ever shown (BOBOS 28 Dec 2026). */
public class MainActivity extends Activity {
  static final String HOME = MatchesWidget.SITE + "/m/index.html"; static final int INK = 0xFF0D0D0F;
  WebView w; View cover, full; WebChromeClient.CustomViewCallback fullDone; FrameLayout root; View top; SwipeRefreshLayout pull; String start = ""; boolean up; long left;

  boolean no() { return Build.VERSION.SDK_INT >= 33 && checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED; }
  @Override protected void onCreate(Bundle b) { super.onCreate(b);
    MatchesWidget.later(this, 4000); if (!no()) PushMessage.channels(this); PushMessage.topics(getApplicationContext()); Shell.open(this);
    start = address(getIntent());
    root = new FrameLayout(this); root.setBackgroundColor(INK); LinearLayout col = new LinearLayout(this); col.setOrientation(LinearLayout.VERTICAL);
    top = new View(this); top.setBackgroundColor(INK); col.addView(top, new LinearLayout.LayoutParams(-1, 0));
    pull = new SwipeRefreshLayout(this); pull.setColorSchemeColors(0xFFD01015); w = new WebView(this); w.setBackgroundColor(INK); pull.addView(w, new ViewGroup.LayoutParams(-1, -1)); col.addView(pull, new LinearLayout.LayoutParams(-1, 0, 1)); root.addView(col, new FrameLayout.LayoutParams(-1, -1));
    FrameLayout c = new FrameLayout(this); c.setBackgroundColor(INK); ImageView logo = new ImageView(this); logo.setImageResource(R.drawable.logo); logo.setAdjustViewBounds(true); float d = getResources().getDisplayMetrics().density; c.addView(logo, new FrameLayout.LayoutParams((int) (260 * d), -2, Gravity.CENTER)); cover = c; root.addView(c, new FrameLayout.LayoutParams(-1, -1));
    setContentView(root); getWindow().setStatusBarColor(Color.TRANSPARENT);
    if (Build.VERSION.SDK_INT >= 30) getWindow().setDecorFitsSystemWindows(false); else root.setSystemUiVisibility(View.SYSTEM_UI_FLAG_LAYOUT_STABLE | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN);
    root.setOnApplyWindowInsetsListener((v, i) -> { int t, z, l, r;
      if (Build.VERSION.SDK_INT >= 30) { android.graphics.Insets s = i.getInsets(WindowInsets.Type.systemBars() | WindowInsets.Type.displayCutout() | WindowInsets.Type.ime()); t = s.top; z = s.bottom; l = s.left; r = s.right; }
      else { t = i.getSystemWindowInsetTop(); z = i.getSystemWindowInsetBottom(); l = i.getSystemWindowInsetLeft(); r = i.getSystemWindowInsetRight(); }
      top.getLayoutParams().height = t; top.requestLayout(); col.setPadding(l, 0, r, z); return i; });
    pull.setOnRefreshListener(() -> { js("k247Refresh()"); new Handler(Looper.getMainLooper()).postDelayed(() -> pull.setRefreshing(false), 1500); });
    WebSettings s = w.getSettings(); s.setJavaScriptEnabled(true); s.setDomStorageEnabled(true); s.setMediaPlaybackRequiresUserGesture(false); s.setAllowFileAccess(false); s.setAllowContentAccess(false); s.setSupportZoom(false); s.setTextZoom(Math.max(90, Math.min(115, Math.round(100 * getResources().getConfiguration().fontScale))));
    w.setOverScrollMode(View.OVER_SCROLL_NEVER); w.setVerticalScrollBarEnabled(false); w.addJavascriptInterface(new Phone(), "K247App");
    if ((getApplicationInfo().flags & ApplicationInfo.FLAG_DEBUGGABLE) != 0) WebView.setWebContentsDebuggingEnabled(true);
    w.setWebViewClient(new WebViewClient() {
      @Override public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) { return Shell.serve(getApplicationContext(), r); }
      /** nothing ever takes the place of our screens: addresses of ours become a screen, the rest opens in its own app */
      @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) { Uri u = r.getUrl(); if ("kora247.online".equals(u.getHost())) js("k247Open(" + JSONObject.quote(u.toString()) + ")"); else outside(u.toString()); return true; }
      @Override public void onPageFinished(WebView v, String u) { new Handler(Looper.getMainLooper()).postDelayed(MainActivity.this::show, 2500); }
      @Override public boolean onRenderProcessGone(WebView v, RenderProcessGoneDetail x) { recreate(); return true; }
    });
    w.setWebChromeClient(new WebChromeClient() {
      @Override public void onShowCustomView(View v, CustomViewCallback k) { if (full != null) { k.onCustomViewHidden(); return; } full = v; fullDone = k; v.setBackgroundColor(Color.BLACK); root.addView(v, new FrameLayout.LayoutParams(-1, -1)); bars(false); }
      @Override public void onHideCustomView() { if (full == null) return; root.removeView(full); full = null; fullDone = null; bars(true); }
      @Override public android.graphics.Bitmap getDefaultVideoPoster() { return android.graphics.Bitmap.createBitmap(1, 1, android.graphics.Bitmap.Config.ARGB_8888); }
      @Override public boolean onConsoleMessage(ConsoleMessage m) { android.util.Log.i("Kora247", "page: " + m.message() + " " + m.lineNumber()); return true; }
    });
    w.loadUrl(HOME); }

  void bars(boolean on) { if (Build.VERSION.SDK_INT >= 30) { WindowInsetsController c = getWindow().getInsetsController(); if (c != null) { c.setSystemBarsBehavior(WindowInsetsController.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE); if (on) c.show(WindowInsets.Type.systemBars()); else c.hide(WindowInsets.Type.systemBars()); } }
    else root.setSystemUiVisibility(View.SYSTEM_UI_FLAG_LAYOUT_STABLE | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | (on ? 0 : View.SYSTEM_UI_FLAG_FULLSCREEN | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY)); }
  void show() { if (up) return; up = true; cover.animate().alpha(0).setDuration(220).withEndAction(() -> root.removeView(cover)); Shell.fresh(getApplicationContext()); }
  void js(String x) { w.evaluateJavascript(x, null); }
  static String address(Intent i) { Uri u = i == null ? null : i.getData(); return u != null && "https".equals(u.getScheme()) && "kora247.online".equals(u.getHost()) ? u.toString() : ""; }
  void outside(String u) { try { if (u.matches("(?i)(https?|mailto|tel):.*")) startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(u)).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)); } catch (ActivityNotFoundException e) { Toast.makeText(this, En.s(this, "لا يوجد تطبيق يفتح هذا الرابط", "No app can open this link"), Toast.LENGTH_SHORT).show(); } }

  @Override protected void onNewIntent(Intent i) { super.onNewIntent(i); setIntent(i); String u = address(i); if (!u.isEmpty()) { if (up) js("k247Open(" + JSONObject.quote(u) + ")"); else start = u; } }
  @Override public void onBackPressed() { if (full != null) { fullDone.onCustomViewHidden(); return; } w.evaluateJavascript("window.k247Back?k247Back():0", r -> { if (!"1".equals(r)) moveTaskToBack(true); }); }
  @Override protected void onPause() { super.onPause(); left = System.currentTimeMillis(); PushMessage.seen(this); w.evaluateJavascript("[].forEach.call(document.querySelectorAll('video'),function(x){x.pause()})", null); w.onPause(); }
  @Override protected void onResume() { super.onResume(); w.onResume(); PushMessage.seen(this); if (up) { if (Shell.ready && left > 0 && System.currentTimeMillis() - left > 3000) renew(); else Shell.fresh(getApplicationContext()); } left = 0; }
  /** new screens are in: show them now, on the same screen he left */
  void renew() { w.evaluateJavascript("location.hash", h -> { Shell.open(this); String x = h == null ? "" : h.replace("\"", ""); if (start.isEmpty() && x.matches("#[\\w/-]+")) start = HOME + x; w.clearCache(false); w.reload(); }); }
  @Override protected void onDestroy() { root.removeAllViews(); w.destroy(); super.onDestroy(); }

  /** what the screens ask of the phone (window.K247App); only our own screens are ever loaded */
  class Phone {
    @JavascriptInterface public String start() { String u = start; start = ""; return u; }
    @JavascriptInterface public String saved() { String t = Prefs.p(MainActivity.this).getString("t", ""); return t.isEmpty() ? "" : t + "|" + (Prefs.lock(MainActivity.this) ? 1 : 0); }
    @JavascriptInterface public void ready() { runOnUiThread(MainActivity.this::show); }
    @JavascriptInterface public void follow(String t, boolean ls) { if (t == null || !t.matches("[a-z0-9:,-]{0,2000}")) return; runOnUiThread(() -> { Prefs.save(MainActivity.this, t, ls); PushMessage.topics(getApplicationContext()); MatchesWidget.later(MainActivity.this, 500);
      SharedPreferences p = Prefs.own(MainActivity.this); if (no() && !p.getBoolean("asked", false)) { p.edit().putBoolean("asked", true).apply(); PushMessage.channels(MainActivity.this); if (getApplicationInfo().targetSdkVersion >= 33) requestPermissions(new String[]{Manifest.permission.POST_NOTIFICATIONS}, 1); } }); }
    /** 1 = alerts reach him, 2 = the phone is asking him now, 0 = closed: only the phone's settings can open them */
    @JavascriptInterface public int alerts() { android.app.NotificationManager m = (android.app.NotificationManager) getSystemService(NOTIFICATION_SERVICE); return Build.VERSION.SDK_INT < 24 || m.areNotificationsEnabled() ? 1 : getApplicationInfo().targetSdkVersion >= 33 && !Prefs.own(MainActivity.this).getBoolean("asked", false) ? 2 : 0; }
    @JavascriptInterface public void settings() { runOnUiThread(() -> { if (no() && shouldShowRequestPermissionRationale(Manifest.permission.POST_NOTIFICATIONS)) requestPermissions(new String[]{Manifest.permission.POST_NOTIFICATIONS}, 1);
      else startActivity(Build.VERSION.SDK_INT >= 26 ? new Intent(Settings.ACTION_APP_NOTIFICATION_SETTINGS).putExtra(Settings.EXTRA_APP_PACKAGE, getPackageName()) : new Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS, Uri.parse("package:" + getPackageName()))); }); }
    /** the two switches of «إشعاراتي»: wake = light the screen (on from the start), say = read aloud (off from the start) */
    @JavascriptInterface public boolean opt(String k) { return Prefs.p(MainActivity.this).getBoolean("o_" + k, "wake".equals(k)); }
    @JavascriptInterface public void set(String k, boolean on) { if (!"wake".equals(k) && !"say".equals(k)) return; Prefs.p(MainActivity.this).edit().putBoolean("o_" + k, on).commit(); if (on && "say".equals(k)) Loud.first(MainActivity.this); }
    /** what each voice says when it is chosen: written in gen/appweb/app.js, so a word can change with no new app */
    @JavascriptInterface public void intro(String n, String text) { if (("raneem".equals(n) || "basel".equals(n)) && text != null && text.length() > 0 && text.length() < 200) Prefs.p(MainActivity.this).edit().putString("intro_" + n, text).apply(); }
    @JavascriptInterface public String voice() { return Prefs.p(MainActivity.this).getString("voice", "raneem"); }
    @JavascriptInterface public void voice(String n) { if (!"raneem".equals(n) && !"basel".equals(n)) return; Prefs.p(MainActivity.this).edit().putString("voice", n).commit(); Loud.first(MainActivity.this); }
    /** the language of the screens; alerts, widget, lock screen and the voice follow it */
    @JavascriptInterface public void lang(String l) { if (!"en".equals(l) && !"ar".equals(l) || l.equals(Prefs.p(MainActivity.this).getString("lang", "ar"))) return; Prefs.p(MainActivity.this).edit().putString("lang", l).commit(); runOnUiThread(() -> { if (!no()) PushMessage.channels(MainActivity.this); MatchesWidget.later(MainActivity.this, 500); }); }
    /** the English voices BOBOS chose (Google names without -network/-local): written in gen/appweb/app.js, so they can change with no new app */
    @JavascriptInterface public void english(String woman, String man) { if (woman != null && man != null && woman.matches("[a-z-]{6,20}") && man.matches("[a-z-]{6,20}")) Prefs.p(MainActivity.this).edit().putString("en_raneem", woman).putString("en_basel", man).apply(); }
    /** «subscriptions made / wanted»: is this phone signed up with Google for its alerts */
    @JavascriptInterface public String signed() { java.util.Set<String> want = PushMessage.want(MainActivity.this), have = Prefs.own(MainActivity.this).getStringSet("have", new java.util.HashSet<>()); int n = 0; for (String t : want) if (have.contains(t)) n++; if (n < want.size()) PushMessage.topics(getApplicationContext()); return n + "/" + want.size(); }
    /** an alert made by the phone itself, 8 seconds later: he can lock the screen first */
    @JavascriptInterface public void test() { Loud.test(getApplicationContext(), ""); }
    /** with the words to say, so that they can be changed from the site */
    @JavascriptInterface public void test(String v) { Loud.test(getApplicationContext(), v == null || v.length() > 200 ? "" : v); }
    @JavascriptInterface public void widget() { runOnUiThread(() -> AddWidgetActivity.add(MainActivity.this)); }
    @JavascriptInterface public void share(String t, String u) { runOnUiThread(() -> startActivity(Intent.createChooser(new Intent(Intent.ACTION_SEND).setType("text/plain").putExtra(Intent.EXTRA_SUBJECT, t).putExtra(Intent.EXTRA_TEXT, t + "\n" + u), null))); }
    @JavascriptInterface public void open(String u) { runOnUiThread(() -> outside(u)); }
    /** the colour under the bottom bar goes with the chosen look */
    @JavascriptInterface public void bars(String color, boolean dark) { if (color == null || !color.matches("#[0-9a-f]{6}")) return; int c = Color.parseColor(color); runOnUiThread(() -> { root.setBackgroundColor(c); w.setBackgroundColor(dark ? c : 0xFFF1F2F5); getWindow().setNavigationBarColor(dark || Build.VERSION.SDK_INT >= 30 ? c : INK);
      int t = color.equals("#020a2a") || color.equals("#01251a") ? c : 0xFF050506; top.setBackgroundColor(t);
      if (Build.VERSION.SDK_INT >= 30) { WindowInsetsController k = getWindow().getInsetsController(); if (k != null) k.setSystemBarsAppearance(dark ? 0 : WindowInsetsController.APPEARANCE_LIGHT_NAVIGATION_BARS, WindowInsetsController.APPEARANCE_LIGHT_NAVIGATION_BARS | WindowInsetsController.APPEARANCE_LIGHT_STATUS_BARS); } }); }
  }
}
