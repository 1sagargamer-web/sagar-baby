const { chromium } = require('playwright'); const path=require('path');
(async()=>{const b=await chromium.launch();
for (const [h,o] of [['','live-banner-photo-v4'],['#dbg','live-banner-photo-v4-safe']]){
 const p=await b.newPage({viewport:{width:2560,height:1440}}); await p.goto('file://'+path.resolve('banner-v4.html')+h); await p.waitForTimeout(700);
 await p.screenshot({path:'../../Export/'+o+'.png'});}
await b.close();})();
