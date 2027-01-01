import numpy as np,wave,subprocess,json,sys
SR=44100
def load(f,af='anull',raw=None):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error']+(raw or [])+['-i',f,'-af',af+',aresample=44100','-ac','1','-f','f32le','-'],check=True,capture_output=True).stdout,'<f4').astype(float)
T=1.05
seg=dict(I=(0,1.99),H1=(2.42,3.16),H2=(3.46,4.1),H3=(4.33,5.1),F=(5.25,17.16),Z=(17.56,19.1))
V={k:load('vo2.wav',f'atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={T}') for k,(a,b) in seg.items()}
P='/home/claude/app/src/main/assets/voice/raneem/';W='/home/claude/kora247-site/m/v/raneem/'
pc=lambda p:load(p,raw=['-f','s16le','-ar','24000','-ac','1']);z=lambda s:np.zeros(int(s*SR))
say=lambda c:np.concatenate([pc(P+'goal.pcm'),z(.2),pc(c),z(.05),pc(P+'n1.pcm')])
RR=[say(P+'zamalek.pcm'),say(P+'ahly.pcm'),say(W+'w-liverpool.pcm')]
goal=load('/home/claude/app/src/main/res/raw/goal.mp3');t=.15;at={};cue=[]
at['I']=t;t+=len(V['I'])/SR+.08
for i in range(3):
    k=f'H{i+1}';at[k]=t;t+=len(V[k])/SR+.03;at[f'g{i+1}']=t;at[f'R{i+1}']=t+.38;t+=.38+len(RR[i])/SR+.1
at['F']=t;t+=len(V['F'])/SR+.1;at['Z']=t;t+=len(V['Z'])/SR;at['end']=t+2.0;end=at['end'];json.dump(at,open('at2.json','w'));print({k:round(v,2) for k,v in at.items()})
n=int(end*SR);v=np.zeros(n);fx=np.zeros(n)
def put(b,x,s,g=1):i=int(s*SR);e=min(n,i+len(x));b[i:e]+=g*x[:e-i]
def nz(x,r=.16):a=x[abs(x)>.02];return x*(r/np.sqrt((a**2).mean()))
for k in V:put(v,nz(V[k]),at[k])
g=goal[:int(1.8*SR)].copy();g[-SR//2:]*=np.linspace(1,0,SR//2);g/=abs(g).max()
for i in range(3):put(v,nz(RR[i],.16),at[f'R{i+1}']);put(fx,g,at[f'g{i+1}'],.26)
sys.path.insert(0,'/home/claude/gen/weekly');import his_music
his_music.bed(end,[at[k] for k in('H1','g1','H2','g2','H3','g3','F','Z')],'bed.wav',kind='matchday');m=load('bed.wav')[:n];m=np.pad(m,(0,n-len(m)))
k=int(.25*SR);env=np.clip(np.convolve((abs(v)>.012).astype(float),np.ones(k)/k,'same')*1.6,0,1);m*=.62-.42*env
x=np.tanh(1.15*(v*1.25+fx+m*.55));x*=.9/abs(x).max();w=wave.open('mix.wav','wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((x*32767).astype('<i2').tobytes());w.close()
subprocess.run('ffmpeg -v error -y -i mix.wav -af loudnorm=I=-15:TP=-1.5,aresample=44100 mixn2.wav',shell=True,check=True)
