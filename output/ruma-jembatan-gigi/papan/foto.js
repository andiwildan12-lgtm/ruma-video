const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(let s=1;s<=6;s++){await p.goto('file://'+__dirname+'/adegan.html?s='+s);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:__dirname+`/adegan-${s}.png`});}
await b.close()})();
