"""Which player is a story about, and his photo (BOBOS 26 Dec 2026: put the photos we have on the news about a player, without name and number).
Photos: site assets/players/<club>/<slug>.webp (map players.json). The player must be in the banner's headline (h1), or be the only one in the title.
A common name counts only when his club is part of the story."""
import json, re
SITE = '/home/claude/kora247-site'
P = json.load(open(f'{SITE}/assets/players/players.json', encoding='utf-8'))
# extra spellings; '!' in front = only when his club is in the story
ALIAS = {
 'trabzonspor/mohamed-salah': ['محمد صلاح', 'صلاح'], 'tottenham/omar-marmoush': ['عمر مرموش', 'مرموش'],
 'ahly/achraf-bencharki': ['بن شرقي'], 'ahly/soufiane-benjdida': ['بنجديدة', 'بن جديدة'], 'ahly/afsha': ['أفشة', 'محمد مجدي أفشة'], 'ahly/zizo': ['زيزو'],
 'ahly/emam-ashour': ['إمام عاشور', '!عاشور', '!إمام'], 'ahly/hussein-el-shahat': ['الشحات'], 'ahly/mounsef-bakrar': [],   # «بقرار» alone is also an ordinary word: give players=['ahly/mounsef-bakrar'] in the cardspec
 'ahly/kabaka': ['كباكا'],
 'ahly/aktay-abdallah': ['أقطاي'], 'ahly/taher-mohamed-taher': ['طاهر محمد طاهر', 'طاهر محمد', '!طاهر'], 'ahly/ahmed-nabil-koka': ['أحمد نبيل كوكا', 'نبيل كوكا', '!كوكا'],
 'ahly/mostafa-shobeir': ['مصطفى شوبير', '!شوبير'], 'ahly/youssef-belammari': ['بلعمري', 'بن العمري'], 'ahly/achraf-dari': ['أشرف داري', '!داري'], 'ahly/karim-el-debes': ['كريم الدبيس', 'الدبيس'],
 'ahly/omar-el-saey': ['عمر الساعي', '!الساعي'], 'ahly/omar-moawad': ['عمر معوض', '!معوض', 'عمر سيد معوض'], 'ahly/yassin-marei': ['ياسين مرعي', '!مرعي'], 'ahly/mohamed-hany': ['محمد هاني', '!هاني'],
 'ahly/marwan-attia': ['مروان عطية', '!مروان', '!عطية'], 'ahly/akram-tawfik': ['أكرم توفيق', '!أكرم'], 'ahly/reda-slim': ['رضا سليم'], 'ahly/mohamed-el-shenawy': ['محمد الشناوي', '!الشناوي'], 'ahly/yasser-ibrahim': ['ياسر إبراهيم'], 'ahly/karim-fouad': ['كريم فؤاد'],
 'ahly/amr-el-gazzar': ['عمرو الجزار', '!الجزار'], 'ahly/hady-riad': ['هادي رياض'],
 'zamalek/oday-dabbagh': ['عدي الدباغ', 'الدباغ'], 'zamalek/chico-banza': ['بانزا'], 'zamalek/ahmed-fatouh': ['أحمد فتوح', 'فتوح'], 'zamalek/mahmoud-bentayg': ['بنتايج', 'بنتايك'], 'zamalek/mahmoud-hamdi-el-wensh': ['الونش'],
 'zamalek/abdalla-el-said': ['عبد الله السعيد', '!السعيد'], 'zamalek/ahmed-esho': ['إيشو'], 'zamalek/ahmed-jafeli': ['الجفالي'], 'zamalek/adam-kaied': ['آدم كايد', 'كايد'], 'zamalek/omar-gaber': ['عمر جابر', '!جابر'],
 'zamalek/naser-mansy': ['ناصر منسي', '!منسي'], 'zamalek/ahmed-sherif': ['أحمد شريف', '!شريف'], 'zamalek/hossam-ashraf': ['حسام أشرف'], 'zamalek/mohamed-shehata': ['محمد شحاتة', '!شحاتة'], 'zamalek/ahmed-rabie': ['أحمد ربيع', '!ربيع'],
 'zamalek/mohamed-awad': ['محمد عواد', '!عواد'], 'zamalek/mohamed-sobhi': ['محمد صبحي'], 'zamalek/al-mahdi-soliman': ['المهدي سليمان', 'مهدي سليمان', '!المهدي'], 'zamalek/mostafa-el-zenary': ['الزناري'], 'zamalek/amr-nasser': ['عمرو ناصر'],
 'pyramids/walid-el-karti': ['الكرتي'], 'pyramids/mohanad-lasheen': ['مهند لاشين', 'لاشين'], 'pyramids/mostafa-zico': ['مصطفى زيكو', '!زيكو'], 'pyramids/ahmed-atef-otta': ['أحمد عاطف قطة', '!قطة'], 'pyramids/mahmoud-marei': ['محمود مرعي'],
 'pyramids/ahmed-el-shenawy': ['أحمد الشناوي'], 'pyramids/mohamed-chibi': ['الشيبي'], 'pyramids/ewerton': ['إيفرتون داسيلفا'], 'pyramids/youssef-obama': ['يوسف أوباما', '!أوباما'], 'pyramids/mostafa-fathi': ['مصطفى فتحي'],
 'pyramids/nadhir-benbouali': ['بن بوعلي'], 'pyramids/ahmed-abdelkader': ['أحمد عبد القادر', 'عبد القادر'], 'pyramids/mohamed-el-gabbas': ['الجباس'], 'pyramids/odeh-fakhouri': ['الفاخوري', 'فاخوري'], 'pyramids/mahmoud-zalaka': ['زلاكة'], 'pyramids/mesho': ['!ميشو'],
}
# full names that other people share: need the club too
COMMON = {'أحمد عيد', 'أحمد رضا', 'محمد عبد الله', 'محمد رأفت', 'محمد إسماعيل', 'محمد إبراهيم', 'محمد السيد', 'أحمد حسام', 'محمد فرج', 'محمد حمد', 'أحمد فوزي', 'أحمد توفيق', 'محمد حمدي', 'خالد عوض', 'محمود الشناوي', 'أحمد سامي', 'حسن طارق', 'علي محمود', 'محمود صلاح', 'توفيق محمد', 'معاذ إبراهيم', 'السيد أسامة', 'محمود جاد', 'محمد صبحي', 'عمرو ناصر', 'ناصر ماهر', 'أحمد صفوت'}
# other people: these words are taken out before looking
NOT = ['إبراهيم صلاح', 'عاصم صلاح', 'صلاح محسن', 'صلاح الدين', 'خالد صلاح', 'أحمد شوبير', 'أحمد حسام ميدو', 'محمد شريف', 'محمود شريف', 'حسين عاشور', 'مصطفى شحاتة', 'حسن شحاتة', 'صلاح عبد الله', 'هاني أبو ريدة', 'هاني سعيد', 'هاني رمزي', 'جابر عصفور', 'عبد الواحد السيد', 'أحمد شوقي', 'كأس الشحات', 'حسام فتوح', 'صلاح سليمان', 'أحمد عبد القادر عثمان', 'مجدي عبد الغني', 'إكرامي الشحات', 'زيزو الصغير', 'هاني العجيزي', 'إفرتون', 'مروان حمدي', 'مروان محسن', 'ربيع ياسين', 'محمد مرعي', 'معوض عوض', 'سيد معوض ', 'مصطفى الشناوي']
B = lambda n: r'(?<!\w)[وبلف]?' + re.escape(n) + r'(?!\w)'
_L = []
for _c, _m in P.items():
    for _s, _p in _m.items():
        k = f'{_c}/{_s}'
        names = [('!' if _p['ar'] in COMMON else '') + _p['ar']] + ALIAS.get(k, [])
        for n in names: _L.append((n.lstrip('!'), n.startswith('!'), k))
_L.sort(key=lambda x: -len(x[0]))


def find(text, clubs):
    """[club/slug] in the order they are named"""
    t = re.sub(r'<[^>]+>', ' ', text or '')
    for w in NOT: t = re.sub(B(w), lambda m: ' ' * len(m[0]), t)
    hit = {}
    for n, need, k in _L:
        if n not in t: continue
        if need and k.split('/')[0] not in clubs: continue
        m = re.search(B(n), t)
        if m:
            hit.setdefault(k, m.start()); t = re.sub(B(n), lambda m: ' ' * len(m[0]), t)
    return sorted(hit, key=hit.get)


# stories where the headline does not say it by itself (or would mislead)
SET = {
 'ahly-bekrar-returns-squad-ceramica-staff-rejects-january-exit': ['ahly/mounsef-bakrar'],
 'moncef-bakrar-rijeka-loan-offer-450-thousand-ahly-asks-million-plus-two-million-option': ['ahly/mounsef-bakrar'],
 'bakrar-asks-ahly-guaranteed-minutes-or-leave-january-algerian-belgian-clubs-watching': ['ahly/mounsef-bakrar'],
 'gomes-ahly-zizo': [],
 'official-richarlison-joins-trabzonspor-january-1-until-2029-eight-million-salah-fabinho': [],
 'ahly-keeps-morsy-riyad': ['ahly/yassin-marei', 'ahly/hady-riad'],
 'qamsan-delays-mohamed-abdallah-omar-moawad-future-ahly-january': ['ahly/mohamed-abdallah', 'ahly/omar-moawad'],
 'ahly-komsan-scolds-ali-mahmoud-halftime-raja': ['ahly/ali-mahmoud'],
 'yasser-ibrahim-shabab-offer-rejected-numbers-renewal-crisis-ahly': ['ahly/yasser-ibrahim'],
 'zamalek-kayed-returns-smouha': ['zamalek/adam-kaied'],
}


def of(a, clubs):
    """photos for one story (at most two players): the players in the banner's headline. cardspec players=[...] / noplayer=True overrule."""
    cs = a.get('cardspec') or {}
    if cs.get('photo'): return []
    if cs.get('players') is not None: return cs['players']
    if a['id'] in SET: return SET[a['id']]
    if cs.get('noplayer') or re.search(r'\d+\s*[-–]\s*\d+', re.sub(r'<[^>]+>', ' ', cs.get('h1', '') + ' ' + (cs.get('big') or ''))): return []   # a result shows the two crests
    h = find(cs.get('h1', ''), set(clubs) | ({a['club']} if a.get('club') else set()))
    return h if len(h) <= 2 else []


def img(k):
    c, s = k.split('/'); return f'{SITE}/assets/players/{c}/{s}.webp', bool(P[c][s].get('bust'))
