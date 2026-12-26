from lib import go
import random,sys
errs=[]
def f(pg):
    pg.on('pageerror',lambda e:errs.append(str(e)[:300])); random.seed(int(sys.argv[1])); pg.evaluate('HOP.headless=false;HOP.save.q=0;HOP.quality(0);HOP.save.akce=900'); seen={}
    pg.evaluate("window.CLK=()=>{const v=[...document.querySelectorAll('button')].filter(b=>b.offsetParent&&!b.disabled&&b.dataset.a!='wide'&&b.id!='bquit'||b.id=='bquit'&&b.offsetParent&&Math.random()<.15);if(!v.length)return '';const b=v[Math.floor(Math.random()*v.length)];b.click();b.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));b.dispatchEvent(new PointerEvent('pointerup',{bubbles:true}));return b.id||b.className}")
    for i in range(int(sys.argv[2])):
        sc=pg.evaluate("HOP.scr||HOP.G.st"); seen[sc]=seen.get(sc,0)+1
        r=random.random()
        if sc=='menu' and r>.6: pg.evaluate("HOP.start({map:Math.random()*4|0,hero:Object.keys(HOP.save.fk).length%2?'bal':'oter',ch:Math.random()<.5?['gece']:[]})"); pg.wait_for_timeout(300); continue
        if r<.07:
            w,h=random.choice([(390,844),(844,390),(360,640),(740,360),(1280,720)]); pg.set_viewport_size({'width':w,'height':h}); pg.wait_for_timeout(120)
            q=pg.evaluate("[document.getElementById('gl').clientWidth,innerWidth,HOP.ren.domElement.width/HOP.ren.domElement.height-innerWidth/innerHeight,document.documentElement.scrollWidth]")
            if abs(q[2])>.02 or q[0]!=q[1] or q[3]>q[1]: print('BOYUT',q)
        elif r<.2: pg.evaluate("HOP.G.st=='play'&&(HOP.G.xp+=40,HOP.G.gold+=30,HOP.inp.y=1)")
        elif r<.25: pg.evaluate("(()=>{const o=HOP.things.find(o=>o.k=='tezgah'&&!o.used);if(o&&HOP.G.st=='play'){HOP.P.x=o.x;HOP.P.z=o.z+1.9;HOP.P.y=o.y}})()")
        elif r<.28: pg.keyboard.press('m')
        elif r<.31: pg.keyboard.press('Escape')
        elif r<.34: pg.evaluate("HOP.G.st=='play'&&HOP.finish(Math.random()<.5)")
        else: pg.evaluate('CLK()')
        pg.wait_for_timeout(60)
    print('ekranlar',seen,'hatalar',set(errs))
    pg.set_viewport_size({'width':390,'height':844}); pg.evaluate("HOP.title();HOP.settings()"); 
    for v in (0,100,35):
        pg.evaluate("v=>{const e=document.getElementById('s_mv');e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}))}",v); print('muzik',v,pg.evaluate("[HOP.AC()[1]?.gain.value,HOP.AC()[2]?.gain.value,JSON.parse(localStorage.hoptos1).mv]"))
go(f)
