import re, json
from parse import matches
def lines(f): return open(f,encoding='utf-8').read().split('\n')
def ties(f):
    L=lines(f); rnd=None; out=[]; intab=False
    for l in L:
        if l.startswith('## '):
            h=l[3:].strip(); intab=False
            if h not in ('Summary','Matches'): rnd=h
            continue
        if l.startswith('Team 1 | Agg'): intab=True; continue
        if intab:
            p=[x.strip() for x in l.split('|')]
            if len(p)>=5 and p[0]: out.append(dict(rnd=rnd,t1=p[0],agg=p[1],t2=p[2],l1=p[3],l2=p[4]))
            else: intab=False
    return out
def tables(f, start='## Group', stop_at=None):
    L=lines(f); out=[]; g=None
    for l in L:
        if l.startswith('## '):
            g=l[3:].strip() if l.startswith(start) else None; continue
        if g and re.match(r'^\d+ \| ',l):
            p=[x.strip() for x in l.split('|')]
            out.append(dict(group=g,pos=int(p[0]),team=re.sub(r'\s*\([A-Z]\)$','',p[1]),pld=p[2],w=p[3],d=p[4],l=p[5],gf=p[6],ga=p[7],gd=p[8],pts=p[9],mx=p[-4:] ))
    return out
def ltable(f):
    L=lines(f); out=[]; on=False
    for l in L:
        if l.startswith('## League phase table'): on=True; continue
        if on and l.startswith('## '): break
        if on and re.match(r'^\d+ \| ',l):
            p=[x.strip() for x in l.split('|')]
            out.append(dict(pos=int(p[0]),team=re.sub(r'\s*\([A-Z]\)$','',p[1]),pld=p[2],w=p[3],d=p[4],l=p[5],gf=p[6],ga=p[7],gd=p[8],pts=p[9]))
    return out
def pens(raw):
    m=re.search(r'Penalties .*? (\d+)–(\d+) ',raw); return (m.group(1),m.group(2)) if m else None
D={}
for k,f in [('ucl','2026_27_UEFA_Champions_League_league_phase.txt'),('uel','2026_27_UEFA_Europa_League_league_phase.txt'),('uecl','2026_27_UEFA_Conference_League_league_phase.txt')]:
    ms=matches(f); played=[m for m in ms if m['score']!='v']; up=[m for m in ms if m['score']=='v']
    last=played[-1]['sec']; nxt=up[0]['sec'] if up else None
    D[k]=dict(table=ltable(f),last=(last,[m for m in played if m['sec']==last]),next=(nxt,[m for m in up if m['sec']==nxt]))
for k,f in [('lib','2026_Copa_Libertadores_final_stages.txt'),('sud','2026_Copa_Sudamericana_final_stages.txt')]:
    D[k]=dict(ties=ties(f),final=[m for m in matches(f) if m['sec']=='Final'])
wc=matches('2026_FIFA_World_Cup_knockout_stage.txt')
rn=['دور الـ32']*16+['دور الـ16']*8+['ربع النهائي']*4+['نصف النهائي']*2+['المركز الثالث','النهائي']
D['wc']=[dict(rnd=rn[i],date=m['date'],home=m['home'],score=m['score'],away=m['away'],pens=pens(m['raw'])) for i,m in enumerate(wc)]
af=matches('2025_Africa_Cup_of_Nations_knockout_stage.txt')
rn=['دور الـ16']*8+['ربع النهائي']*4+['نصف النهائي']*2+['المركز الثالث']
D['afcon25']=[dict(rnd=rn[i],date=m['date'],home=m['home'],score=m['score'],away=m['away'],pens=pens(m['raw'])) for i,m in enumerate(af)]
D['afcon25'].append(dict(rnd='النهائي',date='2026-01-18',home='Senegal',score='1–0 (a.e.t.)',away='Morocco',pens=None))
D['afq']=tables('2027_Africa_Cup_of_Nations_qualification.txt')
D['wcq']=tables('2026_FIFA_World_Cup_qualification_CAF_.txt')
D['ic']=matches('2026_FIFA_Intercontinental_Cup.txt')
json.dump(D,open('data.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
print({k:(len(v) if isinstance(v,list) else list(v)) for k,v in D.items()})
for x in D['wc']+D['afcon25']:
    if 'a.e.t' in x['score']: print(x['rnd'],x['home'],x['score'],x['away'],x['pens'])
for m in D['ic']: print(m['sec'],m['date'],m['home'],m['score'],m['away'],pens(m['raw']))
