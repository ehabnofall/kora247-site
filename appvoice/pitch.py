import split,numpy as np,sys
def f0(a,sr):
    n=int(.04*sr);o=[]
    for i in range(0,len(a)-n,int(.01*sr)):
        x=a[i:i+n];
        if np.sqrt((x**2).mean())<.03:continue
        x=x-x.mean();c=np.correlate(x,x,'full')[n-1:];lo,hi=int(sr/300),int(sr/60);k=lo+c[lo:hi].argmax()
        if c[k]>.5*c[0]:o.append(sr/k)
    return np.array(o)
def cent(a,sr):
    n=2048;S=0
    for i in range(0,len(a)-n,n):
        x=a[i:i+n]
        if np.sqrt((x**2).mean())>.03:S=S+np.abs(np.fft.rfft(x*np.hanning(n)))
    f=np.fft.rfftfreq(n,1/sr);return (f*S).sum()/S.sum()
for p in sys.argv[1:]:
    a,sr=split.load(p);q=split.parts(a,sr,.4);h=f0(a,sr);d=[(e-s)/sr for s,e in q];print(p,'lines',len(q),'F0 median %.0f  (%.0f-%.0f)'%(np.median(h),*np.percentile(h,[10,90])),'mean line %.2fs'%np.mean(d),'brightness %.0f'%cent(a,sr))
