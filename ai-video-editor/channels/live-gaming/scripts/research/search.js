const { chromium } = require('playwright'); const fs=require('fs');
const qs=process.argv.slice(2);
function walk(o,out){ if(!o||typeof o!=='object')return; if(o.videoRenderer)out.push(o.videoRenderer); for(const k in o)walk(o[k],out);}
(async()=>{
 const b=await chromium.launch(); const res=[];
 for(const q of qs){ const p=await b.newPage({viewport:{width:1280,height:900}});
  try{
   await p.goto('https://www.youtube.com/results?search_query='+encodeURIComponent(q)+'&sp=EgIIAw%253D%253D',{timeout:40000,waitUntil:'domcontentloaded'});
   await p.waitForTimeout(3500);
   const d=await p.evaluate(()=>window.ytInitialData); const v=[]; walk(d,v);
   for(const x of v.slice(0,12)){ res.push({q,id:x.videoId,title:(x.title.runs||[]).map(r=>r.text).join(''),views:(x.viewCountText||{}).simpleText,age:(x.publishedTimeText||{}).simpleText,len:(x.lengthText||{}).simpleText,ch:(x.ownerText?.runs||[{}])[0].text,churl:x.ownerText?.runs?.[0]?.navigationEndpoint?.commandMetadata?.webCommandMetadata?.url});}
  }catch(e){console.log('ERR',q,e.message.slice(0,80))}
  await p.close();}
 fs.writeFileSync('/tmp/claude-0/s/875739019273/scratchpad/rep/search.json',JSON.stringify(res,null,1));
 console.log(res.length); await b.close();})();
