import numpy as np,wave,subprocess,json,sys
sys.path[:0]=['/home/claude/gen/weekly','/home/claude/gen/appvoice'];SR=44100
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','vo.wav','-af','aresample=44100','-ac','1','-f','f32le','-'],check=True,capture_output=True).stdout,'<f4').astype(float)
def g(s,e,f=.008):
    y=x[int(s*SR):int(e*SR)].copy();k=int(f*SR);y[:k]*=np.linspace(0,1,k);y[-k:]*=np.linspace(1,0,k);return y
def glue(a,b,f=.02):
    k=int(f*SR);r=np.zeros(len(a)+len(b)-k);r[:len(a)]+=np.r_[a[:-k],a[-k:]*np.linspace(1,0,k)];r[len(a)-k:]+=np.r_[b[:k]*np.linspace(0,1,k),b[k:]];return r
A=glue(x[int(3.17*SR):int(3.60*SR)],x[int(4.215*SR):int(5.45*SR)])
IT=[[g(.0,2.52),A],[g(5.9,7.92),g(8.4,12.38)],[g(12.96,15.78),g(16.16,19.04),g(19.5,24.2)],[g(24.79,25.68),g(26.1,27.32),g(27.86,29.47),g(30.27,33.55,.015)],[g(34.44,36.53),g(37.04,40.37),g(40.8,43.07)],[g(43.64,44.44),g(44.82,49.21)],[g(49.8,52.07),g(52.44,54.47)],[g(55.01,55.73),g(56.24,58.88),g(59.3,60.4)]]
if 'test' in sys.argv:
    import asr
    for y in(A,IT[3][3]):
        y=np.r_[np.zeros(SR//2),y,np.zeros(SR//2)];w=wave.open('/tmp/p.wav','w');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((y*32767).astype('<i2').tobytes());w.close();subprocess.run('ffmpeg -v error -y -i /tmp/p.wav -ar 16000 /tmp/q.wav',shell=True);print(asr.hear('/tmp/q.wav'))
    sys.exit()
GP,GI=.2,.4;t=.25;at=[];parts=[];V=[]
for it in IT:
    at.append(round(t,3));q=[];u=t
    for y in it: V.append((u,y));q.append([round(u-t,3),round(u-t+len(y)/SR,3)]);u+=len(y)/SR+GP
    parts.append(q);t=u-GP+GI
end=t;at.append(round(t,3));json.dump(dict(at=at,parts=parts),open('at.json','w'));print(round(end,2),parts)
n=int(end*SR);v=np.zeros(n);fx=np.zeros(n)
for a,y in V:
    q=y[abs(y)>.02];i=int(a*SR);y=y*.17/np.sqrt((q**2).mean());v[i:i+len(y)]+=y[:n-i]
cuts=[a+(p[0] if j else -.12) for a,q in zip(at,parts) for j,p in enumerate(q)]
for c in cuts:
    m=int(.5*SR);u=np.arange(m)/SR;b=np.sin(2*np.pi*(46*u+38*(1-np.exp(-u*22))/22))*np.exp(-u*9)*.42;i=max(0,int(c*SR));e=min(n,i+m);fx[i:e]+=b[:e-i]
import his_music;his_music.bed(end,[c for c in cuts if c>.4],'bed.wav',kind='news',fade=.3)
m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','bed.wav','-f','f32le','-'],capture_output=True).stdout,'<f4').astype(float)[:n];m=np.pad(m,(0,n-len(m)))
k=int(.3*SR);env=np.clip(np.convolve((abs(v)>.012).astype(float),np.ones(k)/k,'same')*1.6,0,1);m*=.62-.42*env
z=np.tanh(1.15*(v*1.25+m*.55+fx*.5));z*=.9/abs(z).max();w=wave.open('mix.wav','wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((z*32767).astype('<i2').tobytes());w.close()
subprocess.run('ffmpeg -v error -y -i mix.wav -af loudnorm=I=-15:TP=-1.5,aresample=44100 mixn.wav',shell=True,check=True)
