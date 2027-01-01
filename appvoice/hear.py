import sys,os;G=float(os.environ.get("G",".5"));sys.path.insert(0,'/home/claude/gen/weekly')
import asr,split,wave,numpy as np,subprocess
for f in sys.argv[1:]:
    a,sr=split.load(f)
    for i,(s,e) in enumerate(split.parts(a,sr,G)):
        x=np.concatenate([np.zeros(sr//2),a[max(0,s-int(.05*sr)):e+int(.1*sr)],np.zeros(sr//2)]);w=wave.open('/tmp/p.wav','w');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((x*32767).astype('<i2').tobytes());w.close()
        subprocess.run('ffmpeg -v error -y -i /tmp/p.wav -ar 16000 /tmp/q.wav',shell=True);print(i,round((e-s)/sr,2),asr.hear('/tmp/q.wav'),flush=True)
