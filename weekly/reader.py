"""Arabic announcer, Supertonic 3 (offline, MIT code): python3 reader.py say-year-2026-eg2.py outdir [sid 6] [speed 1.05]
Several takes of each line, heard back by asr.py; the clearest stays. lines.json for make_week.py. A line whose text did not change is kept."""
import sys,os,re,json,wave,runpy,subprocess,difflib,itertools,shutil
import st,asr
V=runpy.run_path(sys.argv[1])['V'];out=os.path.abspath(sys.argv[2]);os.makedirs(out,exist_ok=True);SID=int((sys.argv+[6]*3)[3]);SP=float(sys.argv[4]) if len(sys.argv)>4 else 1.05
T=st.mk();G=re.compile(r'\{([^|]+)\|([^}]+)\}')
NUM={'2026':'الفين سته وعشرين','257':'ميتين سبعه وخمسين','125':'ميه خمسه وعشرين','92':'اتنين وتسعين','79':'تسعه وسبعين','73':'تلاته وسبعين','68':'تمانيه وستين','28':'تمانيه وعشرين','22':'اتنين وعشرين','21':'واحد وعشرين','16':'ستاشر','13':'تلتاشر','11':'حداشر','10':'عشر','9':'تسع','8':'تمن','7':'سبع','4':'اربع','3':'تلاته','2':'اتنين','1':'واحد','0':'صفر'}
def norm(t):
    t=re.sub(r'\d+',lambda m:NUM.get(m[0],m[0]),t);t=re.sub('[\u064b-\u0652ـ]','',t).replace('ڤ','ف').replace('پ','ب');t=re.sub('[أإآ]','ا',t).replace('ة','ه').replace('ى','ي').replace('ئ','ي').replace('ث','ت').replace('ذ','د')
    return re.sub('[^\u0621-\u064a]','',t)
L=[];old={x['text']:x for x in json.load(open(out+'/lines.json'))} if os.path.exists(out+'/lines.json') else {}
for n,t in enumerate(V):
    p=f'{out}/{n:03d}.wav'
    if t in old and old[t]['slide']==n and os.path.exists(p):L.append(old[t]);continue
    ref=G.sub(r'\2',t);forms=list(dict.fromkeys([G.sub(r'\1',t),ref]));best=(-1,'','')
    for k in range(6):
        f=forms[k%len(forms)];st.say(T,f,p+'.t.wav',sid=SID,speed=SP);h=asr.hear(p+'.t.wav');q=difflib.SequenceMatcher(None,norm(ref),norm(h),autojunk=False).ratio()
        if q>best[0]:best=(q,h,f);shutil.move(p+'.t.wav',p+'.b.wav')
        if q>.965:break
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',p+'.b.wav','-af','silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.04,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.10,areverse,highpass=f=60,equalizer=f=3500:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=6:release=120:makeup=2,loudnorm=I=-16:TP=-1.5','-ac','1','-ar','44100',p],check=True);os.remove(p+'.b.wav')
    L.append(dict(slide=n,wav=p,dur=round(wave.open(p).getnframes()/44100,2),text=t,part=0,q=round(best[0],2),heard=best[1]));json.dump(L,open(out+'/lines.json','w'),ensure_ascii=False,indent=0);print(n,round(best[0],2),k+1,best[1],flush=True)
print('DONE',len(L),round(sum(x['dur'] for x in L),1),'s')
