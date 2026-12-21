// node render.js h01 [--stills 1,5,12] [fps]  → h01.mp4 (무음 · 음악은 인스타 앱에서)
const {chromium}=require('playwright');const {spawn}=require('child_process');const path=require('path');
const a=process.argv.slice(2);const ep=a[0]||'h01';const st=a.includes('--stills')?a[a.indexOf('--stills')+1].split(',').map(Number):null;
const fps=+(a.find(x=>/^\d+$/.test(x))||30);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.join(__dirname,ep+'.html'));await p.waitForFunction(()=>window.READY,null,{timeout:60000});
await p.evaluate(async()=>{await Promise.all(['900 100px "Noto Serif KR"','700 48px "Noto Serif KR"','500 46px "Noto Sans KR"','700 46px "Noto Sans KR"'].map(f=>document.fonts.load(f,'가나다HIDDEN')));});
if(st){for(const t of st){await p.evaluate(t=>render(t),t);await p.screenshot({path:path.join(__dirname,'stills',`${ep}_${String(t).replace('.','_')}.png`)});}await b.close();return;}
const T=await p.evaluate(()=>EP.T);const n=Math.round(T*fps);const out=path.join(__dirname,ep+'.mp4');
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(fps),'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-preset','medium','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<n;i++){await p.evaluate(t=>render(t),i/fps);const buf=await p.screenshot({type:'jpeg',quality:94});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(i%300===0)console.log('frame',i,'/',n);}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('done',out);})();
