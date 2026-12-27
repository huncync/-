// node render_mg.js h01 [--stills 1,5,12] [--w 4]  → h01_mg_silent.mp4 (여러 창으로 나눠 동시에 그림)
const {chromium}=require('playwright');const {spawn,execFileSync}=require('child_process');const path=require('path'),fs=require('fs');
const a=process.argv.slice(2),ep=a[0]||'h01',arg=(k,d)=>a.includes(k)?a[a.indexOf(k)+1]:d,st=arg('--stills',null),N=+arg('--w',4),fps=30,D=__dirname;
const F=['900 100px "Noto Serif KR"','700 48px "Noto Serif KR"','500 46px "Noto Sans KR"','700 46px "Noto Sans KR"'];
(async()=>{const b=await chromium.launch();const open=async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+path.join(D,ep+'.html')+(a.includes('--clean')?'?clean=1':''));await p.waitForFunction(()=>window.READY,null,{timeout:60000});
  await p.evaluate(async F=>{const s=document.body.innerText+[...document.scripts].map(x=>x.textContent).join('').replace(/[^가-힣]/g,'');await Promise.all(F.map(f=>document.fonts.load(f,s)));await document.fonts.ready;},F);return p;};
if(st){const p=await open();for(const t of st.split(',').map(Number)){await p.evaluate(t=>render(t),t);await p.screenshot({path:path.join(D,'stills',`${ep}_${String(t).replace('.','_')}.png`)});}await b.close();return;}
const p0=await open(),T=await p0.evaluate(()=>T),n=Math.round(T*fps),parts=[];
await Promise.all([...Array(N)].map(async(_,k)=>{const p=k?await open():p0,s=Math.round(n*k/N),e=Math.round(n*(k+1)/N),out=path.join(D,'out',`${ep}_p${k}.mp4`);parts[k]=out;
  const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(fps),'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','15','-preset','fast','-threads','1','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-vf','scale=out_color_matrix=bt709',out],{stdio:['pipe','inherit','inherit']});
  for(let i=s;i<e;i++){await p.evaluate(t=>render(t),i/fps);const buf=await p.screenshot({type:'jpeg',quality:96});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
  ff.stdin.end();await new Promise(r=>ff.on('close',r));}));await b.close();
const l=path.join(D,'out','l.txt');fs.writeFileSync(l,parts.map(p=>`file '${p}'`).join('\n'));execFileSync('ffmpeg',['-y','-loglevel','error','-f','concat','-safe','0','-i',l,'-c','copy',path.join(D,ep+'_mg_silent.mp4')]);parts.forEach(p=>fs.unlinkSync(p));fs.unlinkSync(l);console.log('done',n);})();
