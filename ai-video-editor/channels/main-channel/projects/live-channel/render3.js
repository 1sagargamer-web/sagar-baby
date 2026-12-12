const { chromium } = require('playwright'); const path=require('path');
(async()=>{const b=await chromium.launch();
for (const [f,w,h,o] of [['v3/profile.html',800,800,'live-profile-v3'],['v3/banner.html',2560,1440,'live-banner-v3']]){
 const p=await b.newPage({viewport:{width:w,height:h}}); await p.goto('file://'+path.resolve(f)); await p.waitForTimeout(500);
 await p.screenshot({path:'../../Export/'+o+'.png'}); }
await b.close();})();
