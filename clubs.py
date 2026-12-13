# Club crests (owner's official files in club_logos/). Arabic name -> slug.
import os, re
CLUB_AR = {
 'الأهلي': 'ahly', 'الزمالك': 'zamalek', 'بيراميدز': 'pyramids', 'سيراميكا كليوباترا': 'ceramica', 'سيراميكا': 'ceramica',
 'الاتحاد السكندري': 'ittihad', 'المقاولون العرب': 'mokawloon', 'المقاولون': 'mokawloon', 'البنك الأهلي': 'nbe', 'مودرن سبورت': 'modern-sport',
 'زد': 'zed', 'المصري': 'masry', 'سموحة': 'smouha', 'الشرقية إنبي': 'enppi', 'إنبي': 'enppi', 'انبي': 'enppi', 'طلائع الجيش': 'talaea-elgaish',
 'غزل المحلة': 'ghazl-mahalla', 'وادي دجلة': 'wadi-degla', 'الجونة': 'gouna', 'الإسماعيلي': 'ismaily', 'حرس الحدود': 'haras-elhodoud',
 'فاركو': 'pharco', 'بتروجت': 'petrojet',
 'القناة': 'canal', 'منتخب السويس': 'montakhab-suez', 'منتخب السويس بتروجت': 'montakhab-suez', 'بترول أسيوط': 'petrol-asyut', 'أبو قير للأسمدة': 'abuqir',
 # Premier League (owner's file, 13 Dec)
 'آرسنال': 'arsenal', 'أرسنال': 'arsenal', 'أستون فيلا': 'aston-villa', 'بورنموث': 'bournemouth', 'برينتفورد': 'brentford', 'برايتون': 'brighton',
 'بيرنلي': 'burnley', 'تشيلسي': 'chelsea', 'كريستال بالاس': 'crystal-palace', 'إيفرتون': 'everton', 'فولهام': 'fulham', 'ليدز': 'leeds', 'ليدز يونايتد': 'leeds',
 'ليفربول': 'liverpool', 'مانشستر سيتي': 'man-city', 'مانشستر يونايتد': 'man-united', 'نيوكاسل': 'newcastle', 'نيوكاسل يونايتد': 'newcastle',
 'نوتنجهام فورست': 'forest', 'نوتينجهام فورست': 'forest', 'سندرلاند': 'sunderland', 'توتنهام': 'tottenham', 'وست هام': 'west-ham', 'وست هام يونايتد': 'west-ham',
 'وولفرهامبتون': 'wolves', 'وولفز': 'wolves',
}
SRC = '/home/claude/gen/club_logos'
def has(slug): return os.path.exists(f'{SRC}/{slug}.png')
def slug_of(name):
    s = CLUB_AR.get((name or '').strip())
    return s if s and has(s) else None
def tl(name, size=22, esc=lambda x: x):
    """team name with crest in front (site HTML)."""
    s = slug_of(name)
    img = (f'<img src="/assets/clubs/{s}.png" alt="" width="{size}" height="{size}" loading="lazy" '
           f'style="width: {size}px; height: {size}px; object-fit: contain; vertical-align: middle; margin-left: 6px">') if s else ''
    return img + esc(name)
_ORDER = sorted(CLUB_AR, key=len, reverse=True)
_BLOCK = ['الأهلي السعودي', 'الأهلي الليبي', 'الأهلي دبي', 'شباب الأهلي', 'المصري البورسعيدي']
def clubs_in(text):
    t = text or ''
    for b in _BLOCK:
        if b != 'المصري البورسعيدي': t = t.replace(b, ' ')
    found = []
    for n in _ORDER:
        if re.search(r'(?<![\w])[وبلف]?' + re.escape(n) + r'(?![\w])', t):
            s = CLUB_AR[n]
            if has(s) and s not in found: found.append(s)
            t = re.sub(r'(?<![\w])[وبلف]?' + re.escape(n) + r'(?![\w])', ' ', t)
    return found
