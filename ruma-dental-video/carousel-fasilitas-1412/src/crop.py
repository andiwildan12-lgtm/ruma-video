import sys
from PIL import Image, ImageOps, ImageDraw
src='/tmp/claude-0/-home-user/8258c26a-6e88-5bd2-8913-a3c4f83b40f7/scratchpad/fasilitas/drive/jpg/IMG_%s.jpg'
out='/tmp/claude-0/-home-user/8258c26a-6e88-5bd2-8913-a3c4f83b40f7/scratchpad/fasilitas/aset/'
import os; os.makedirs(out,exist_ok=True)
# name: (id, x0,y0,x1,y1 fractions, max long side)
C={
 'cover':('0826',0.08,0.04,1.0,0.86,1500),
 'front-office':('0970',0.0,0.2,1.0,0.74,1600),
 'tunggu-sofa':('0815',0.18,0.0,1.0,1.0,1400),
 'tunggu-ruang':('0830',0.0,0.0,1.0,1.0,1200),
 'rawat':('0883',0.0,0.0,1.0,1.0,1500),
 'sofa-pendamping':('0881',0.0,0.05,1.0,0.95,1000),
 'alat-instrumen':('0885',0.52,0.36,0.92,0.62,1100),
 'alat-baki':('0892',0.24,0.75,0.68,1.0,1100),
 'alat-lampu':('0883',0.12,0.0,0.6,0.25,1000),
 'tim':('0974',0.0,0.0,1.0,1.0,1500),
 'penutup':('0848',0.0,0.0,1.0,1.0,1200),
}
sel=sys.argv[1:] or list(C)
for n in sel:
  i,x0,y0,x1,y1,m=C[n]
  im=ImageOps.exif_transpose(Image.open(src%i)).convert('RGB')
  W,H=im.size
  c=im.crop((int(x0*W),int(y0*H),int(x1*W),int(y1*H)))
  c.thumbnail((m,m),Image.LANCZOS)
  c.save(out+n+'.jpg',quality=86)
  print(n,c.size)
