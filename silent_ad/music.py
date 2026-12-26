# 30 s upbeat bed for the silent ad, all synthesised here (no rights): maqsoum darbuka, claps, bass, oud-like plucks in D hijaz + effects on the picture's moments
import numpy as np,wave
from scipy.signal import butter,sosfilt,lfilter
SR=44100;N=SR*30;rng=np.random.default_rng(3)
M=np.zeros(N);O=np.zeros(N);F=np.zeros(N)   # drums+bass, plucks, effects
def X(L):return np.arange(int(L*SR))/SR
def bp(x,a,b):return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def lp(x,f):return sosfilt(butter(2,f,fs=SR,output='sos'),x)
def put(B,s,at,g=1):
    i=int(at*SR);j=min(N,i+len(s))
    if 0<=i<N:B[i:j]+=g*s[:j-i]
x=X(.5);dum=np.sin(2*np.pi*np.cumsum(62+75*np.exp(-x*38))/SR)*np.exp(-x*8)+.25*bp(rng.normal(0,1,len(x)),200,900)*np.exp(-x*60)
x=X(.16);tek=bp(rng.normal(0,1,len(x)),1800,6500)*np.exp(-x*45)*1.1+.45*np.sin(2*np.pi*760*x)*np.exp(-x*50)+.2*np.sin(2*np.pi*1390*x)*np.exp(-x*60)
ka=bp(rng.normal(0,1,int(.07*SR)),2500,8000)*np.exp(-X(.07)*80)
x=X(.12);riq=(bp(rng.normal(0,1,len(x)),7000,15000))*np.exp(-x*38)
x=X(.28);clap=bp(rng.normal(0,1,len(x)),900,4500)*(np.exp(-x*20)*.7+np.exp(-((x-.011)%.011)*200)*(x<.033))
def pluck(f,L=.9,b=.996):
    p=max(2,round(SR/f-.5));rt=f*(p+.5)/SR;n=int(L*SR*1.1);e=np.zeros(n);e[:p]=lp(rng.uniform(-1,1,p),5200);e[:p]-=e[:p].mean()
    a=np.zeros(p+2);a[0]=1;a[p]=-.5*b;a[p+1]=-.5*b
    s=lfilter([1],a,e);n=int(L*SR);s=np.interp(np.arange(n)*rt,np.arange(len(s)),s);s=s*np.minimum(1,(n-np.arange(n))/2000);s=s*np.exp(-np.maximum(0,np.arange(n)/SR-.42*min(1,L/.6))*(16 if L<1 else 2.5));return s/np.max(np.abs(s))
def nt(m):return 440*2**((m-69)/12)
def bass(f,L):
    x=X(L);return np.tanh(1.6*(np.sin(2*np.pi*f*x)+.35*np.sin(4*np.pi*f*x)))*np.minimum(1,x/.006)*np.minimum(1,(L-x)/.03)*np.exp(-x*1.6)
def string(ms,L):
    x=X(L);s=sum(((x*nt(m)*(1+d)+i*.13)%1-.5) for m in ms for i,d in enumerate((-.003,0,.003)));return lp(s,2200)*np.minimum(1,x/.05)*np.minimum(1,(L-x)/.15)/len(ms)/2
B=.5 # 120 bpm; bars at 1,3,5...27
D,Eb,Fs,G,A,Bb,C,D2,Eb2=62,63,66,67,69,70,72,74,75
hookA=[(0,A,1),(.5,Bb,1),(1,A,1),(1.5,G,1),(2,Fs,1),(2.5,G,1),(3,A,1.5)]
hookB=[(0,A,.5),(.5,G,1),(1,Fs,1),(1.5,Eb,1),(2,Fs,1),(2.5,Eb,1),(3,D,1.5)]
hookC=[(0,D2,1),(.5,C,1),(1,Bb,1),(1.5,A,1),(2,Bb,1),(2.5,A,1),(3,G,1.5)]
hookD=[(0,A,1),(.5,Bb,1),(1,G,1),(1.5,A,1),(2,Fs,1),(2.5,Eb,1),(3,D,1.5)]
mel=[hookA,hookB,hookC,hookD]
roots=[38,38,43,38] # D D Gm D
chords=[(50,54,57),(50,54,57),(55,58,62),(50,54,57)]
for b in range(14):
    t0=1+2*b;q=b%4;full=t0>=5;br=(t0==11)   # t0==11: he is typing, drums thin out
    for p,h,g in ((0,dum,.95),(.5,tek,.5),(1.5,tek,.55),(2,dum,.9),(3,tek,.6)):
        put(M,h,t0+p*B,g*(1 if full and not br else .45))
    if full and not br:
        for p in (.75,1.25,2.5,2.75,3.5,3.75):put(M,ka,t0+p*B,.16+.06*rng.random())
        for p in np.arange(0,4,.5):put(M,riq,t0+p*B,.30 if p%1 else .16)
        for p in (1,3):put(M,clap,t0+p*B,.34)
        for p,L,k in ((0,.42,0),(1.5,.22,0),(2,.42,0),(3,.2,7 if q!=2 else 0),(3.5,.2,0)):put(M,bass(nt(roots[q]+k),L),t0+p*B,.42)
        put(O,string(chords[q],1.95),t0,.30)
    if full or b==0 or b==1:
        for p,m,g in mel[q]:
            if t0+p*B>=29:continue
            put(O,pluck(nt(m)),t0+p*B,.5*g**.5*(.85 if br or not full else 1))
            if t0>=19:put(O,pluck(nt(m+12),.6),t0+p*B,.22)
            elif full and not br:put(O,pluck(nt(m-12),.8),t0+p*B,.2)
put(O,pluck(nt(D),1.4),0.04,.5);put(O,pluck(nt(A),1.2),.5,.35)
# joins, drum fill before the table and before the end
for t in (4.5,4.625,4.75,4.875,28.5,28.625,28.75,28.875,12.5,12.75,12.875):put(M,tek,t,.45)
def riser(L):
    x=X(L);w=rng.normal(0,1,len(x));return bp(w,1500,9000)*(x/L)**2.5
put(F,riser(1.2),3.8,.35);put(F,riser(.9),12.1,.22);put(F,riser(.8),26.2,.25)
def whoosh(L=.45):
    x=X(L);return bp(rng.normal(0,1,len(x)),700,5000)*np.sin(np.pi*x/L)**2
for t in (.6,2.55,5.15,9.95,19.9,21.6,23.65):put(F,whoosh(),t,.16)
def ping(fs,g=(1,.8)):
    s=np.zeros(int(.7*SR))
    for i,f in enumerate(fs):
        x=X(.55);v=(np.sin(2*np.pi*f*x)+.3*np.sin(4*np.pi*f*x))*np.exp(-x*11)*np.minimum(1,x/.002);k=int(i*.09*SR);s[k:k+len(v)]+=v*g[i]
    return s
def key():
    x=X(.03);return bp(rng.normal(0,1,len(x)),1800,6000)*np.exp(-x*160)
for t in list(np.arange(10.85,12.5,.11))+list(np.arange(16.65,17.5,.1))+list(np.arange(1.5,2.3,.12)):put(F,key(),t+rng.uniform(-.015,.015),.35)
put(F,ping((nt(74),nt(81))),2.5,.32);put(F,ping((nt(74),nt(81))),14.42,.36);put(F,ping((nt(74),nt(81))),18.1,.32)
for t in (12.7,17.7):put(F,ping((nt(69),)),t,.2)
put(F,ping((nt(81),nt(86))),24.42,.4)
x=X(1.8);boom=np.sin(2*np.pi*np.cumsum(40+70*np.exp(-x*9))/SR)*np.exp(-x*2.4)
put(M,boom,5,.6);put(M,boom,27,.55);put(M,boom,29,.7);put(M,clap,29,.5);put(O,string((50,54,57,62,66),1.0),29,.6)
for i,m in enumerate((D,Fs,A,D2)):put(O,pluck(nt(m),1.0),29+i*.03,.5)
# room
def verb(s):
    x=X(.9);h=rng.normal(0,1,len(x))*np.exp(-x*6.5);h[:int(.012*SR)]=0;h=lp(h,5000);n=len(s)+len(h);k=2**int(np.ceil(np.log2(n)));r=np.fft.irfft(np.fft.rfft(s,k)*np.fft.rfft(h/np.sqrt((h**2).sum()),k),k)[:len(s)];return r
O=O+.22*verb(O);F=F+.18*verb(F);M=M+.06*verb(M)
def rd(p):
    w=wave.open(p);return np.frombuffer(w.readframes(-1),'<i2').reshape(-1,2).mean(1)/32768
g=rd('goal.wav');G=np.zeros(N);g=g[:int(2.7*SR)].copy();g*=np.minimum(1,(len(g)-np.arange(len(g)))/(.6*SR));put(G,g,24.4,.75/np.max(np.abs(g)))
mix=np.tanh(.8*(M*.8+O*.62+F*.8))
e=np.interp(np.arange(N)/SR,[0,24.35,24.5,26.6,27,27.4,29.2,29.95,30],[1,1,.62,.7,1,1,1,.1,0]);out=mix*e+G*.62
out/=np.max(np.abs(out))/.93
s=np.stack([out,out],1)
w=wave.open('mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((s*32767).astype('<i2').tobytes());w.close()
print([round(float(np.sqrt((out[i*SR:(i+1)*SR]**2).mean())),2) for i in range(30)])
