# Her ekranda sol üstte geri tuşu görünüyor ve doğru yere dönüyor mu (kaydırılmış sayfada da). python3 tests/geri.py
from lib import go
def f(pg):
    J=pg.evaluate; J("HOP.setLang('tr');HOP.save.q=0;HOP.quality(0)"); n=0
    vis="k=>{const e=document.getElementById(k),b=e.querySelector('.gb');e.scrollTop=9999;const r=b.getBoundingClientRect(),h=document.elementFromPoint(r.x+r.width/2,r.y+r.height/2);return [Math.round(r.x),Math.round(r.y),b.contains(h),e.scrollTop]}"
    def t(ad,ac,ek,don):
        J(ac); pg.wait_for_timeout(250); v=J(vis,ek); pg.screenshot(path=f'/tmp/g{t.i}.png'); t.i+=1; b=J("k=>{const r=document.querySelector('#'+k+' .gb').getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]}",ek); pg.mouse.click(*b); pg.wait_for_timeout(250); s=J("HOP.scr||HOP.G.st"); print('TAMAM' if s==don and v[2] else 'HATA',ad,v,'->',s)
    t.i=0
    t('ayarlar (giriş)',"HOP.title();document.getElementById('bset').click()",'set','title')
    for k,b in [('görevler','btask'),('mağaza','bshop'),('defter','bbook'),('günün turu','bday'),('sınavlar','bch')]: t(k,f"HOP.menu();document.getElementById('{b}').click()",'list','menu')
    t('ayarlar (seçim)',"HOP.menu();document.getElementById('bset3').click()",'set','menu')
    J("HOP.start({map:0})"); pg.wait_for_timeout(1500)
    t('mola',"HOP.pause()",'pause','play'); t('mola ayarları',"HOP.pause();document.getElementById('bset2').click()",'set','pause'); J("document.getElementById('bres').click()")
    t('harita',"HOP.bigMap()",'big','play'); t('tur sonu',"HOP.finish(false)",'end','title')
go(f,844,390)
