# Silah dengesi: her silah tek başına, aynı koşulda 60 sn; saniyedeki gerçek hasar ve devrilen düşman.
# 4. ve 5. sütun: Zor zorlukta süper silah, bir de patrona tek başına vurduğu hasar.
# python3 tests/silah.py [tekrar] [silah,silah]   (PORT ile yan yana koşar)
from lib import go
import sys,os
N=int(sys.argv[1]) if len(sys.argv)>1 else 2
ONLY=sys.argv[2].split(',') if len(sys.argv)>2 else None
JS='''([k,l,e,t0,n,dif,bs])=>{const F=HOP,G=F.G,P=F.P;let d=0,kl=0,bd=0,bt=0;for(let r=0;r<n;r++){
 F.headless=true;F.save.mode='tek';F.save.chal='';F.save.up={};F.save.hero='tos';F.start({map:0,seed:900+r*7,dif});
 for(const q in F.wp)delete F.wp[q];const w=F.wp[k]=F.mkW(k),b=F.WP[k].b,u=F.WP[k].u;w.l=l;w.e=e?1:undefined;
 for(let i=0;i<(l-1)*2;i++){const s=u[i%u.length];if(s=='dmg')w.s.dmg+=Math.max(1,b.dmg*.2*1.3);else if(s=='cd')w.s.cd*=1-.065*1.3;else if(s=='n'||s=='hit'){if(i%(u.length*2)<u.length)w.s[s]++}else w.s[s]+=b[s]*.09*1.3}
 G.t=t0;G.tl=bs?2:9999;BOT.gate=1e9;let a=0,k0=0;for(let q=0;q<60*68;q++){G.xp=0;G.gold=0;P.hp=F.st.hp;if(G.st=='lvl')BOT.card();if(G.st!='play'){F.back();continue}if(!bs&&G.t>415)G.t=t0;if(q%7==0)BOT.think();const B=G.boss,h=B&&(B.hp=B.max);F.step(1/60);if(B&&B.hp<=B.max){bd+=h-B.hp;bt+=1/60}if(q==480){a=F.dmgBy()[k]||0;k0=G.kills}}
 d+=(F.dmgBy()[k]||0)-a;kl+=G.kills-k0}return bs?[Math.round(bd/bt),Math.round(bt/n),k]:[Math.round(d/n/60),Math.round(kl/n),Object.keys(F.wp).join()]}'''
def f(pg):
    J=pg.evaluate; J(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'bot.js')).read())
    print('silah      | sv1 hasar/sn devrilen | sv6 | süper sv9 | Zor süper | patron hasar/sn, süre')
    for k in ONLY or J("Object.keys(HOP.WP)"):
        o=[J(JS,[k,l,e,t,N,d,b]) for l,e,t,d,b in ((1,0,50,1,0),(6,0,180,1,0),(9,1,330,1,0),(9,1,330,2,0),(9,1,416,1,1))]
        print(f'{k:10}',' | '.join(f'{a:5} {b:5}' for a,b,_ in o),'' if o[0][2]==k else o[0][2],flush=True)
go(f,300,200)
