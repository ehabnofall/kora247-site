import json
s=open('/home/claude/dv/v.html').read();at=json.load(open('/home/claude/dv/at.json'));i=s.index('const IT=')+9;IT=json.loads(s[i:s.index(';\n',i)])
ts=[]
for a,it in zip(at,IT):
    S=[x[0] for x in it['s']]+[it['d']]
    for p,q in zip(S,S[1:]):ts+=[a+p+(q-p)*.35,a+p+(q-p)*.9]
print(' '.join(f'{t:.2f}' for t in ts))
