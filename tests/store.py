# Mağaza ekran görüntüleri: python3 tests/store.py <boyut> <diller>  ->  store/<boyut>/<dil>/1..6.jpg
from lib import go
import os, sys, time
SIZE={'iphone69':(956,440,3),'iphone63':(874,402,3),'ipad13':(1376,1032,2)}
CAP={'en':['Hop. Ram. Survive.','Ram the whole horde','Face giant bosses','Build your own power','Eight animal heroes','Three worlds, one giant'],
'tr':['Zıpla. Tosla. Hayatta kal.','Bütün sürüye tosla','Dev patronlarla kapış','Kendi gücünü kur','Sekiz hayvan kahraman','Üç dünya, bir dev'],
'de':['Hüpfen. Rammen. Überleben.','Ramme die ganze Horde','Besiege riesige Bosse','Bau deine eigene Stärke','Acht tierische Helden','Drei Welten, ein Riese'],
'es':['Salta. Embiste. Sobrevive.','Embiste a toda la horda','Enfréntate a jefes gigantes','Crea tu propio poder','Ocho héroes animales','Tres mundos, un gigante'],
'pt':['Pule. Dê marrada. Sobreviva.','Marradas na horda inteira','Enfrente chefes gigantes','Monte o seu poder','Oito heróis animais','Três mundos, um gigante']}
size=sys.argv[1]; langs=sys.argv[2].split(','); only=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(1,7)
PLAY='''([m,h,ws,sec,boss,seed])=>{const F=HOP,P=F.P,G=F.G;F.start({map:m,dif:1,hero:h,ch:[],seed});BOT.gate=1e9;for(const k of ws){F.wp[k]??=F.mkW(k);F.wp[k].l=5}F.calc();G.t=150;
const go=n=>{for(let i=0;i<n;i++){P.inv=9;P.hp=F.st.hp;if(G.st=='lvl')BOT.card();if(i%7==0)BOT.think();F.step(1/60)}};go(sec*60);
if(boss){const o=F.things.find(t=>t.k=='kapi');for(let i=0;i<400&&!G.boss;i++){P.x=o.x+1.2;P.z=o.z+1.2;if(i<2)P.y=F.H(P.x,P.z);P.inv=9;F.inp.x=F.inp.y=0;if(G.st=='lvl')BOT.card();F.step(1/60)}
go(150);const near=()=>{const e=G.boss;if(!e)return;const q=Math.hypot(e.x-P.x,e.z-P.z);return q>6.5&&q<10};for(let i=0;i<900&&!near();i++)go(1);const e=G.boss;if(e){P.cy=Math.atan2(e.x-P.x,e.z-P.z)+.3;for(let i=0;i<10;i++){P.inv=9;F.inp.x=F.inp.y=0;if(G.st=='lvl')BOT.card();F.step(1/60);F.draw(1/60)}G.mark=null}return [F.foes.length,!!e,G.st].join()}
const see=()=>{let s=0;for(const e of F.foes){const dx=e.x-P.x,dz=e.z-P.z,q=Math.hypot(dx,dz),c=(dx*Math.sin(P.cy)+dz*Math.cos(P.cy))/(q||1);if(q>2&&q<22&&c>.75)s+=e.o.boss?40:1}return s};
let best=0;for(let k=0;k<70;k++){go(10);best=Math.max(best,see())}
for(let k=0;k<900;k++){go(2);if(see()>=best*.85)break}
const aim=()=>{let bx=0,b=-1;const c0=P.cy;for(let a=0;a<48;a++){P.cy=a/48*6.283;const v=see();if(v>b){b=v;bx=P.cy}}P.cy=bx};aim();
for(let i=0;i<14;i++){P.inv=9;if(G.st=='lvl')BOT.card();F.step(1/60);F.draw(1/60)}G.mark=null;return [F.foes.length,see(),!!G.boss,G.st].join()}'''
DEV='''()=>{const F=HOP,P=F.P,G=F.G;F.start({run:{v:1,full:1,stage:3,hero:'lokman',dif:0,ch:[],seed0:7,hp:300,g:{t:1300,lv:62,xp:0,kills:9000,gold:80,chests:9,rer:1,rev:0,hitN:0,magT:9,shT:0,goldT:0,gf:0},nk:{hayat:{l:6,v:140}},it:{},bl:{},dmg:{},wp:[['tuy',14,{dmg:30,cd:.7,n:7,hit:4},0],['fisek',12,{dmg:40,cd:1.4,n:4,r:3},0],['sahin',9,{dmg:90,cd:1,n:2},0]]}});
const st=n=>{for(let i=0;i<n;i++){P.inv=9;if(G.st=='lvl')BOT.card();F.step(1/60)}};st(800);const e=G.boss;for(let i=0;i<150;i++){e.act=null;e.at=9;e.x=2;e.z=5;e.y=F.H(2,5);P.x=-2;P.z=-12;P.y=F.H(-2,-12);P.cy=.12;P.inv=9;if(G.st=='lvl')BOT.card();F.step(1/60);if(i>90)F.draw(1/60)}}'''
def f(pg):
    J=pg.evaluate; J(open(os.path.join(os.path.dirname(__file__),'bot.js')).read()); J("HOP.headless=true;HOP.save.q=2;HOP.quality(2);for(const h of Object.keys(HOP.save.done))0")
    J("t=>{for(const k of t)HOP.save.done[k]=1}",[x+str(i) for x in 'twnsh' for i in range(1,15)])
    pg.add_style_tag(content='''#soft,#tip,#fps,#ban,#toast,#vig{display:none!important}#cap{position:absolute;left:50%;bottom:16px;transform:translateX(-50%) rotate(-1.5deg);z-index:9;background:#c92f3e;color:#fff3dc;border:4px solid #2a1836;box-shadow:0 6px 0 #2a1836;padding:9px 20px 8px;font:400 26px/1.1 Bungee,sans-serif;text-transform:uppercase;white-space:nowrap}#cap.t{bottom:auto;top:16px}#cap.l{left:24px;transform:rotate(-1.5deg)}#cap.h{left:132px;bottom:20px;font-size:21px;transform:rotate(-1.5deg)}''')
    J("document.getElementById('app').append(Object.assign(document.createElement('div'),{id:'cap'}))")
    if size=='ipad13': pg.add_style_tag(content='#cap{font-size:40px;bottom:34px}#cap.t{top:34px}')
    def shot(n,pos=''):
        for g in langs:
            J("([g,t,p])=>{HOP.setLang(g);const c=document.getElementById('cap');c.textContent=t;c.className=p;for(let i=0;i<2;i++)HOP.draw(0)}",[g,CAP[g][n-1],pos]); pg.wait_for_timeout(250)
            d=f'store/{size}/{g}'; os.makedirs(d,exist_ok=True); pg.screenshot(path=f'{d}/{n}.jpg',type='jpeg',quality=90)
    t=time.time()
    for n in only:
        J("g=>HOP.setLang(g)",langs[0])
        if n==1: J("HOP.title();for(let i=0;i<90;i++)HOP.draw(1/60)"); shot(1,'l')
        if n==2: print(J(PLAY,[0,'tos',['boynuz','davul','fisek'],60,False,5])); shot(2)
        if n==3: print(J(PLAY,[2,'karabas',['ayna','davul','tuy'],25,True,9])); shot(3)
        if n==4: print(J(PLAY,[1,'pamuk',['yumak','korizi'],25,False,11])); J("()=>{for(let i=0;i<9000&&HOP.G.st!='lvl';i++){HOP.P.inv=9;if(i%7==0)BOT.think();HOP.step(1/60)}}"); shot(4)
        if n==5: J("HOP.title();HOP.menu();for(let i=0;i<60;i++)HOP.draw(1/60)"); shot(5,'h')
        if n==6: J(DEV); shot(6,'l')
        print(size,n,round(time.time()-t),'sn',flush=True)
w,h,d=SIZE[size]; ALL=langs
# her dil ayrı oynatılır: patron adı ve uçuşan yazılar da o dilde çıksın
for g in ALL: langs=[g]; go(f,w,h,d)
