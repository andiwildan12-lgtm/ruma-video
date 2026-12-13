const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1640,height:1000}});
await p.goto('file://'+process.cwd()+'/papan-v2.html');await p.waitForTimeout(800);await p.screenshot({path:'../papan-gambar-V2.jpg',fullPage:true,quality:85,type:'jpeg'});await b.close();})();
