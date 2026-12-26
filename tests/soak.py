from lib import go
import json
def f(pg):
    pg.evaluate(open('tests/bot.js').read()); pg.evaluate('HOP.headless=true')
    pg.evaluate('''()=>{const F=HOP,G=F.G,P=F.P;window.CHK=()=>{const b=[];for(const k of ['x','y','z','vx','vy','vz','hp','mom','cy','yaw'])if(!Number.isFinite(P[k]))b.push('P.'+k);if(P.y<F.H(P.x,P.z)-1.2&&!P.air)b.push('yerin altinda '+(P.y-F.H(P.x,P.z)).toFixed(1));if(Math.abs(P.x)>101||Math.abs(P.z)>101)b.push('disarida');for(const e of F.foes)if(!Number.isFinite(e.x+e.y+e.z+e.hp)){b.push('foe '+e.k);break}for(const [n,l] of [['shots',F.shots],['gems',F.gems.slice(0,340)],['bul',F.bul],['dead',F.dead]]){if(l.length>339)b.push(n+' '+l.length);for(const e of l)if(!Number.isFinite(e.x+e.z)){b.push(n+' NaN '+(e.k||''));break}}if(F.foes.length>345)b.push('foes '+F.foes.length);if(!Number.isFinite(G.gold+G.xp))b.push('gold');return b}}''')
    tot={}
    for m in range(3):
        for d in range(3):
            for h in ['tos','karabas','pamuk','lokman','tosba']:
                r=pg.evaluate('''([m,d,h])=>{const F=HOP;Object.assign(F.save,{map:m,dif:d,hero:h});F.save.up={hp:8,dmg:8,sp:4,ram:6,xp:6,g:6,rer:2,rev:1};for(const k of ['t1','t2','t3','t4','t5','t6','w1','w2','w3','w4','w5','w6','w7','w8','n1','n2','n3','n4','n5','s1','s2'])F.save.done[k]=1;const er=new Set();BOT.k=0;BOT.log=[];BOT.gate=200;try{F.start();let c=0;for(let i=0;i<60&&F.G.st!='end';i++){BOT.run(10);F.draw(0);for(const x of CHK())er.add(x)}const win=document.getElementById('bagain').dataset.w;let ex='';if(win){document.getElementById('bagain').click();for(let i=0;i<20&&F.G.st!='end';i++){BOT.run(10);for(const x of CHK())er.add(x)}ex=' gece '+Math.round(F.G.night)}return [win?'KAZANDI':'kaybetti',Math.round(F.G.t),F.G.lv,F.G.kills,Object.values(F.wp).filter(w=>w.e).length+ 'E',Object.keys(F.it).length+'T',ex,[...er].join(';')].join(' ')}catch(e){return 'HATA '+e.stack.slice(0,500)}}''',[m,d,h]); print(m,d,h,r,flush=True)
go(f,300,200)
