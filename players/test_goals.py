"""Simulates a match through push_live.run: scorer photo, late scorer, own goal, Salah/Marmoush. Nothing is sent."""
import sys,shutil,copy,time;sys.path.insert(0,'/home/claude/kora247-site/tools')
import os;os.chdir('/home/claude/kora247-site')
import push_live as P
F=dict(id=1,time="20:00",status="1H",elapsed=5,league_id=233,league="Premier League",country="Egypt",round="13",home="Pyramids FC",away="Zamalek SC",gh=0,ga=0)
G=dict(F,id=2,home="Tottenham",away="Brighton")
ev={1:[],2:[]};n=[0]
def get(path): return {"response":copy.deepcopy(ev[int(path.split("=")[1])]) if "events" in path else []}
def fb(tok,text,url,img):
    n[0]+=1;print("  FB",n[0],text,"| img",bool(img)); img and shutil.copy(img,'/home/claude/pl/t%d.png'%n[0])
def go(st,lbl): print(lbl); st,s=P.run([F,G],get,key="x",post=lambda k,t,u:print("  PUSH",t),state=st,fb_token="x",fb_post=fb); return st
E=lambda m,team,pid,name,d="Normal Goal":dict(type="Goal",detail=d,time=dict(elapsed=m,extra=None),team=dict(name=team),player=dict(id=pid,name=name),comments=None)
st=go({"fx":{},"done":[],"lu":["1","2"]},"kick-off")
F.update(elapsed=20,ga=1);ev[1].append(E(19,"Zamalek SC",None,None));st=go(st,"goal without scorer")
st=go(st,"still waiting")
ev[1][0]=E(20,"Zamalek SC",53918,"O. Dabbagh","Penalty");st=go(st,"scorer arrives")
F.update(elapsed=40,gh=1);ev[1].append(E(39,"Zamalek SC",16858,"Mahmoud Hamdi El Wensh","Own Goal"));st=go(st,"own goal, team = the scorer's club")
F.update(elapsed=44,gh=2);ev[1].append(E(43,"Pyramids FC",395075,"Mostafa Zico"));G.update(gh=1,elapsed=30);ev[2].append(E(30,"Tottenham",9,"O. Marmoush"));st=go(st,"zico + marmoush")
G.update(gh=2,elapsed=33);ev[2].append(E(33,"Tottenham",10,"D. Solanke"));st=go(st,"solanke: nothing")
F.update(ga=2,elapsed=45);ev[1].append(E(45,"Zamalek SC",None,None));st=go(st,"no scorer")
for v in st["fx"]["1"]["late"].values(): v[0]-=300
st=go(st,"5 minutes later");st=go(st,"again: nothing");import json;json.dumps(st)
