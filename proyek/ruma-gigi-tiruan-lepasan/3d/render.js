// node render.js all | p t1 t2 ...   (server lokal di PORT, default 8771)
const {chromium}=require('playwright');const fs=require('fs');
const [mode,...rest]=process.argv.slice(2);const PORT=process.env.PORT||8771;const J=process.env.JENIS||'akrilik';
// waktu video (mengikuti narasi Ricky, mulai 0,3 dtk) -> waktu animasi asli
const MAP=require('./timing-'+J+'.json');const TOTAL=MAP[0][MAP[0].length-1];
const warp=t=>{const [A,B]=MAP;let i=0;while(i<A.length-2&&t>=A[i+1])i++;return B[i]+(t-A[i])*(B[i+1]-B[i])/(A[i+1]-A[i]);};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
 p.on('pageerror',e=>console.log('E:',e.message));p.on('console',m=>{if(m.type()==='error')console.log('C:',m.text())});
 await p.goto(`http://localhost:${PORT}/scene.html?jenis=${process.env.JENIS||'kerangka'}`);await p.waitForFunction('window.ready===true',null,{timeout:120000});
 const out=(mode==='all'?'frames':'probe')+(process.env.JENIS?'-'+process.env.JENIS:'');fs.mkdirSync(out,{recursive:true});const t0=Date.now();
 const list=mode==='all'?[...Array(Math.round(TOTAL*30)).keys()].map(i=>[i/30,`${out}/${String(i).padStart(4,'0')}.jpg`]):rest.map(t=>[+t,`${out}/t${t}.jpg`]);
 for(const [t,f] of list){await p.evaluate(t=>window.render(t),warp(t));await p.screenshot({path:f,type:'jpeg',quality:92});
   if(mode==='all'&&Math.round(t*30)%150===0)console.log(Math.round(t*30),((Date.now()-t0)/1000).toFixed(0)+'s');}
 console.log('done',((Date.now()-t0)/1000).toFixed(1));await b.close();})();
