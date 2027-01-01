s=open('/tmp/ap/rv.py').read()
s=s[:s.index("    for t in ['white'")].replace("'height':800}","'height':800},device_scale_factor=3").replace("8126","8127")
s+='''
    def look(t):
        g.evaluate("k247Open('/m/#look')");g.wait_for_timeout(400);g.click(f'[data-lk={t}]');g.wait_for_timeout(300)
    def shot(n,h,js=None):
        g.evaluate("h=>k247Open('/m/#'+h)",h);g.wait_for_timeout(1200)
        if js:g.evaluate(js);g.wait_for_timeout(500)
        g.screenshot(path='/tmp/ps/r/%s.png'%n)
    for t in ['white','dark','red','blue','green']:
        look(t);shot('look_'+t,'team')
    look('red');shot('team','team');shot('matches','matches');shot('match','match/1612327');shot('table','table')
    look('blue');shot('matchb','match/1612327');shot('tableb','table')
    look('white');shot('alerts','alerts');shot('alerts2','alerts','scrollTo(0,520)');shot('matchesw','matches')
'''
a="c.route(lambda u:'127.0.0.1' not in u,lambda r:r.abort())";assert a in s;s=s.replace(a,"c.route(lambda u:'127.0.0.1' not in u,lambda r:r.abort());exec(open('/tmp/ps/disc.py').read(),globals());c.route(lambda u:'/m/c/' in u or '/assets/clubs/' in u,lambda r:r.fulfill(content_type='image/svg+xml',body=svg(r.request.url.split('/')[-1].split('.')[0].split('?')[0])))")
s=s.replace("p.chromium.launch()","p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])")
s=s.replace("g.goto('http://127.0.0.1:8127/m/index.html')","g.add_init_script(\"localStorage.setItem('k247app-geo',JSON.stringify({t:Date.now(),v:{c:'القاهرة',a:30,o:31}}));localStorage.setItem('k247app-wx',JSON.stringify({t:Date.now(),v:{t:19,k:1,d:1,w:12}}))\");g.goto('http://127.0.0.1:8127/m/index.html')")
s=s.replace("g.wait_for_timeout(1200)","g.wait_for_timeout(2600)")
exec(s)
