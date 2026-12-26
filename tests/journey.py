from lib import go
import sys,json,os
R=os.path.dirname(os.path.abspath(__file__))
def f(pg):
    pg.evaluate(open(R+'/bot.js').read()); pg.evaluate("HOP.headless=true;window.HEAL="+(sys.argv[4] if len(sys.argv)>4 else '0')); H=['tos','karabas','pamuk','lokman','tosba','oter','horguc','bal']
    for i in range(int(sys.argv[1])):
        r=pg.evaluate('''([h,up,i,g])=>{const F=HOP,G=F.G,P=F.P;F.save.mode='yol';F.save.chal='';F.save.dif=0;F.save.hero=h;F.save.up=up?{hp:4,dmg:4,sp:2,ram:2,xp:2,g:2}:{};const o=[];try{F.start({seed:900+i});let s=-1,bt=0;BOT.k=0;BOT.log=[];BOT.gate=0;const th=BOT.think.bind(BOT);
        for(let q=0;q<520&&G.st!='end';q++){BOT.gate=G.t+(G.s<g?1e9:-1);if(G.gate){const d=F.dist?0:0;}if(G.stage!==s){s=G.stage;o.push('| h'+(s+1)+' t'+Math.round(G.t)+' sv'+G.lv+' can'+Math.round(P.hp)+'/'+F.st.hp)}const b=G.boss;if(b&&!bt)bt=G.t;if(G.st=='play')P.hp=Math.min(F.st.hp,P.hp+F.st.hp*HEAL);if(!b&&bt){o.push('patron '+Math.round(G.t-bt)+'sn');bt=0}BOT.run(5)}
        return [document.getElementById('eh').textContent,'t'+Math.round(G.t),'harita'+(G.stage+1),'sv'+G.lv,G.kills,'gece'+Math.round(G.night),G.boss?'patronda oldu %'+Math.round(100*G.boss.hp/G.boss.max):'',Object.entries(F.wp).map(([k,w])=>k+w.l+(w.e?'E':'')).join(','),o.join(' ')].join(' ')}catch(e){return 'HATA '+e.stack.slice(0,500)}}''',[H[i%8],int(sys.argv[2]),i,int(sys.argv[3])]); print(i,H[i%8],r,flush=True)
go(f,300,200)
