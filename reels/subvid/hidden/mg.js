// HIDDEN 그래픽모션 엔진 · 도형 캐릭터(나 = 금색 동그라미, 그 = 검은 네모) · 말풍선 · 블록 · 단어별 등장 글자
// 모든 그림은 시간 t(초)의 함수라 몇 번을 뽑아도 똑같이 나와요. 글자 안전 구역: y 230~1440, x 90~950
const C={paper:'#f3ede2',ink:'#1b1814',dim:'#7d7366',gold:'#9a6a1f',gold2:'#c39a55',line:'#d9cdb8',card:'#fffdf8',soft:'#e6d3ac'};
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,x)=>a+(b-a)*x,seg=(t,a,b)=>clamp((t-a)/(b-a));
const eo=x=>1-Math.pow(1-x,3),ei=x=>x*x*x,eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
// 스프링: 0→1, 살짝 넘쳤다가 자리 잡음
const spr=(t,t0,f=2.2,d=6.5)=>{const x=t-t0;return x<=0?0:1-Math.exp(-d*x)*Math.cos(2*Math.PI*f*x)};
const hit=(t,t0,f=3.2,d=7)=>{const x=t-t0;return x<=0?0:Math.exp(-d*x)*Math.sin(2*Math.PI*f*x)}; // 부딪힌 뒤 출렁임
const io=(t,a,b,i=.35,o=.3)=>Math.min(eo(seg(t,a,a+i)),1-eio(seg(t,b,b+o)));
const mix=(a,b,x)=>{const h=s=>[1,3,5].map(i=>parseInt(s.substr(i,2),16)),p=h(a),q=h(b);return `rgb(${p.map((v,i)=>Math.round(lerp(v,q[i],clamp(x)))).join(',')})`};
const n1=x=>x.toFixed(1);
const g=(s,{x=0,y=0,r=0,sx=1,sy=sx,o=1}={})=>o<=0?'':`<g transform="translate(${n1(x)} ${n1(y)}) rotate(${r.toFixed(2)}) scale(${sx.toFixed(3)} ${sy.toFixed(3)})" opacity="${o.toFixed(3)}">${s}</g>`;
const txt=(s,x,y,sz,o={})=>`<text x="${n1(x)}" y="${n1(y)}" font-size="${sz}" font-weight="${o.w||700}" font-family="${o.serif?"'Noto Serif KR'":"'Noto Sans KR'"}" fill="${o.fill||C.ink}" text-anchor="${o.a||'middle'}" letter-spacing="${o.ls||0}" xml:space="preserve">${s}</text>`;
// 둥근 네모를 일정한 간격의 점으로 → 꼬리 · 가시를 붙일 수 있음
function rr(w,h,r,N=240){r=Math.min(r,w/2,h/2);const a=w-2*r,b=h-2*r,q=Math.PI*r/2,P=2*(a+b)+4*q,out=[];
  const arc=(cx,cy,s,d)=>{const th=s+d/r;return[cx+r*Math.cos(th),cy+r*Math.sin(th),Math.cos(th),Math.sin(th)]};
  for(let i=0;i<N;i++){let d=P*i/N;
    if(d<a){out.push([-a/2+d,-h/2,0,-1]);continue}d-=a;if(d<q){out.push(arc(a/2,-b/2,-Math.PI/2,d));continue}d-=q;
    if(d<b){out.push([w/2,-b/2+d,1,0]);continue}d-=b;if(d<q){out.push(arc(a/2,b/2,0,d));continue}d-=q;
    if(d<a){out.push([a/2-d,h/2,0,1]);continue}d-=a;if(d<q){out.push(arc(-a/2,b/2,Math.PI/2,d));continue}d-=q;
    if(d<b){out.push([-w/2,b/2-d,-1,0]);continue}d-=b;out.push(arc(-a/2,-b/2,Math.PI,d));}
  return out;}
// 말풍선: spike = 가시 길이, tail = 꼬리 끝(가운데 기준 dx), tl = 꼬리 길이
function bubble(w,h,{fill=C.ink,stroke='none',sw=0,spike=0,tail=null,tl=44,r=46,ph=0}={}){
  const N=240,p=rr(w,h,r,N).map(([x,y,nx,ny],i)=>{const k=(i%10)/10,tri=(k<.5?k*2:2-k*2),am=spike*(.7+.3*Math.sin(i*.9+ph));let X=x+nx*tri*am,Y=y+ny*tri*am;
    if(tail!==null&&ny>.95){const d=Math.max(0,1-Math.abs(x-tail)/26);Y+=tl*d;X-=d*14;}return n1(X)+' '+n1(Y)});
  return `<path d="M${p.join('L')}Z" fill="${fill}" stroke="${stroke}" stroke-width="${sw}" stroke-linejoin="round"/>`;}
// 캐릭터: (x, 바닥 y) 기준. mood: calm | sad | wide | guard | happy · look = [-1~1,-1~1]
function who(k,x,y,{s=1,sx=1,sy=1,r=0,mood='calm',look=[0,0],t=0,o=1,sh=1,lift=0,name=false,talk=0}={}){
  const me=k==='me',col=me?C.gold:C.ink,R=66,bl=((t*.31+(me?.15:.62))%1)<.028?.12:1;
  let b=me?`<circle cx="0" cy="${-R}" r="${R}" fill="${col}"/>`:`<rect x="${-R}" y="${-2*R}" width="${2*R}" height="${2*R}" rx="30" fill="${col}"/>`;
  const ex=22,ey=-R-6+look[1]*14,dx=look[0]*20,E=C.card;
  const eye=(cx,side)=>{
    if(mood==='happy')return `<path d="M${cx-12} ${ey+5}q12 -20 24 0" fill="none" stroke="${E}" stroke-width="7.5" stroke-linecap="round"/>`;
    const ry=(mood==='wide'?15:mood==='guard'?7:11)*bl,rx=mood==='wide'?12:9;
    let q=`<ellipse cx="${cx}" cy="${ey}" rx="${rx}" ry="${ry.toFixed(2)}" fill="${E}"/>`;
    if(mood==='sad')q+=`<path d="M${cx-13} ${ey-19+(side<0?6:-3)}L${cx+13} ${ey-19+(side<0?-3:6)}" stroke="${E}" stroke-width="6" stroke-linecap="round"/>`;
    if(mood==='guard')q+=`<path d="M${cx-13} ${ey-14+(side<0?-4:5)}L${cx+13} ${ey-14+(side<0?5:-4)}" stroke="${E}" stroke-width="6" stroke-linecap="round"/>`;
    return q;};
  b+=eye(-ex+dx,-1)+eye(ex+dx,1);
  if(talk>.06)b+=`<ellipse cx="${n1(dx)}" cy="${n1(ey+30)}" rx="${n1(9+talk*5)}" ry="${n1(2+talk*13)}" fill="${E}"/>`; // 말할 때 입
  const id=Math.sin(t*2.6+(me?0:1.3))*.014;sx*=1-id-talk*.03;sy*=1+id+talk*.07;const shd=sh?`<ellipse cx="${n1(x)}" cy="${n1(y+8)}" rx="${n1(62*s*sx*(1-clamp(lift/400)*.5))}" ry="${n1(9*s)}" fill="${C.ink}" opacity="${(.13*o*sh*(1-clamp(lift/400)*.7)).toFixed(3)}"/>`:'';
  return shd+g(b,{x,y:y-lift,r,sx:s*sx,sy:s*sy,o})+(name?txt(me?'나':'그',x,y+58,34,{fill:me?C.gold:C.dim}).replace('<text',`<text opacity="${(+name).toFixed(3)}"`):'');}
// 블록: 숫자나 낱말이 적힌 네모
const block=(w,h,label,{fill=C.card,stroke=C.ink,tc=C.gold,sz=64,serif=true,sw=5,rx=18}={})=>`<rect x="${-w/2}" y="${-h/2}" width="${w}" height="${h}" rx="${rx}" fill="${fill}" stroke="${stroke}" stroke-width="${sw}"/>`+(label?txt(label,0,sz*.36,sz,{fill:tc,serif,w:serif?900:700}):'');
// 글자 층: [t0,t1,html(단어는 공백, 줄은 |),top,class] — 단어마다 아래에서 튀어 올라옴
let TL=[];
function buildText(host,L){TL=L.map(a=>{const d=document.createElement('div');d.className='L '+(a[4]||'');d.style.top=a[3]+'px';let i=0;
  d.innerHTML=a[2].split('|').map(l=>l.split(' ').map(w=>{const go=w.startsWith('*');return `<span class="wm"><span class="wd${go?' gold':''}">${go?w.slice(1):w}</span></span>`}).join(' ')).join('<br>');
  host.appendChild(d);return{a,d,w:[...d.querySelectorAll('.wd')]}});}
function layText(t){for(const{a,d,w}of TL){const on=t>=a[0]-.01&&t<=a[1]+.35;d.style.display=on?'block':'none';if(!on)continue;
  const q=eio(seg(t,a[1],a[1]+.3));d.style.opacity=1-q;d.style.transform=`translateY(${-q*36}px)`;
  w.forEach((e,i)=>{const p=seg(t,a[0]+i*(a[5]||.07),a[0]+i*(a[5]||.07)+.38);e.style.transform=`translateY(${((1-eo(p))*105).toFixed(1)}%) rotate(${((1-eo(p))*5).toFixed(2)}deg)`;});}}
