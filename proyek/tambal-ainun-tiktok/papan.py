import json,subprocess,urllib.parse
from PIL import Image,ImageDraw,ImageFilter,ImageFont
# blur halus wajah pasien di shot lebar (kiri bawah)
def blur(n,box):
    im=Image.open(f'kerja/{n}.png').convert('RGB'); b=im.filter(ImageFilter.GaussianBlur(26))
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).ellipse(box,fill=255); m=m.filter(ImageFilter.GaussianBlur(20))
    im.paste(b,(0,0),m); im.save(f'kerja/{n}-b.png')
blur('why',(-60,1590,330,1860)); blur('why2',(-60,1590,330,1860)); blur('luas',(-60,1620,330,1890))
Image.open('kerja/cu2.png').crop((420,300,1080,1473)).resize((1080,1920),Image.LANCZOS).save('kerja/cu2-c.png')
P=[ # (nama, label waktu, frame, isi)
 ('p1','0,0 dtk','cu2-c',dict(h=['Gigi yang ini','nggak berani saya tambal'],s='Kalau yang <b>ini</b>')),
 ('p2','1,2 dtk','why-b',dict(h=['Gigi yang ini','nggak berani saya tambal'],s='saya <b>nggak berani</b>')),
 ('p3','3–10 dtk','why2-b',dict(k='Yang ini: perawatan saluran akar',g='dalam',s='kalau ditambal, <b>bengkak</b>')),
 ('p4','10–17 dtk','luas-b',dict(k='Yang ini luas, tapi belum terlalu dalam',g='luas',s='belum terlalu <b>dalam</b>')),
 ('p5','17–19 dtk','bersih',dict(k='Dibersihkan dulu, baru ditambal',g='tambal',s='baru saya <b>tambal</b>')),
 ('p6','19–23 dtk','tangan',dict(k='Kalau sakit, angkat tangan kiri',no='✓',s='angkat <b>tangan kiri</b>')),
 ('p7','23–29 dtk','kerja1',dict(h=['Gigi berlubang?','Periksa dulu.'])),
]
js=["const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});"]
for n,_,f,q in P:
    h=urllib.parse.quote(json.dumps(dict(q,bg=f'kerja/{f}.png')))
    js.append(f"await p.goto('file://'+process.cwd()+'/kartu.html?{n}#{h}');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({{path:'kerja/{n}.png'}});")
js.append("await p.goto('file://'+process.cwd()+'/.claude-x').catch(()=>{});await b.close()})()")
open('kerja/s.js','w').write(''.join(js[:-1])+"await b.close()})()"); subprocess.run(['node','kerja/s.js'],check=True)
# penutup standar
pn='file://'+__import__('os').path.abspath('../../.claude/skills/ruma-dental-video/assets/penutup/penutup.html')+'?pesan='+urllib.parse.quote('Gigi berlubang?|Periksa dulu, ya.')+'&ig='+urllib.parse.quote('@rumadentalmks')
open('kerja/e.js','w').write("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto("+json.dumps(pn)+");await p.waitForTimeout(4200);await p.screenshot({path:'kerja/p8.png'});await b.close()})()")
subprocess.run(['node','kerja/e.js'],check=True)
W,H=405,720; c=Image.new('RGB',(4*(W+16)+16,2*(H+56)+16),'#E8F8F6'); d=ImageDraw.Draw(c)
ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
for i,(n,t) in enumerate([(p[0],p[1]) for p in P]+[('p8','29–33 dtk · penutup')]):
    x=16+(i%4)*(W+16); y=16+(i//4)*(H+56); c.paste(Image.open(f'kerja/{n}.png').convert('RGB').resize((W,H)),(x,y+40)); d.text((x,y+4),f'{i+1}. {t}',fill='#354B49',font=ft)
c.save('kerja/papan-gambar-V1.jpg',quality=90)
