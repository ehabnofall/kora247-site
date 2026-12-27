"""Text that is hard to read (contrast under 4.2) or dark boxes left on the white look. LOOK=dark checks the dark look. python3 theme_check.py [site dir] [page ...]"""
import sys, subprocess, time, collections
from playwright.sync_api import sync_playwright
S = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/kora247-site'
import glob, os
PG = sys.argv[2:] or [os.path.basename(x) for x in glob.glob(S + '/*.html') if not x.rsplit('/', 1)[1].startswith(('google', 'relay', 'k247-post', 'share'))] + ['news/' + os.path.basename(max(glob.glob(S + '/news/*.html'), key=os.path.getmtime)), 'maqalat/' + os.path.basename(glob.glob(S + '/maqalat/*.html')[0]), 'videos/' + os.path.basename(glob.glob(S + '/videos/*.html')[0])]
JS = '''()=>{const P=c=>{const m=c.match(/[\\d.]+/g).map(Number);return m.length<4?[...m,1]:m},L=c=>{const f=c.slice(0,3).map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*f[0]+.7152*f[1]+.0722*f[2]};
const O=[];const bgOf=e=>{let st=[];for(let x=e;x;x=x.parentElement){const s=getComputedStyle(x);if(s.backgroundImage.includes('gradient')){const g=[...s.backgroundImage.matchAll(/rgba?\\([^)]*\\)/g)].map(q=>P(q[0])).filter(q=>q[3]>.6);if(!g.length)return null;st.push([0,1,2].map(i=>g.reduce((a,q)=>a+q[i],0)/g.length).concat(1));break}if(s.backgroundImage!='none')return null;const b=P(s.backgroundColor);if(b[3]>0){st.push(b);if(b[3]>=1)break}}
 let c=[255,255,255];for(const b of st.reverse())c=c.map((v,i)=>v*(1-b[3])+b[i]*b[3]);return c};
const w=document.createTreeWalker(document.body,4);while(w.nextNode()){const t=w.currentNode,e=t.parentElement;if(!t.textContent.trim()||e.closest('footer,script,style,noscript,.stage,nav a'))continue;const r=e.getBoundingClientRect(),s=getComputedStyle(e);if(!r.width||s.visibility=='hidden'||+s.opacity<.1)continue;
 const b=bgOf(e);if(!b)continue;const c=P(s.color),l1=L(c),l2=L(b),k=(Math.max(l1,l2)+.05)/(Math.min(l1,l2)+.05);if(k<4.2)O.push('TEXT '+s.color+' on '+b.map(Math.round)+' '+k.toFixed(1)+' <'+e.tagName+'.'+(e.className||'')+'> '+t.textContent.trim().slice(0,28))}
document.querySelectorAll('body *').forEach(e=>{if(e.closest('footer,.stage,video'))return;const s=getComputedStyle(e),b=P(s.backgroundColor),r=e.getBoundingClientRect();if(b[3]>.6&&Math.max(b[0],b[1],b[2])<70&&r.width>60&&r.height>24)O.push('DARK '+s.backgroundColor+' <'+e.tagName+'#'+e.id+'.'+(e.className||'')+'> '+(e.textContent||'').trim().slice(0,28));
 if(s.backgroundImage.includes('gradient')&&r.height>40&&r.width>60&&!e.closest('nav')){const m=[...s.backgroundImage.matchAll(/rgba?\\([^)]*\\)/g)].map(x=>P(x[0])).filter(x=>x[3]>.6);if(m.length&&m.every(x=>Math.max(x[0],x[1],x[2])<80))O.push('DARKGRAD <'+e.tagName+'#'+e.id+'.'+e.className+'> '+(e.textContent||'').trim().slice(0,28))}});return O}'''
srv = subprocess.Popen(['python3', '-m', 'http.server', '8822', '-d', S], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1); bad = 0
try:
    with sync_playwright() as p:
        b = p.chromium.launch()
        for q in ('', '?lang=en'):
            seen = collections.defaultdict(list)
            for f in PG:
                g = b.new_page(viewport={'width': 430, 'height': 900}); g.add_init_script("localStorage.setItem('k247theme','%s')" % os.environ.get('LOOK', '')); g.route('**/*', lambda r: r.continue_() if '127.0.0.1' in r.request.url or r.request.url.startswith('data:') else r.abort())
                g.goto(f'http://127.0.0.1:8822/{f}{q}', wait_until='load'); g.wait_for_timeout(900)
                for x in {y for y in g.evaluate(JS) if y.startswith('TEXT') or not os.environ.get('LOOK')}: seen[x[:x.find('>') + 1 if '>' in x else 80]].append((f, x)); 
                g.close()
            for k, v in sorted(seen.items(), key=lambda z: -len(z[1])): bad += 1; print(q or 'ar', len(v), v[0][1], '|', ', '.join(sorted({a for a, _ in v}))[:90])
        b.close()
finally: srv.kill()
print('THEME CHECK', 'OK' if not bad else f'{bad} kinds to look at')
