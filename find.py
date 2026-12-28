import re, sys
s=open('/tmp/u.xml',encoding='utf-8').read()
m=None
for n in re.finditer(r'<node [^>]*>',s):
    t=re.search(r' text="([^"]*)"',n[0]); d=re.search(r'content-desc="([^"]*)"',n[0])
    if any(re.search(r'^[^\w]*(?:%s)\s*$'%sys.argv[1],x[1],re.I) for x in (t,d) if x and x[1]): m=re.search(r'bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"',n[0]); break
a=list(map(int,m.groups())); print((a[0]+a[2])//2,(a[1]+a[3])//2)
