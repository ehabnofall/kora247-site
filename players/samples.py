import sys;sys.path.insert(0,'/home/claude/kora247-site/tools')
import goal_card as g,shutil
def s(n,team_en,pid,name,h,a,gh,ga,m,team,d=""):
    r=g.find(team_en,pid,name)
    o=g.make(h,a,gh,ga,m,r[0] if r else name,team,photo=r and r[1],bust=bool(r and r[2]),detail=d);shutil.copy(o,'/home/claude/pl/out/%s.png'%n)
s('goal-ahly',"Al Ahly",20666,"x","الأهلي","الاتحاد السكندري",1,0,37,"الأهلي")
s('goal-zamalek',"Zamalek SC",53918,"x","بيراميدز","الزمالك",0,1,64,"الزمالك","Penalty")
s('goal-pyramids',"Pyramids FC",295536,"x","بيراميدز","الزمالك",1,1,88,"بيراميدز")
s('goal-marmoush',"Tottenham",None,"O. Marmoush","توتنهام","برايتون",1,0,12,"توتنهام")
s('goal-salah',"Trabzonspor",None,"Mohamed Salah","طرابزون سبور","فنربخشة",2,1,71,"طرابزون سبور")
s('goal-no-photo',"Al Ittihad",1,"اسم اللاعب","الأهلي","الاتحاد السكندري",1,1,55,"الاتحاد السكندري")
s('goal-own-goal',"Al Ittihad",1,"اسم اللاعب","الأهلي","الاتحاد السكندري",2,1,90,"الأهلي","Own Goal")
s('goal-zico',"Pyramids FC",395075,"x","بيراميدز","الزمالك",2,1,75,"بيراميدز")
