import numpy as np,wave,subprocess,json,sys
SR=44100
def load(f,af='anull'):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',af+',aresample=44100','-ac','1','-f','f32le','-'],check=True,capture_output=True).stdout,'<f4').astype(float)
seg=dict(S1=(6.0,15.62),S2=(23.1,31.05),S3=(31.62,37.82),S4=(38.62,44.1),S5=None,S6=(49.84,53.62));V={k:load('vo.wav',f'atrim={a[0]}:{a[1]},asetpts=PTS-STARTPTS') if a else load('s5.wav') for k,a in seg.items()}
t=.3;at=[]
for k in V:at.append(round(t,3));t+=len(V[k])/SR+.42
at.append(round(t,3));json.dump(at,open('at.json','w'));end=t;print(at);n=int(end*SR);v=np.zeros(n);fx=np.zeros(n)
for k,a in zip(V,at):
    x=V[k].copy();q=x[abs(x)>.02];x*=.17/np.sqrt((q**2).mean());f=int(.008*SR);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);i=int(a*SR);v[i:i+len(x)]+=x[:n-i]
shots=[0,.95,3.1,5.1,7.25],[0,2.05,4.2,6.6],[0,1.72,4.38],[0,1.88,4.0],[0,2.18],[0,.92,2.3];rng=np.random.default_rng(5);cuts=[]
for a,s in zip(at,shots):
    for j,x in enumerate(s):
        c=a+(x if j else -.12);cuts.append(c);m=int(.5*SR);u=np.arange(m)/SR;boom=np.sin(2*np.pi*(46*u+38*(1-np.exp(-u*22))/22))*np.exp(-u*9)*(.5 if j==0 else .34);i=max(0,int(c*SR));e=min(n,i+m);fx[i:e]+=boom[:e-i]
sys.path.insert(0,'/home/claude/gen/weekly');import his_music
his_music.bed(end,[c for c in cuts if c>.4],'bed.wav',kind='news',fade=.3);m=load('bed.wav')[:n];m=np.pad(m,(0,n-len(m)))
k=int(.3*SR);env=np.clip(np.convolve((abs(v)>.012).astype(float),np.ones(k)/k,'same')*1.6,0,1);m*=.62-.42*env
x=np.tanh(1.15*(v*1.25+m*.55+fx*.5));x*=.9/abs(x).max();w=wave.open('mix.wav','wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((x*32767).astype('<i2').tobytes());w.close()
subprocess.run('ffmpeg -v error -y -i mix.wav -af loudnorm=I=-15:TP=-1.5,aresample=44100 mixn.wav',shell=True,check=True)
