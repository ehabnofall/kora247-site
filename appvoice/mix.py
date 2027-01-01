import wave,numpy as np,sys
v,o=sys.argv[1:3];L=[]
for t in sys.argv[3].split():
    if t[0]=="_":L.append(np.zeros(24*int(t[1:]),"<i2"));continue
    L.append(np.fromfile("out/%s/%s.pcm"%(v,t),"<i2"))
w=wave.open(o,"wb");w.setparams((1,2,24000,0,"NONE",""));w.writeframes(np.concatenate(L).tobytes());w.close()
