# white icons on white (27 Dec: the copy-link button): run after a build, must print nothing
import subprocess,time,glob,random
from playwright.sync_api import sync_playwright
S='/home/claude/kora247-site';srv=subprocess.Popen(['python3','-m','http.server','8836','-d',S],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
pg=[x[len(S)+1:] for x in glob.glob(S+'/*.html')]+[glob.glob(S+'/%s/*.html'%d)[0][len(S)+1:] for d in('news','maqalat','videos')]+['news/'+__import__('os').path.basename(glob.glob(S+'/news/hamza-abdelkarim-ajax*.html')[0])]
JS='''()=>{const lum=c=>{const m=c.match(/[\\d.]+/g);if(!m||m[3]==='0')return null;return .3*m[0]+.59*m[1]+.11*m[2]};const o=new Set();document.querySelectorAll('svg').forEach(s=>{if(!s.getBoundingClientRect().width)return;let e=s,b=null;while(e&&b===null){const c=getComputedStyle(e);if(c.backgroundImage!=='none')return;b=lum(c.backgroundColor);e=e.parentElement}if(b===null)b=243;let ok=false,any=false;s.querySelectorAll('path,circle,rect,line,polyline,polygon').forEach(p=>{const c=getComputedStyle(p);for(const v of[c.fill,c.stroke]){if(v==='none')continue;const l=lum(v);if(l===null)continue;any=true;if(Math.abs(l-b)>60)ok=true}});if(any&&!ok)o.add((s.parentElement.className||s.parentElement.id||s.parentElement.tagName)+' '+s.parentElement.outerHTML.slice(0,160))});return[...o]}'''
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':430,'height':900});g.route('**/*',lambda r:r.continue_() if '127.0.0.1' in r.request.url or r.request.url.startswith('data:') else r.abort());seen=set()
    for x in pg:
        g.goto('http://127.0.0.1:8836/'+x);g.wait_for_timeout(500)
        for y in g.evaluate(JS):
            if y not in seen: seen.add(y);print(x,y)
srv.kill()
