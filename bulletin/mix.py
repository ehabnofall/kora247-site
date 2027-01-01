import numpy as np,wave,subprocess,json,sys
SR=44100
def load(f,af='anull'):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',af+',aresample=44100','-ac','1','-f','f32le','-'],check=True,capture_output=True).stdout,'<f4').astype(float)
seg=dict(I=(0,5.3),S1=(6.0,15.62),S2=(23.1,31.05),S3=(31.62,37.82),S4=(38.62,44.1),S5=(44.9,49.25),S6=(49.84,53.62),Z=(54.14,58.05))
V={k:load('vo.wav',f'atrim={a}:{b},asetpts=PTS-STARTPTS') for k,(a,b) in seg.items()}
L5=len(V['S5'])/SR;V['S5']=load('s5.wav');t=.5;at={}
for k in V:at[k]=t;t+=(L5 if k=='S5' else len(V[k])/SR)+.5
at['end']=t+1.3;end=at['end'];json.dump(at,open('at.json','w'));print({k:round(v,2) for k,v in at.items()})
n=int(end*SR);v=np.zeros(n)
for k,x in V.items():
    a=x[abs(x)>.02];x=x*(.17/np.sqrt((a**2).mean()));f=int(.008*SR);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);i=int(at[k]*SR);v[i:i+len(x)]+=x
sys.path.insert(0,'/home/claude/gen/weekly');import his_music
his_music.bed(end,[at[k]-.25 for k in list(V)[1:]],'bed.wav',kind='news');m=load('bed.wav')[:n];m=np.pad(m,(0,n-len(m)))
k=int(.3*SR);env=np.clip(np.convolve((abs(v)>.012).astype(float),np.ones(k)/k,'same')*1.6,0,1);m*=.6-.43*env
x=np.tanh(1.15*(v*1.25+m*.55));x*=.9/abs(x).max();w=wave.open('mix.wav','wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((x*32767).astype('<i2').tobytes());w.close()
subprocess.run('ffmpeg -v error -y -i mix.wav -af loudnorm=I=-15:TP=-1.5,aresample=44100 mixn.wav',shell=True,check=True)
