# Dik tutulan telefonda yan oyun: HOPTOS_PHONE=1 python3 tests/phone.py
from lib import go
def f(pg):
    J=lambda s: pg.evaluate(s)
    J("HOP.headless=false;HOP.setLang('tr');HOP.save.q=0;HOP.quality(0)"); pg.wait_for_timeout(1500); print('donuk',J("[HOP.rot(),document.getElementById('app').clientWidth,document.getElementById('app').clientHeight,document.documentElement.scrollWidth]")); pg.screenshot(path='/tmp/ph0.png')
    c=lambda i: J(f"(()=>{{const b=document.getElementById('{i}').getBoundingClientRect();return [b.x+b.width/2,b.y+b.height/2]}})()")
    pg.touchscreen.tap(*c('bgo')); pg.wait_for_timeout(500); pg.screenshot(path='/tmp/ph0b.png'); pg.touchscreen.tap(*c('bgo')); pg.wait_for_timeout(1200); print('sec',J("HOP.scr"),J("HOP.rot()")); pg.screenshot(path='/tmp/ph1.png'); pg.touchscreen.tap(*c('bplay')); pg.wait_for_timeout(5000); print('oyun',J("HOP.G.st"))
    cd=pg.context.new_cdp_session(pg); T=lambda t,p: cd.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':a,'y':b,'id':i} for a,b,i in p]})
    # oyunda sol alt = ekranda (90,120); oyunda yukari = ekranda saga
    T('touchStart',[(110,140,1)]); T('touchMove',[(165,140,1)]); pg.wait_for_timeout(500); print('yukari surukle -> ileri',J("[+HOP.inp.x.toFixed(2),+HOP.inp.y.toFixed(2)]")); T('touchMove',[(110,215,1)]); pg.wait_for_timeout(300); print('saga surukle -> sag',J("[+HOP.inp.x.toFixed(2),+HOP.inp.y.toFixed(2)]")); pg.screenshot(path='/tmp/ph2.png'); T('touchEnd',[])
    a=J("HOP.P.cy"); T('touchStart',[(220,560,2)]); T('touchMove',[(220,640,2)]); T('touchEnd',[]); print('kamera',round(J("HOP.P.cy")-a,2))
    J("HOP.G.st='play'"); n=J("HOP.P.ramN"); pg.touchscreen.tap(*c('br')); pg.wait_for_timeout(100); print('tos',n,J("HOP.P.ramN"))
    pg.touchscreen.tap(*c('mmb')); pg.wait_for_timeout(500); print('harita',J("HOP.G.st")); x,y=c('bm'); pg.touchscreen.tap(x+40,y+30); pg.wait_for_timeout(300); print('hedef',J("HOP.G.mark&&[Math.round(HOP.G.mark.x),Math.round(HOP.G.mark.z)]")); pg.screenshot(path='/tmp/ph3.png')
    J("HOP.closeMap()"); pg.touchscreen.tap(*c('pz')); pg.wait_for_timeout(300); print(J("HOP.G.st")); pg.touchscreen.tap(*c('bset2')); pg.wait_for_timeout(300); b=J("(()=>{const b=document.getElementById('s_mv').getBoundingClientRect();return [b.x,b.y,b.width,b.height]})()"); pg.touchscreen.tap(b[0]+b[2]/2,b[1]+b[3]*.2); pg.wait_for_timeout(300); print('ses %20 civari',J("HOP.save.mv")); pg.screenshot(path='/tmp/ph4.png')
    s=J("(()=>{const e=document.getElementById('set');return [e.scrollHeight,e.clientHeight]})()"); print('kaydirma',s)
    pg.set_viewport_size({'width':844,'height':390}); pg.wait_for_timeout(700); print('telefon yana donunce',J("[HOP.rot(),document.getElementById('app').clientWidth]"))
go(f,390,844)
