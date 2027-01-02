// HIDDEN 엔진 · 구독자 전용 1분 영상 공통 틀 (1080×1920)
// 화면 안전 구역: 글자는 y 230~1440, x 90~930 안에만 (인스타 릴스 위 · 아래 · 오른쪽 버튼에 안 가려지게)
// 에피소드 파일은 EP = {no, T, L:[...], hook:{...}, steps:[...], end:{...}} 만 정하면 돼요.
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const seg=(t,a,b)=>clamp((t-a)/(b-a));
const eo=x=>1-Math.pow(1-x,3), eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const back=x=>{const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const lerp=(a,b,x)=>a+(b-a)*x;
const $=id=>document.getElementById(id);
let ELS=[];
function build(){
  $('mh-no').textContent='No.'+String(EP.no).padStart(2,'0');
  const host=$('layers');
  ELS=EP.L.map(a=>{const d=document.createElement('div');d.className='L '+(a[4]||'');d.innerHTML=a[2];d.style.top=a[3]+'px';
    const o=a[7]||{};if(o.left!==undefined)d.style.left=o.left+'px';if(o.align)d.style.textAlign=o.align;if(o.pad)d.style.padding='0 '+o.pad+'px';
    host.appendChild(d);return d;});
}
function lay(t){EP.L.forEach((a,i)=>{const d=ELS[i],[t0,t1]=a,ind=.42,outd=.32;let o=0,tx=0,ty=0,s=1,bl=0,clip=null;
  if(t>=t0&&t<=t1+outd){const pi=seg(t,t0,t0+ind),po=seg(t,t1,t1+outd);o=1;const k=a[5];
    if(k==='mask'){const p=eo(pi);ty=(1-p)*70;clip=(1-p)*100;}
    else if(k==='pop'){s=Math.max(0,back(pi));o=clamp(pi*3);}
    else if(k==='up'){ty=(1-eo(pi))*50;o=eo(pi);}
    else if(k==='drop'){ty=-(1-back(pi))*90;o=clamp(pi*3);}
    else if(k==='right'){tx=(1-eo(pi))*260;o=eo(pi);}
    else if(k==='fade'){o=eo(pi);}
    if(t>t1){const q=eio(po),k2=a[6];
      if(k2==='up'){ty-=q*50;o*=1-q;}else if(k2==='fade'){o*=1-q;}else if(k2==='left'){tx-=q*700;o*=1-q;}
      else if(k2==='zoom'){s*=1+q*.9;o*=1-q;bl=q*10;}else if(k2==='cut'){o=0;}}
  }
  d.style.opacity=o;d.style.transform=`translate(${tx}px,${ty}px) scale(${s})`;d.style.filter=bl?`blur(${bl}px)`:'none';d.style.clipPath=clip!==null?`inset(${clip}% 0 0 0)`:'none';
  // 체크 · 취소선 · 바꿈 같은 작은 움직임: data-on="초"
  d.querySelectorAll('[data-on]').forEach(e=>{const on=+e.dataset.on;e.style.setProperty('--p',eo(seg(t,on,on+(+e.dataset.d||.35))).toFixed(3));});
});}
function typing(t){const h=EP.hook;if(!h)return;const box=$('typ');const vis=t>=h.t0&&t<=h.t1+.3;
  box.style.opacity=vis?1-seg(t,h.t1,h.t1+.3):0;box.style.transform=`translateY(${(1-eo(seg(t,h.t0,h.t0+.4)))*40}px)`;
  const s=[...h.text];let n=0;
  if(t<h.del0)n=Math.floor(s.length*seg(t,h.type0,h.type1));else n=Math.ceil(s.length*(1-seg(t,h.del0,h.del1)));
  $('typ-t').textContent=s.slice(0,n).join('');
  $('typ-c').style.opacity=(Math.floor(t*2.4)%2===0||(t>h.type0&&t<h.del1))?1:0;
  $('typ-ph').style.opacity=n===0?1:0;
}
function steps(t){ // 위쪽 단계 표시(작은 상자 3개)
  const st=EP.steps||[];const sb=$('stepbar');const a=st.length?st[0][0]:0,z=st.length?st[st.length-1][1]:0;
  sb.style.opacity=t>=a-.2&&t<=z+.3?Math.min(seg(t,a-.2,a+.2),1-seg(t,z,z+.3)):0;
  [...sb.children].forEach((c,i)=>{const s=st[i];if(!s){c.style.display='none';return;}
    c.classList.toggle('cur',t>=s[0]&&t<s[1]);c.style.setProperty('--p',eo(seg(t,s[1]-.6,s[1]-.25)).toFixed(3));});
}
function render(t){
  lay(t);typing(t);steps(t);
  // 마스트헤드: 끝 카드 전까지
  const e=EP.end.t0;$('mast').style.opacity=1-seg(t,e-.4,e);
  // 끝 카드
  const pe=seg(t,e,e+.5);$('endcard').style.opacity=eo(pe);$('endcard').style.transform=`translateY(${(1-eo(pe))*30}px)`;
  $('endcard').querySelectorAll('[data-on]').forEach(x=>{const on=+x.dataset.on;const p=eo(seg(t,on,on+.45));x.style.opacity=p;x.style.transform=`translateY(${(1-p)*24}px)`;});
  // 장면 전환 빛
  let f=0;(EP.flash||[]).forEach(a=>{if(t>=a&&t<a+.14)f=Math.max(f,1-seg(t,a,a+.14));});$('flash').style.opacity=f*.7;
  // 진행 표시(마스트헤드 아래 금색 선)
  $('prog').style.transform=`scaleX(${clamp(t/EP.end.t0)})`;
}
window.addEventListener('load',async()=>{build();await document.fonts.ready;const qt=new URLSearchParams(location.search).get('t');render(qt?+qt:0);window.READY=true;});
