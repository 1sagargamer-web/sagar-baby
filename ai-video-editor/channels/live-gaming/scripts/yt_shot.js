const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1280,height:800}});
 try{ const r=await p.goto(process.argv[2],{timeout:30000,waitUntil:'domcontentloaded'}); console.log('status',r&&r.status()); await p.waitForTimeout(4000);
 await p.screenshot({path:process.argv[3]}); console.log(await p.title()); }catch(e){console.log('ERR',e.message.slice(0,200))}
 await b.close();})();
