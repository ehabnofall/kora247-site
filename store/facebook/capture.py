s=open('/tmp/ap/rv.py').read()
s=s[:s.index("    for t in ['white'")].replace('8126','8151').replace("'height':800}","'height':800},device_scale_factor=3").replace("p.chromium.launch()","p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])").replace('window.K247App={',"try{localStorage.setItem('k247app-tip','1')}catch(e){};window.K247App={")
s+='''
    HIDE="[...document.querySelectorAll('#v *')].filter(x=>/ضيف المباريات على/.test(x.textContent)&&x.parentElement&&x.parentElement.id==='v').forEach(x=>x.remove())"
    def wx(k,d,t,look,city='القاهرة'):
        g.evaluate("([k,d,t,l,c])=>{localStorage.setItem('k247app-geo',JSON.stringify({t:Date.now(),v:{c:c,a:30,o:31}}));localStorage.setItem('k247app-wx',JSON.stringify({t:Date.now(),v:{t:t,k:k,d:d,w:14}}))}",[k,d,t,look,city])
        g.evaluate("k247Open('/m/#look')");g.wait_for_timeout(300);g.click(f'[data-lk={look}]');g.evaluate("k247Open('/m/#team')");g.reload();g.wait_for_timeout(4200)
    def shot(n,h=None,js=None,w=1200):
        if h:g.evaluate("h=>k247Open('/m/#'+h)",h);g.wait_for_timeout(w)
        if js:g.evaluate(js);g.wait_for_timeout(400)
        g.screenshot(path='/tmp/fb/r/%s.png'%n)
    for l,k,d,t in [('white',2,1,18),('blue',0,0,14),('red',63,1,12),('green',0,1,22),('dark',95,0,11)]:
        wx(k,d,t,l);shot('look_'+l,None,HIDE)
    wx(2,1,18,'red');shot('team',None,HIDE);shot('alerts','alerts');shot('alerts2','alerts','scrollTo(0,520)');shot('table','table')
    shot('ev','match/1612327');g.click('[data-tab=st]');g.wait_for_timeout(400);g.screenshot(path='/tmp/fb/r/st.png');g.evaluate('scrollTo(0,9999)');g.wait_for_timeout(300);g.screenshot(path='/tmp/fb/r/st2.png')
    wx(1,1,18,'blue');g.click('#kb');g.wait_for_timeout(500);g.click('#kq button:nth-child(3)');g.wait_for_timeout(1600);g.screenshot(path='/tmp/fb/r/bot.png')
    print(err)
'''
exec(s)
