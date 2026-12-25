"""Synthetic Arabic announcer (offline Piper voice), one line per slide -> outdir/lines.json for make_week.py
python3 announcer.py say-year-2026.py outdir [length_scale]"""
import sys,os,re,json,wave,runpy,subprocess,itertools,numpy as np,warnings
warnings.filterwarnings('ignore')
from piper import PiperVoice,SynthesisConfig
V=runpy.run_path(sys.argv[1])['V'];out=os.path.abspath(sys.argv[2]);os.makedirs(out,exist_ok=True);LS=float(sys.argv[3]) if len(sys.argv)>3 else 1.0
P=PiperVoice.load(os.environ.get('PIPER','/home/claude/tts/k-medium/ar_JO-kareem-medium.onnx'));P.use_tashkeel=False
VOW=set('aiuɑeo')
def ph(clause):
    """phonemes of a clause; the alef of «ال» and of اثنين/انتصار is dropped after another word, as it is read aloud"""
    words=re.sub('ة(?=\\s|$)','هْ',clause).split();res=[]  # a bare ة is read as h, not t
    for i,w in enumerate(words):
        p=[x for s in P.phonemize(w.replace('گ','ق')) for x in s if x not in '.'];p=['ɡ' if x=='q' and 'گ' in w else x for x in p]
        if re.match('ا',w) and i:
            j=next((k for k,x in enumerate(p) if x in VOW),0)
            if p and p[0] in 'ʔˈˌ' or p[0] in VOW:p=p[j+1:]
            while p and p[0]=='ː':p=p[1:]
            q=res[-1]
            if q and q[-1]=='ː':q.pop()
            elif q and q[-1] not in VOW:q.append('i')
        p=list(itertools.chain.from_iterable(list(g)[:2] for _,g in itertools.groupby(p)))
        res.append(p)
    o=[]
    for i,p in enumerate(res):o+=([' '] if i else [])+p
    return o
import asr,difflib,shutil
def norm(t):
    t=re.sub('[^\u0621-\u064a]','',re.sub('[\u064b-\u0652ـ]','',t));return re.sub('[أإآ]','ا',t).replace('ة','ه').replace('ى','ي').replace('ئ','ي')
def score(t,h):return difflib.SequenceMatcher(None,norm(t),norm(h),autojunk=False).ratio()
SR=P.config.sample_rate;L=[];TRIES=int(os.environ.get('TRIES','5'));old={x['text']:x for x in json.load(open(out+'/lines.json'))} if os.path.exists(out+'/lines.json') else {}
def make(t,p):
    parts=re.findall(r'([^،.؟]+)([،.؟])',t);A=[]
    for c,e in parts:
        ids=P.phonemes_to_ids(ph(c.strip())+[{'،':',','.':'.','؟':'?'}[e]])
        r=P.phoneme_ids_to_audio(ids,SynthesisConfig(length_scale=LS,noise_scale=.55,noise_w_scale=.65))
        a=np.asarray(r[0] if isinstance(r,tuple) else r,dtype=np.float32).ravel()
        on=np.where(abs(a)>.014*max(abs(a).max(),1e-6))[0];a=a[max(0,on[0]-int(.03*SR)):on[-1]+int(.12*SR)].copy();k=int(.012*SR);a[:k]*=np.linspace(0,1,k);a[-k:]*=np.linspace(1,0,k)
        A+=[a/abs(a).max()*.85,np.zeros(int((.17 if e=='،' else .34)*SR),np.float32)]
    a=np.concatenate(A[:-1]);raw=p+'.raw.wav'
    w=wave.open(raw,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((a*32000).astype('<i2').tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',raw,'-af','highpass=f=70,equalizer=f=140:t=q:w=1:g=3,equalizer=f=3200:t=q:w=1.2:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=6:release=120:makeup=3,alimiter=limit=0.8','-ac','1','-ar','44100',p],check=True);os.remove(raw)
for n,t in enumerate(V):  # several takes of a line, checked by speech recognition: the clearest one stays
    p=f'{out}/{n:03d}.wav'
    if t in old and os.path.exists(old[t]['wav']) and old[t]['slide']==n:L.append(old[t]);continue
    best=(-1,'')
    for k in range(TRIES):
        make(t,p+'.t.wav');h=asr.hear(p+'.t.wav');q=score(t,h)
        if q>best[0]:best=(q,h);shutil.move(p+'.t.wav',p)
        if q>.93 or (re.search('أَلْفَيْنِ|عِشْر|سِتِّين|أَحَدَ|تِسْع',t) and q>.8):break
    L.append(dict(slide=n,wav=p,dur=round(wave.open(p).getnframes()/44100,2),text=t,part=0,q=round(best[0],2),heard=best[1]));json.dump(L,open(out+'/lines.json','w'),ensure_ascii=False,indent=0)
    print(n,round(best[0],2),k+1,best[1],flush=True)
print('DONE',len(L),'lines',round(sum(x['dur'] for x in L),1),'s')
