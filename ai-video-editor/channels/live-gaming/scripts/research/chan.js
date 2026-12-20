const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{
 const urls=JSON.parse(fs.readFileSync('chans.json')); const b=await chromium.launch(); const res={};
 const work=async(u)=>{ const p=await b.newPage({viewport:{width:1280,height:900}});
  try{ await p.goto('https://www.youtube.com'+u+'/videos',{timeout:40000,waitUntil:'domcontentloaded'}); await p.waitForTimeout(3500);
   res[u]=(await p.innerText('body')).slice(0,4000);
  }catch(e){res[u]='ERR'}
  await p.close();};
 for(let i=0;i<urls.length;i+=4){ await Promise.all(urls.slice(i,i+4).map(work)); }
 fs.writeFileSync('chan_raw.json',JSON.stringify(res)); await b.close();})();
