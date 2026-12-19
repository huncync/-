// node render.js [fps] [out.mp4] [--stills 0,5,10] [--voice] — v01.html을 프레임마다 그려 mp4로
// --voice: warp.json(목소리 길이에 맞춘 시간표)대로 그리고 narration.wav를 얹어요 (python3 voice/build_warp.py 먼저)
const {chromium}=require('playwright');const {spawn}=require('child_process');const path=require('path');
const args=process.argv.slice(2);const stills=args.includes('--stills')?args[args.indexOf('--stills')+1].split(',').map(Number):null;
const fps=+(args.find(a=>/^\d+$/.test(a))||30);const out=args.find(a=>a.endsWith('.mp4'))||path.join(__dirname,'V01.mp4');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.join(__dirname,'v01.html'));await p.waitForFunction(()=>window.READY);
await p.evaluate(async()=>{await Promise.all(['900 104px "Noto Serif KR"','700 64px "Noto Serif KR"','500 50px "Noto Sans KR"','700 50px "Noto Sans KR"','900 92px "Noto Sans KR"'].map(f=>document.fonts.load(f,'가나다')));await document.fonts.ready;});
if(stills){for(const t of stills){await p.evaluate(t=>render(t),t);await p.screenshot({path:path.join(__dirname,`still_${String(t).replace('.','_')}.png`)});}await b.close();return;}
const V=args.includes('--voice');const W=V?JSON.parse(require('fs').readFileSync(path.join(__dirname,'warp.json'))):null;
const amap=tv=>{for(const [v0,v1,a0,a1] of W.P){if(tv<=v1)return v1>v0?a0+(a1-a0)*Math.min(1,Math.max(0,(tv-v0)/(v1-v0))):a0;}return W.P[W.P.length-1][3];};
const T=V?W.TV:await p.evaluate(()=>T);const n=Math.round(T*fps);
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(fps),'-i','-',...(V?['-i',path.join(__dirname,'narration.wav'),'-af','apad','-c:a','aac','-b:a','192k','-t',String(T)]:[]),'-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-preset','medium','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<n;i++){await p.evaluate(([a,tv,TV])=>render(a,tv,TV),V?[amap(i/fps),i/fps,T]:[i/fps,i/fps,T]);const buf=await p.screenshot({type:'jpeg',quality:93});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(i%150===0)console.log('frame',i,'/',n);}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('done',out);})();
