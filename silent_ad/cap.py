import subprocess,time,json
from playwright.sync_api import sync_playwright
R='/home/claude/kora247-site'
s=subprocess.Popen(['python3','-m','http.server','8126','-d',R],stdout=-3,stderr=-3);time.sleep(1)
def patch(r):
    u=r.request.url
    if '127.0.0.1' not in u: return r.abort()
    if 'live/data.json' in u:
        d=json.load(open(R+'/live/data.json'));f=d['fixtures']
        k=[x for x in f if x['league_id']==39 and {'Aston Villa','Leeds'}=={x['home'],x['away']}];print('villa',k)
        for x in k: x.update(status='2H',elapsed=67,gh=2 if x['home']=='Aston Villa' else 0,ga=0 if x['home']=='Aston Villa' else 2)
        return r.fulfill(body=json.dumps(d),content_type='application/json')
    r.continue_()
try:
  with sync_playwright() as p:
    b=p.chromium.launch()
    g=b.new_page(viewport={'width':390,'height':860},device_scale_factor=2.6,is_mobile=True,has_touch=True)
    g.route('**/*',patch);g.goto('http://127.0.0.1:8126/about.html',wait_until='load');g.wait_for_timeout(1500)
    g.evaluate("document.getElementById('kb').click()");g.wait_for_timeout(700)
    g.add_style_tag(content="#kp{bottom:0!important;}")
    def ask(q,fn,w=3500):
        g.fill('#ki',q);g.wait_for_timeout(200);g.locator('#kp').screenshot(path='typ_'+fn)
        g.press('#ki','Enter');g.wait_for_timeout(w);g.locator('#kp').screenshot(path=fn)
    ask('مين هداف الدوري المصري؟','b1.png')
    ask('ترتيب الدوري الإنجليزي','b2.png')
    print(g.evaluate("""()=>{const t=[...document.querySelectorAll('.tb')].pop();const o=[];t.querySelectorAll('.tr').forEach(r=>{const n=r.textContent;const i=r.querySelector('i');if(!i)return;if(n.includes('أستون'))i.className='on w',o.push(i.outerHTML);if(n.includes('ليدز'))i.className='on l'});return o}"""))
    g.wait_for_timeout(900);g.locator('#kp').screenshot(path='b3.png')
    b.close()
finally: s.kill()
