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
exec(s)
