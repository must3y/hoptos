()=>{const F=HOP,G=F.G,P=F.P,H=Math.hypot;window.BOT={log:[],wa:0,wt:0,px:0,pz:0,st:0,gate:300,
think(){let mx=0,mz=0,n=0,cx=0,cz=0;const add=(dx,dz,w)=>{const l=H(dx,dz)||1;mx+=dx/l*w;mz+=dz/l*w};
 for(const e of F.foes){const dx=e.x-P.x,dz=e.z-P.z,q=H(dx,dz),r=e.o.boss?10:5;if(q<r){add(-dx,-dz,(r-q)/r*(e.o.boss?3:1.3));if(q<4){n++;cx+=dx;cz+=dz}}}
 for(const b of F.bul){const q=H(b.x-P.x,b.z-P.z);if(q<5)add(P.x-b.x+b.vz*.3,P.z-b.z-b.vx*.3,1.2)}
 for(const b of F.mets)if(b.h&&H(b.x-P.x,b.z-P.z)<b.r+1.2)add(P.x-b.x,P.z-b.z,2.6);
 let best=null,bs=0;for(const g of F.gems){const q=H(g.x-P.x,g.z-P.z);if(q<13){const s=(g.k=='can2'?(P.hp<60?30:0):g.v)/(q+2);if(s>bs){bs=s;best=g}}}
 if(best)add(best.x-P.x,best.z-P.z,.9);
 const goal=F.things.filter(o=>!o.used&&(o.k=='dilek'||o.k=='kupcuk'||(o.k=='sandik'&&(o.free||G.gold>=10+G.chests*7+G.chests**1.7*1.4))||(o.k=='kapi'&&G.t>this.gate))).map(o=>[H(o.x-P.x,o.z-P.z)*(o.k=='kapi'?.05:1),o]).sort((a,b)=>a[0]-b[0])[0];
 if(G.gate&&!this.stay){const o=G.gate;add(o.x-P.x,o.z-P.z,2.2)}else if(G.gate&&H(G.gate.x-P.x,G.gate.z-P.z)<7)add(P.x-G.gate.x+.1,P.z-G.gate.z,3);else if(goal&&!G.boss&&!(G.gate&&goal[1].k=='kapi')){const o=goal[1],q=H(o.x-P.x,o.z-P.z);if((o.k=='dilek'||o.k=='kapi')&&q<2){mx*=.6;mz*=.6}else add(o.x-P.x,o.z-P.z,.8)}
 if(this.wt-->0){mx=Math.sin(this.wa)*2;mz=Math.cos(this.wa)*2}else if(H(P.x-this.px,P.z-this.pz)<.25&&H(mx,mz)>.4){this.st++;if(this.st>3){this.wa=Math.random()*6.28;this.wt=7;this.st=0;F.hop()}}else this.st=0;this.px=P.x;this.pz=P.z;
 for(const w of F.waves)if(w.h&&!w.done){const q=H(P.x-w.x,P.z-w.z)-w.r;if(q>0&&q<w.sp*.2)F.hop()}
 if(n>=3){F.ram()}else if(n>=1&&Math.random()<.05)F.ram();if(Math.random()<.05)F.hop();
 const l=H(mx,mz);if(l<.05){F.inp.x=F.inp.y=0;return}mx/=l;mz/=l;const fx=Math.sin(P.cy),fz=Math.cos(P.cy);F.inp.y=mx*fx+mz*fz;F.inp.x=-mx*fz+mz*fx},
card(){const o=F.offer;let b=0,s=-9;o.forEach((c,i)=>{const v=(c.t=='e'?20:c.t=='w'?(F.wp[c.k]?3:4):c.t=='i'?(c.c<=G.gold?5:-9):2.6)+c.r+Math.random();if(v>s){s=v;b=i}});if(s<-2)F.back();else F.choose(b)},
run(sec){for(let i=0;i<sec*60;i++){if(G.st=='lvl')this.card();if(G.st!='play')return;if(i%7==0)this.think();F.step(1/60);if(++this.k%2400==0)this.log.push([Math.round(G.t),'lv'+G.lv,'hp'+Math.round(P.hp)+'/'+F.st.hp,'f'+F.foes.length,'k'+G.kills,'g'+G.gold,'c'+G.chests,G.boss?'boss'+Math.round(100*G.boss.hp/G.boss.max):''].join(' '))}},k:0}}
