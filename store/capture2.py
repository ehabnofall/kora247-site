s=open('/tmp/ap/rv.py').read()
s=s[:s.index("    for t in ['white'")].replace("'height':800}","'height':800},device_scale_factor=3").replace("8126","8127")
s+='''
    def look(t):
        g.evaluate("k247Open('/m/#look')");g.wait_for_timeout(400);g.click(f'[data-lk={t}]');g.wait_for_timeout(300)
    def shot(n,h,js=None):
        g.evaluate("h=>k247Open('/m/#'+h)",h);g.wait_for_timeout(1200)
        if js:g.evaluate(js);g.wait_for_timeout(500)
        g.screenshot(path='/tmp/ps/r/%s.png'%n)
    HIDE="[...document.querySelectorAll('#v *')].filter(x=>/ضيف المباريات على/.test(x.textContent)&&x.parentElement&&x.parentElement.id==='v').forEach(x=>x.remove())"
    for t in ['white','dark','red','blue','green']:
        look(t);shot('look_'+t,'team',HIDE)
    look('red');shot('team','team',HIDE)
'''
exec(s)
