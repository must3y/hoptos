# Başlangıç zorluğu: ilk dört dakikada çevredeki düşman sayısı ve alınan hasar. python3 tests/basla.py <acemi 0/1> <tur>
# acemi: geç tepki verir, tos atmaz, kartı rastgele seçer (yeni oyuncuya yakın)
from lib import go
import sys,os
def f(pg):
    pg.evaluate(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'bot.js')).read()); H=['tos','pamuk','karabas','tosba']
    for i in range(int(sys.argv[2])):
        r=pg.evaluate('''([h,a,i])=>{const F=HOP,G=F.G,P=F.P;F.headless=true;F.save.up={};F.save.chal='';F.save.dif=0;F.save.hero=h;F.save.mode='yol';F.start({seed:300+i});BOT.gate=1e9;const o=[];let dmg=0,died=0,sum=0,n=0,last=P.hp;
        for(let q=0;q<240*60&&G.st!='end';q++){if(G.st=='lvl'){if(a)F.choose(Math.random()*F.offer.length|0);else BOT.card();if(G.st=='lvl')F.back()}if(q%(a?24:7)==0){const rm=F.ram;BOT.think()}if(a&&P.ramT>0){P.ramT=0}const b=P.hp;F.step(1/60);if(P.hp<b)dmg+=b-P.hp;if(!a||1){if(P.hp<F.st.hp*.12&&!died)died=Math.round(G.t)}if(died&&P.hp<30)P.hp=30;
          sum+=F.foes.filter(e=>Math.hypot(e.x-P.x,e.z-P.z)<14).length;n++;if((q+1)%1800==0){o.push(Math.round(G.t)+'sn yakin'+(sum/n).toFixed(0)+' top'+F.foes.length+' hasar'+Math.round(dmg)+' sv'+G.lv);sum=n=dmg=0}}
        return (died?'OLUR '+died+'sn ':'yasar ')+o.join(' | ')}''',[H[i%4],int(sys.argv[1]),i]); print(H[i%4],r,flush=True)
go(f,300,200)
