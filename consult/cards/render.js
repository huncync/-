// node render.js → out/card_s.jpg card_a.jpg card_b.jpg card_price.jpg
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});fs.mkdirSync(path.join(__dirname,'out'),{recursive:true});
for(const c of ['s','a','b','c','price']){await p.goto('file://'+path.join(__dirname,'cards.html')+'?c='+c);await p.waitForFunction(()=>window.READY);
const over=await p.evaluate(()=>{const ft=document.querySelector('.ft').getBoundingClientRect();const els=[...document.querySelectorAll('.blk,.lad,.ladn,.row')];return els.filter(e=>e.getBoundingClientRect().bottom>ft.top-6).length;});
if(over)console.log('겹침',c,over);await p.screenshot({path:path.join(__dirname,'out','card_'+c+'.jpg'),type:'jpeg',quality:92});}
await b.close();})();
