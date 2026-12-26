# Gece dengesi: otomatik oyuncu patrondan sonra kapıya girmez, ölene kadar kalır. python3 tests/gece.py <kahraman no baş> <son> <harita> <yükseltme 0/1>
from lib import go
import sys,os
def f(pg):
    J=pg.evaluate; J(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'bot.js')).read()); H=['tos','karabas','pamuk','lokman','tosba','oter','horguc','bal']
    for i in range(int(sys.argv[1]),int(sys.argv[2])):
        print(H[i%8],'harita',sys.argv[3],J('''([h,m,up,i])=>{const F=HOP,G=F.G,P=F.P;F.headless=true;F.save.up=up?{hp:4,dmg:4,sp:3,ram:3,xp:3,g:3}:{};F.save.chal='';BOT.stay=true;BOT.gate=1e9;const o=[];
        const heal=()=>{if(!G.gate)P.hp=Math.max(P.hp,F.st.hp*.5)};if(m==1)F.save.hero=h,F.save.mode='yol',F.start({seed:50+i});else{F.save.hero=h;F.save.mode='yol';F.start({seed:50+i})}let last=-1;
        for(let q=0;q<5000&&G.st!='end';q++){if(G.stage<m-1&&G.gate&&!(G.prize>0)){if(G.st=='lvl')BOT.card();P.inv=9;P.x=G.gate.x;P.z=G.gate.z;P.y=F.H(P.x,P.z);F.step(1/60);continue}heal();if(G.s>300&&!G.boss&&!G.gate){const o=F.things.find(t=>t.k=='kapi');if(G.st=='lvl')BOT.card();for(let z=0;z<150&&!G.boss&&G.st=='play';z++){P.x=o.x+1;P.z=o.z+1;if(!z)P.y=F.H(P.x,P.z);P.inv=1;F.inp.x=F.inp.y=0;F.step(1/60)}}BOT.gate=1e9;try{BOT.run(.5)}catch(e){return 'HATA '+G.st+' h'+G.map+' stage'+G.stage+' '+e.stack.slice(0,600)}const n=Math.floor(G.night/30);if(G.gate&&G.night>1&&n!=last){last=n;o.push(n*30+'sn:can%'+Math.round(100*P.hp/F.st.hp)+' d'+F.foes.length+' sv'+G.lv)}if(G.night>900)break}
        return 'GECE '+Math.round(G.night)+'sn '+(o.length>6?o.filter((x,i)=>i%2==0):o).join(', ')}''',[H[i%8],int(sys.argv[3]),int(sys.argv[4]),i]),flush=True)
go(f,300,200)
