import sys,wave,numpy as np,asr
SR=44100
import subprocess
AF='highpass=f=80,afftdn=nf=-28,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=3,loudnorm=I=-16:TP=-1.5:LRA=7'
for P in sys.argv[2:]:
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'/home/claude/gen/weekly/cache/voy/p{P}.wav','-af',AF,'-ac','1','-ar',str(SR),'/tmp/q.wav'],check=True)
    w=wave.open('/tmp/q.wav');a=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768
    q=SR//50;e=np.sqrt((a[:len(a)//q*q].reshape(-1,q)**2).mean(1));th=max(.006,np.percentile(e,95)*.07);on=e>th;seg=[];st=None;last=0;G=int(float(sys.argv[1])*50)
    for i,v in enumerate(on):
        if v:
            if st is None:st=i
            elif i-last>G:seg.append((st/50,(last+1)/50));st=i
            last=i
    seg.append((st/50,(last+1)/50));print('PART',P)
    for x,y in seg:
        if y-x<.12:print(f'  {x:.2f}-{y:.2f} tiny');continue
        c=np.concatenate([np.zeros(SR//2),a[max(0,int((x-.1)*SR)):int((y+.15)*SR)],np.zeros(SR)]);z=wave.open('/tmp/c.wav','wb');z.setnchannels(1);z.setsampwidth(2);z.setframerate(SR);z.writeframes((c*32767).astype('<i2').tobytes());z.close()
        print(f'  {x:.2f}-{y:.2f} {asr.hear("/tmp/c.wav")}',flush=True)
