// node shot.js  (jalankan server dulu di folder template ini: python3 -m http.server 8766; keluaran di folder kerja)
// Foto varian disalin dari Drive ke folder ini dulu (SKILL.md §3); bila belum ada, tampil placeholder [FOTO ...].
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const k of ['B','C','M'])for(const f of ['feed','story']){const p=await b.newPage({viewport:{width:1080,height:f=='story'?1920:1350}});
await p.goto('http://localhost:8766/gfx.html');await p.evaluate(()=>document.fonts.ready);await p.evaluate(([k,f])=>window.go(k,f),[k,f]);await p.waitForTimeout(500);
await p.screenshot({path:`out_${k}_${f}.png`});await p.close();}
await b.close();})();
