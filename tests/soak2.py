from lib import go
import sys
def f(pg):
    pg.evaluate(open('tests/bot.js').read()); src=open('tests/soak.py').read(); a=src.index("window.CHK"); pg.evaluate("()=>{const F=HOP,G=F.G,P=F.P;"+src[a:src.index("return b}}''')",a)]+"return b}}"); pg.evaluate('HOP.headless=true')
    pg.evaluate("t=>{for(const k of t)HOP.save.done[k]=1}",[x+str(i) for x in 'twnsh' for i in range(1,15)])
    H=['tos','karabas','pamuk','lokman','tosba','oter','horguc','bal']; C=['','dev','hizli','cam','tek','yayli','fakir','gece','sel']; n=0
    for i in range(int(sys.argv[1]),int(sys.argv[2])):
        h=H[i%8]; m=(i//2+i)%4; d=[0,0,1,0,2][i%5]; c=C[i%9]
        r=pg.evaluate('''([m,d,h,c,i])=>{const F=HOP;F.save.up={hp:5,dmg:5,sp:3,ram:4,xp:4,g:4,rer:2,rev:1};const er=new Set();BOT.k=0;BOT.log=[];BOT.gate=c=='hizli'?100:200;try{const t0=performance.now();F.start(i%11==10?F.daily():{map:m,dif:d,hero:h,ch:c?[c]:[]});const bt=Math.round(performance.now()-t0);let c2=0;const W=Object.keys(F.WP);F.wp[W[i%W.length]]??=F.mkW(W[i%W.length]);F.wp[W[(i*5+3)%W.length]]??=F.mkW(W[(i*5+3)%W.length]);if(i%4==1)for(const k in F.IT)F.it[k]=1;if(i%4==2)for(const k in F.wp)F.wp[k].e=1;F.calc();for(let q=0;q<60&&F.G.st!='end';q++){if(q%5==4)F.drink(q%6);BOT.run(10);F.draw(0.016);for(const x of CHK())er.add(x)}return [document.getElementById('bagain').dataset.w?'KAZANDI':'kaybetti',Math.round(F.G.t)+'sn','sv'+F.G.lv,F.G.kills,'kur'+bt+'ms',Object.keys(F.wp).join(','),[...er].join(';')].join(' ')}catch(e){return 'HATA '+e.stack.slice(0,400)}}''',[m,d,h,c,i]); print(i,h,m,d,c,r,flush=True)
    print('EKSIK CEVIRI',pg.evaluate("(()=>{HOP.setLang('en');return [...HOP.MISS]})()"))
go(f,300,200)
