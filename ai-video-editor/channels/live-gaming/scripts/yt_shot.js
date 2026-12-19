const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1280,height:900}});
 const bad=new Set(); p.on('requestfailed',r=>bad.add(new URL(r.url()).host));
 await p.goto(process.argv[2],{timeout:40000,waitUntil:'domcontentloaded'});
 await p.waitForTimeout(3000);
 for(let i=0;i<3;i++){await p.mouse.wheel(0,500);await p.waitForTimeout(1500);} 
 await p.evaluate(()=>window.scrollTo(0,0)); await p.waitForTimeout(3000);
 await p.screenshot({path:process.argv[3]});
 console.log([...bad].join(','));
 console.log(await p.evaluate(()=>[...document.images].slice(0,6).map(i=>i.src.slice(0,80)+' '+i.naturalWidth).join('\n')));
 await b.close();})();
