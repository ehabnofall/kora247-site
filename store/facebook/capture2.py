s=open('/tmp/ap/rv.py').read()
s=s[:s.index("    for t in ['white'")].replace('8126','8152').replace("'height':800}","'height':800},device_scale_factor=3").replace("p.chromium.launch()","p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])").replace('window.K247App={',"try{localStorage.setItem('k247app-tip','1')}catch(e){};window.K247App={")
s+='''
    HIDE="[...document.querySelectorAll('#v *')].filter(x=>/ضيف المباريات على/.test(x.textContent)&&x.parentElement&&x.parentElement.id==='v').forEach(x=>x.remove())"
    def wx(k,d,t,look,city='القاهرة'):
        g.evaluate("([k,d,t,l,c])=>{localStorage.setItem('k247app-geo',JSON.stringify({t:Date.now(),v:{c:c,a:30,o:31}}));localStorage.setItem('k247app-wx',JSON.stringify({t:Date.now(),v:{t:t,k:k,d:d,w:14}}))}",[k,d,t,look,city])
        g.evaluate("k247Open('/m/#look')");g.wait_for_timeout(300);g.click(f'[data-lk={look}]');g.evaluate("k247Open('/m/#team')");g.reload();g.wait_for_timeout(4200)
    def shot(n,h=None,js=None,w=1200):
        if h:g.evaluate("h=>k247Open('/m/#'+h)",h);g.wait_for_timeout(w)
        if js:g.evaluate(js);g.wait_for_timeout(400)
        g.screenshot(path='/tmp/fb/r/%s.png'%n)
    wx(2,1,18,'red');shot('more','more','scrollTo(0,300)');shot('share','table','scrollTo(0,99999)')
    print(err)
'''
exec(s)
