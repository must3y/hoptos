# Harita harita zorluk: dakikada alınan hasar (canın yüzdesi) ve patron süreleri; oyuncu ölmez. python3 tests/zorluk.py <baş> <son> <yükseltme 0/1>
from lib import go
import sys,os
def f(pg):
    J=pg.evaluate; J(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'bot.js')).read()); H=['tos','karabas','pamuk','lokman','tosba','oter','horguc','bal']
    for i in range(int(sys.argv[1]),int(sys.argv[2])):
        print(i,H[i%8],J('''([h,i,u])=>{const F=HOP,G=F.G,P=F.P;F.headless=true;F.save.mode='yol';F.save.chal='';F.save.dif=0;F.save.hero=h;F.save.up=u?{hp:4,dmg:4,sp:2,ram:2,xp:2,g:2}:{};F.start({seed:7000+i*3});const o=[0,1,2,3].map(()=>({d:0,t:0,b:0,bd:0,n:0,nd:0}));
        for(let q=0;q<60*60*32&&G.st!='end';q++){if(G.st=='lvl')BOT.card();if(G.st!='play'){F.back();continue}BOT.gate=G.s>390?0:1e9;if(q%7==0)BOT.think();const m=F.st.hp;P.hp=m;const s=o[G.stage],b=!!G.boss,g=G.night>0;F.step(1/60);const x=Math.max(0,m-P.hp)/m;if(b){s.b+=1/60;s.bd+=x}else if(g){s.n+=1/60;s.nd+=x}else{s.t+=1/60;s.d+=x}if(G.fin&&G.night>60)break}
        return o.map((s,k)=>'h'+(k+1)+' %'+Math.round(100*s.d/(s.t/60||1))+'/dk patron '+Math.round(s.b)+'sn %'+Math.round(100*s.bd)).join(' | ')+' sv'+G.lv}''',[H[i%8],i,int(sys.argv[3])]),flush=True)
go(f,300,200)
