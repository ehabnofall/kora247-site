import re,sys,json
def matches(fn):
    L=open(fn,encoding='utf-8').read().split('\n'); sec=''; out=[]
    for i,l in enumerate(L):
        if l.startswith('## '): sec=l[3:].strip(); continue
        m=re.search(r'\((\d{4}-\d{2}-\d{2})\)',l)
        if m and i+1<len(L):
            p=[x.strip() for x in L[i+1].split('|')]
            if len(p)==3 and p[0] and p[2]:
                tm=re.search(r'\)\s*(\d{1,2}:\d{2})',l)
                out.append(dict(sec=sec,date=m.group(1),time=tm.group(1) if tm else '',home=p[0],score=p[1],away=p[2],raw=l[:300]))
    return out
if __name__=='__main__':
    for x in matches(sys.argv[1]): print(x['sec'],'|',x['date'],x['time'],'|',x['home'],x['score'],x['away'])
