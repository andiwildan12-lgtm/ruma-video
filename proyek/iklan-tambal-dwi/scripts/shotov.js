const {chromium}=require('playwright');const fs=require('fs');
const OUT=process.argv[2];const N=1169;const PEN=34.967;const B='file://'+process.argv[3]+'/';
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto(B+'ov.html');await p.evaluate(()=>document.fonts.ready);
let prev=null,prevf=null,shots=0,pen=false;
for(let i=0;i<N;i++){const t=i/30;const f=`${OUT}/${String(i).padStart(4,'0')}.png`;let key;
 if(t>=PEN){if(!pen){await p.goto(B+'pen/penutup.html?pesan=Tambal%20gigi|mulai%20Rp250.000&ig=@rumadentalmks&t=0');await p.evaluate(()=>document.fonts.ready);pen=true;prev=null;}
  key=await p.evaluate(t=>{window.go(t);return document.body.innerHTML},t-PEN);}
 else key=await p.evaluate(t=>{window.go(t);return document.getElementById('r').innerHTML},t);
 if(key===prev){fs.symlinkSync(prevf,f);continue;}
 await p.screenshot({path:f,omitBackground:!pen});prev=key;prevf=f;shots++;}
console.log('shots',shots);await b.close();})();
