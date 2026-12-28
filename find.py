import re
s=open('/tmp/u.xml').read()
m=re.search(r'text="Add (?:automatically|to home screen)"[^>]*?bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"',s,re.I)
a=list(map(int,m.groups())); print((a[0]+a[2])//2,(a[1]+a[3])//2)
