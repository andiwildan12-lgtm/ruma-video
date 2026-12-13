const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/thumb.html?img=bg.jpg&l1='+encodeURIComponent('Lubang kecil di gigi,')+'&l2='+encodeURIComponent('dibiarkan saja?')+'&pos='+encodeURIComponent('50% 30%'));
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);await p.screenshot({path:'../../output/thumbnail-iklan-tambal-gigi-ruma-v4.jpg',type:'jpeg',quality:90});await b.close();})();
