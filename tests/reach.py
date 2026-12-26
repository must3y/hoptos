from lib import go
def f(pg):
    print(pg.evaluate('''()=>{const out=[];for(let m=0;m<3;m++){HOP.save.map=m;HOP.start();const S=1.25,L=80,W=2*L+1,H=HOP.H,ix=(i,j)=>(i+L)+(j+L)*W,seen=new Uint8Array(W*W),q=[[0,0]];seen[ix(0,0)]=1;const h=(i,j)=>H(i*S,j*S);
    const vents=HOP.things.filter(t=>t.k=='baca').map(t=>[Math.round(t.x/S),Math.round(t.z/S)]);const V=new Set(vents.map(v=>ix(...v)));let ventUse=0;
    const run=()=>{while(q.length){const [i,j]=q.pop(),a=h(i,j);for(let d=0;d<8;d++){const di=[1,-1,0,0,1,1,-1,-1][d],dj=[0,0,1,-1,1,-1,1,-1][d];for(let r=1;r<4;r++){const u=i+di*r,v=j+dj*r;if(Math.abs(u)>L-2||Math.abs(v)>L-2)break;const e=h(u,v);if(e-a<2.1&&!seen[ix(u,v)]){let ok=1;for(let k=1;k<=r;k++)if(h(i+di*k,j+dj*k)-a>2.1)ok=0;if(ok){seen[ix(u,v)]=1;q.push([u,v])}}}}}};run();
    const bad=HOP.things.filter(t=>{const i=Math.round(t.x/S),j=Math.round(t.z/S);for(let a=-1;a<2;a++)for(let b=-1;b<2;b++)if(seen[ix(i+a,j+b)])return false;return true});let n=0,c=0;for(let i=-70;i<70;i++)for(let j=-70;j<70;j++){n++;c+=seen[ix(i,j)]}
    out.push(m+': ulasilan %'+Math.round(100*c/n)+' ulasilamayan: '+(bad.map(t=>t.k).join(',')||'yok')+' | adet '+JSON.stringify(HOP.things.reduce((a,t)=>(a[t.k]=(a[t.k]||0)+1,a),{})))}return out.join('\\n')}'''))
go(f)
