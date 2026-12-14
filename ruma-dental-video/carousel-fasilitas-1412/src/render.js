const {chromium}=require('playwright');const fs=require('fs');
const D='/tmp/claude-0/-home-user/8258c26a-6e88-5bd2-8913-a3c4f83b40f7/scratchpad/fasilitas/';
const M={a45bb6820f1ce4dbc1e85676b9cb8cd3:'cover.jpg','4a50b8379e3a85526e6b35d863bfbc28':'front-office.jpg','61a6dc9632c976ace46da10fec1e8b4e':'tunggu-sofa.jpg','6e25a1337bfd957bcd2dc35960989ebf':'tunggu-ruang.jpg',acff76c4f5615b85132e22a7b350fe55:'rawat.jpg','845144e4daac27e0dc1b7019a00b7c33':'sofa-pendamping.jpg',f566a16ccae326d0e391b5e293fe3a96:'alat-instrumen.jpg','702b06f0219cb54a2514b0b585c532b4':'alat-baki.jpg','95dd2dfc05ea4b877e76775ba8ffa7f0':'alat-lampu.jpg','542436d29b2c6944e63ef346feaa92f4':'tim.jpg','00de42bdb115dce80b692120080aea9b':'penutup.jpg','6efbeee917fb2986d90b385056571941':'logo.png',f42a570e8f298f6a15f0e6e201a773db:'atap.svg'};
const files=[['Main','01-cover'],['Slide-2','02-front-office'],['Slide-3','03-ruang-tunggu'],['Slide-4','04-ruang-perawatan'],['Slide-5','05-peralatan'],['Slide-6','06-tim'],['Slide-7','07-penutup']];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const [f,o] of files){
let s=fs.readFileSync(D+'kanvas/project/'+f+'.dc.html','utf8');
s=s.replace(/<script src="\.\/support\.js"><\/script>/,'').replace(/<\/?x-dc>/g,'').replace(/<\/?helmet>/g,'').replace(/<script type="text\/x-dc"[\s\S]*?<\/script>/,'')
 .replace(/\/_blob\/([0-9a-f]{32})/g,(m,id)=>'file://'+D+'aset/'+M[id]);
const tmp=D+'kode/'+o+'.html';fs.writeFileSync(tmp,s);
await p.goto('file://'+tmp);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
const r=await p.evaluate(()=>{const root=document.querySelector('body > div');const R=root.getBoundingClientRect();const t=[];
root.querySelectorAll('h1,h2,p,span').forEach(e=>{const q=e.getBoundingClientRect();t.push(e.tagName+':'+(e.textContent||'').slice(0,18)+' x'+Math.round(q.left)+'-'+Math.round(q.right)+' y'+Math.round(q.top)+'-'+Math.round(q.bottom))});
return {font:document.fonts.check('800 20px Montserrat'),t}});
console.log(o,r.font);r.t.forEach(x=>console.log('  ',x));
await p.screenshot({path:D+'hasil/'+o+'.png',clip:{x:0,y:0,width:1080,height:1350}});}
await b.close();})();
