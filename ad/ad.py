import sys; sys.path.insert(0,'tools/reel')
import make_reel as m
c=lambda *a:['file:///home/claude/gen/club_logos/'+x+'.png' for x in a]
items=[
 dict(tag='الأهلي والزمالك',h1='أخبار القطبين<br>أول بأول',sub='خبر ورأي من غير مجاملة',big='',crests=c('ahly','zamalek')),
 dict(tag='مباشر',h1='ماتشات اليوم<br>لحظة بلحظة',sub='المواعيد والنتايج في صفحة واحدة',big='LIVE',crests=[]),
 dict(tag='المحترفون',h1='صلاح ومرموش<br>تحت عنينا',sub='كل أخبار المصريين برّه',big='',crests=c('trabzonspor','tottenham')),
 dict(tag='الدوريات الكبرى',h1='من الدوري المصري<br>لدوري الأبطال',sub='ترتيب وجداول وأخبار',big='',crests=c('real-madrid','liverpool')),
 dict(clock=True,tag='',h1='',sub='',big='',crests=[])]
print(m.render(dict(big='كل الكورة',slot='في مكان واحد',date='أخبار • نتايج • جداول',count='مصري وعالمي',items=items),'/home/claude/ad/full.mp4'))
