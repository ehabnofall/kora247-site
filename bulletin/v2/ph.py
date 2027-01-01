import subprocess,sys,numpy as np,wave
sys.path[:0]=['/home/claude/gen/weekly','/home/claude/gen/appvoice'];import asr
SR=16000
def load(f,a=None,b=None):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f]+(['-ss',str(a),'-to',str(b)] if a is not None else [])+['-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,'<f4').astype(float)
seg=dict(S1=(6.0,15.62),S2=(23.1,31.05),S3=(31.62,37.82),S4=(38.62,44.1),S6=(49.84,53.62),S5=None)
for k,v in seg.items():
    x=load('vo.wav',*v) if v else load('s5.wav');n=160;e=np.sqrt((x[:len(x)//n*n].reshape(-1,n)**2).mean(1));q=e<.022*(e.max()/.25)
    # quiet runs >= 90 ms
    cuts=[];i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]:j+=1
            if j-i>=9 and i>0 and j<len(q):cuts.append((i,j))
            i=j
        else:i+=1
    st=0;out=[];P=[]
    for a,b in cuts+[(len(q),len(q))]:
        P.append((st,a));st=b
    # merge tiny
    M=[]
    for p in P:
        if M and (p[1]-M[-1][0])<170 and (M[-1][1]-M[-1][0])<70:M[-1]=(M[-1][0],p[1])
        else:M.append(p)
    for a,b in M:
        y=np.concatenate([np.zeros(6000),x[max(0,a*n-400):b*n+800],np.zeros(6000)]);w=wave.open('/tmp/q.wav','wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes());w.close()
        print(k,f'{a/100:.2f}-{b/100:.2f}',asr.hear('/tmp/q.wav'),flush=True)
