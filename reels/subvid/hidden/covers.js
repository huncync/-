// node covers.js → out/h01_cover.jpg … h06_cover.jpg, out/h01_story.jpg, out/series_grid.jpg
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});fs.mkdirSync(path.join(__dirname,'out'),{recursive:true});
const shot=async(qs,f)=>{await p.goto('file://'+path.join(__dirname,'cover.html')+qs);await p.waitForFunction(()=>window.READY,null,{timeout:60000});await p.screenshot({path:path.join(__dirname,'out',f),type:'jpeg',quality:92});};
for(let n=1;n<=6;n++)await shot(`?n=${n}`,`h0${n}_cover.jpg`);
await shot('?n=1&story=1','h01_story.jpg');await b.close();})();
