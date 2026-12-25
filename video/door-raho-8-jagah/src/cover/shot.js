const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const n of ['zameen','door']){await p.goto('file://'+process.cwd()+'/'+n+'.html');await p.waitForTimeout(500);await p.screenshot({path:n+'_cover.jpg',type:'jpeg',quality:92});}
await b.close()})();
