import numpy as np,wave
from scipy.signal import butter,sosfilt
SR=44100;N=int(SR*33.3333);rng=np.random.default_rng(3);F=np.zeros(N)
def X(L):return np.arange(int(L*SR))/SR
def bp(x,a,b):return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def put(s,at,g):
    i=int(at*SR);F[i:i+len(s)]+=g*s
def nt(m):return 440*2**((m-69)/12)
def ping(ms):
    s=np.zeros(int(.7*SR))
    for i,m in enumerate(ms):
        x=X(.5);v=(np.sin(2*np.pi*nt(m)*x)+.3*np.sin(4*np.pi*nt(m)*x))*np.exp(-x*12)*np.minimum(1,x/.002);k=int(i*.09*SR);s[k:k+len(v)]+=v
    return s
def key():
    x=X(.03);return bp(rng.normal(0,1,len(x)),1800,6000)*np.exp(-x*160)
for t in list(np.arange(1.5,2.3,.12))+list(np.arange(10.85,12.5,.11))+list(np.arange(16.65,17.5,.1)):put(key(),t+rng.uniform(-.015,.015),.22)
for t in (2.5,14.42,18.1):put(ping((86,93)),t,.10)
def rd(p):
    w=wave.open(p);return np.frombuffer(w.readframes(-1),'<i2').reshape(-1,2)/32768
g=rd('goal.wav').mean(1);g=g/np.max(np.abs(g))*np.minimum(1,(len(g)-np.arange(len(g)))/(.7*SR));put(g,24.4,.24)
m=np.zeros((N,2));v=rd('u.wav')*.8;n=min(N,len(v));m[:n]=v[:n]
m+=F[:,None];f=np.minimum(1,(N-np.arange(N))/(.15*SR));m*=f[:,None];m/=max(1,np.max(np.abs(m))/.97)
w=wave.open('mix3.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((m*32767).astype('<i2').tobytes());w.close()
