"""clubs of the seven big leagues -> kora247-site/m/v/<voice>/<id>.pcm ; the app fetches each one once (Loud.java clip()). Order = the order of the recordings."""
import split,numpy as np,os,re,json,unicodedata,sys
N=[x.strip() for x in """Arsenal|Manchester City|Brighton|Liverpool|Leeds|Brentford|Chelsea|Aston Villa|Newcastle|Bournemouth|Hull City|Tottenham|Nottingham Forest|Everton|Manchester United|Sunderland|Coventry|Fulham|Crystal Palace|Ipswich|Barcelona|Real Madrid|Atletico Madrid|Real Betis|Sevilla|Athletic Club|Villarreal|Real Sociedad|Alaves|Espanyol|Rayo Vallecano|Racing Santander|Deportivo La Coruna
Osasuna|Valencia|Getafe|Celta Vigo|Levante|Elche|Malaga|Lazio|Inter|AC Milan|AS Roma|Como|Juventus|Frosinone|Bologna|Atalanta|Napoli|Torino|Monza|Cagliari|Genoa|Sassuolo|Lecce|Fiorentina|Udinese|Venezia|Parma|Bayer Leverkusen|SC Freiburg|Borussia Dortmund|Bayern München|RB Leipzig|FC Augsburg
SV Elversberg|Eintracht Frankfurt|1899 Hoffenheim|Werder Bremen|1. FC Köln|FSV Mainz 05|VfB Stuttgart|Hamburger SV|SC Paderborn 07|FC Schalke 04|Union Berlin|Borussia Mönchengladbach|Paris Saint Germain|Marseille|Paris FC|Lyon|Monaco|Rennes|Lille|Lorient|Stade Brestois 29|Lens|Nice|Toulouse|Le Mans|Estac Troyes|Strasbourg|Auxerre|Angers|Le Havre|Al-Hilal Saudi FC|Al-Nassr|Al-Qadisiyah FC
Al-Ahli Jeddah|Al-Ittihad FC|Al-Ettifaq|Al Shabab|NEOM|Al Kholood|Al Diriyah|Al-Hazm|Al Khaleej Saihat|Al-Fayha|Al-Faisaly FC|Al Taawon|Al Riyadh|Al-Fateh|Abha|Galatasaray|Beşiktaş|Trabzonspor|Amed|Kocaelispor|Fenerbahçe|Kasımpaşa|Başakşehir|Rizespor|Göztepe|Gençlerbirliği S.K.|Konyaspor|Çorum FK|Erzurumspor FK|Alanyaspor|Samsunspor|Gaziantep FK|Eyüpspor|_""".split("\n")]
L=[x.split("|") for x in N]
def sid(n): return "w-"+re.sub(r"[^a-z0-9]+","-",unicodedata.normalize("NFKD",n.replace("ı","i")).encode("ascii","ignore").decode().lower()).strip("-")
ids={n:sid(n) for l in L for n in l if n!="_"}
assert len(set(ids.values()))==len(ids)==132,len(ids)
S="/home/claude/kora247-site"
for v in("raneem","basel"):
    os.makedirs(f"{S}/m/v/{v}",exist_ok=True)
    for k,l in enumerate(L,1):
        a,sr=split.load(f"src/{v}-w{k}.wav");p=split.parts(a,sr,.4);assert len(p)==len(l),(v,k,len(p),len(l))
        for (s,e),n in zip(p,l):
            if n=="_":continue
            x=a[max(0,s-int(.02*sr)):min(len(a),e+int(.06*sr))].copy();loud=np.abs(x)>.02;x*=.16/np.sqrt((x[loud]**2).mean());m=np.abs(x).max()
            if m>.97:x=np.tanh(x/m*1.2)/np.tanh(1.2)*.97 if m>1.15 else x*.97/m
            q=int(.01*sr);x[:q]*=np.linspace(0,1,q);q=int(.04*sr);x[-q:]*=np.linspace(1,0,q)
            open(f"{S}/m/v/{v}/{ids[n]}.pcm","wb").write((x*32767).astype("<i2").tobytes())
open(S+"/tools/say_world.py","w",encoding="utf-8").write('"""the recorded names of the clubs of the seven big leagues (m/v/<voice>/<id>.pcm), made by gen/appvoice/world.py"""\nSAY = '+json.dumps(ids,ensure_ascii=False,indent=1)+"\n")
