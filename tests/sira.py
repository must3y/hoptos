import sys; pass
from lib import go
MOCK='''window.CL=[];window.MODE=%s;window.Capacitor={isNativePlatform:()=>true,nativePromise:(p,m,o)=>{if(p!='HoptosScores')return Promise.resolve({});CL.push(m+' '+JSON.stringify(o));if(m=='login'){if(MODE=='yok'&&!o.force)return Promise.resolve({ok:false});return new Promise(r=>setTimeout(()=>r({ok:true,name:'Musti'}),50))}if(MODE=='hata'&&m=='top')return Promise.reject(new Error('offline'));if(m=='top'){const N=['CometRam','Lena_92','<img src=x onerror=alert(1)>','ağaçkakan','Very Long Player Name That Never Ends','p6','p7','p8'];const rows=MODE=='bos'?[]:N.slice(0,o.count).map((n,i)=>({rank:i+1,name:n,score:812450-i*61234,me:false}));return Promise.resolve({rows,total:rows.length?1284:0,mine:rows.length?{rank:137,name:'Musti',score:25000,me:true}:undefined})}return Promise.resolve({ok:true})}}'''
def mk(k,mode,w,h,ins):
    def f(pg):
        pg.add_init_script(MOCK%("'"+mode+"'")); pg.reload(); pg.wait_for_function('window.HOP',timeout=60000); J=pg.evaluate
        pg.add_style_tag(content='#app{--sl:%s!important;--sr:%s!important}#soft{display:none!important}'%(ins,ins)); J("HOP.headless=true;HOP.quality(0);HOP.setLang('%s');HOP.save.best=25000;HOP.title()"%('de' if k==3 else 'tr')); pg.wait_for_timeout(400)
        def s(n): J("for(let i=0;i<4;i++)HOP.draw(.03)"); pg.wait_for_timeout(300); pg.screenshot(path=f'/tmp/r{k}{n}.png')
        s(0); print(k,mode,J("CL"),'gcs',J("HOP.save.gcs"))
        if mode=='yok': pg.click('#rank button',force=True); pg.wait_for_timeout(400); s(1); print(J("CL"))
        elif mode=='var':
            pg.click('#rank',force=True); pg.wait_for_timeout(300); s(1); pg.click('#ltb button[data-s=week]',force=True); pg.wait_for_timeout(200); print(J("CL.slice(-2)")); pg.click('#bback',force=True); print(J("HOP.scr"))
            J("HOP.start({map:0,dif:0,hero:'tos',ch:[]});for(let i=0;i<300;i++)HOP.step(.0166);HOP.G.kills=3000;HOP.finish(false)"); pg.wait_for_timeout(200); print(J("CL.slice(-1)")); J("HOP.start(HOP.daily());HOP.finish(false)"); print('gunluk gonderdi mi',J("CL.slice(-1)"))
    return f
for k,(m,w,h,i) in enumerate([('var',844,390,'59px'),('yok',844,390,'59px'),('hata',844,390,'59px'),('var',667,375,'0px'),('bos',844,390,'59px')]): go(mk(k,m,w,h,i),w,h)
