// Render lapisan teks ov.html -> PNG per frame (dari proyek sakit-sebulan-ainun). Pakai: node shot.js <folder keluaran> <jumlah frame> <port>
const {chromium}=require('playwright');const fs=require('fs');
const OUT=require('path').resolve(process.argv[2]);const N=+process.argv[3];const PORT=process.argv[4]||8781;const PAGE=process.argv[5]||"ov.html";
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto(`http://localhost:${PORT}/${PAGE}`);await p.evaluate(()=>document.fonts.ready);
let prev=null,prevf=null,shots=0;
for(let i=0;i<N;i++){const t=i/30;const key=await p.evaluate(t=>{window.go(t);return document.getElementById('r').innerHTML},t);
 const f=`${OUT}/${String(i).padStart(4,'0')}.png`;
 if(key===prev){fs.symlinkSync(prevf,f);continue;}
 await p.screenshot({path:f,omitBackground:true});prev=key;prevf=f;shots++;}
console.log('shots',shots);await b.close();})();
