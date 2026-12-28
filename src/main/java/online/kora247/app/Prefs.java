package online.kora247.app;
import android.content.Context; import android.content.SharedPreferences; import java.util.*;
/** chosen clubs; the first one is the main club */
class Prefs {
  static final Map<String, String> SLUG = new HashMap<>();
  static { String[] s = {"Pyramids FC","pyramids","Al Ahly","ahly","Zamalek SC","zamalek","Al Ittihad","ittihad","Ceramica Cleopatra","ceramica","Future FC","modern-sport","Enppi","enppi","Masr","zed","AL Masry","masry","El Mokawloon","mokawloon","National Bank of Egypt","nbe","Smouha SC","smouha","Ghazl El Mehalla","ghazl-mahalla","Wadi Degla","wadi-degla","Olympic El Qanah","canal","El Geish","talaea-elgaish","Abu Qair Semad","abuqir","Petrojet","montakhab-suez","Asyut Petrol","petrol-asyut","El Gouna FC","gouna","Egypt","egypt"};
    for (int i = 0; i < s.length; i += 2) SLUG.put(s[i], s[i + 1]); }
  static SharedPreferences p(Context c) { return c.getSharedPreferences("k", 0); }
  /** what belongs to this phone only (alert subscriptions, permission asked): never copied to a new phone by the backup */
  static SharedPreferences own(Context c) { return c.getSharedPreferences("own", 0); }
  static void save(Context c, String t, boolean ls) { p(c).edit().putString("t", t).putBoolean("ls", ls).commit(); }
  static List<String> raw(Context c) { String t = p(c).getString("t", ""); return t.isEmpty() ? new ArrayList<>() : Arrays.asList(t.split(",")); }
  static List<String> clubs(Context c) { List<String> l = new ArrayList<>(); for (String x : raw(c)) l.add(x.split(":")[0]); return l; }
  static boolean lock(Context c) { return p(c).getBoolean("ls", true); }
}
