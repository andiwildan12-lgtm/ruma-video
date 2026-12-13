"""Iklan Tambal Gigi Ruma storytelling (Rancangan V4, ACC Dwi 4 Des 2026). Diadaptasi dari build-v6.py iklan cabut.
Warna per klip disamakan (white balance gray-world 40% + gamma ke terang median), kecuali klip sinar biru.
Pakai: python3 build.py <folder klip> <out.mp4>"""
import subprocess, numpy as np, cv2, sys, json
D, OUT = sys.argv[1], sys.argv[2]
W, H, FPS, HF = 1080, 1920, 30, 4
def blur_ell(f,cx,cy,rx,ry):
    m=np.zeros(f.shape[:2],np.float32); cv2.ellipse(m,(int(cx),int(cy)),(int(rx),int(ry)),0,0,360,1.0,-1)
    m=cv2.GaussianBlur(m,(0,0),18)[...,None]; b=cv2.GaussianBlur(f,(0,0),40); return (f*(1-m)+b*m).astype(np.uint8)
def blur_box(f,x0,y0,x1,y1):
    m=np.zeros(f.shape[:2],np.float32); m[y0:y1,x0:x1]=1; m=cv2.GaussianBlur(m,(0,0),10)[...,None]
    b=cv2.GaussianBlur(f,(0,0),30); return (f*(1-m)+b*m).astype(np.uint8)
def lut(g): return np.array([((i/255.0)**(1/g))*255 for i in range(256)],np.uint8)
def zoom(f,s,cx=540,cy=960):
    if abs(s-1)<1e-4: return f
    return cv2.warpAffine(f,cv2.getRotationMatrix2D((cx,cy),0,s),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def kf(K,t):
    ts=[k[0] for k in K]; return [np.interp(t,ts,[k[j] for k in K]) for j in range(1,5)]
LUTS={}
def mklut(c):
    p=subprocess.run(['ffmpeg','-nostdin','-v','error','-ss','1','-i',f'{D}/{c}.mp4','-frames:v','1','-vf','scale=270:480','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    f=np.frombuffer(p,np.uint8).reshape(480,270,3).astype(np.float32)/255
    m=f.reshape(-1,3).mean(0); g=m.mean(); wb=1+0.4*(g/m-1) if c!='c9881' else np.ones(3)
    y=np.median(f.mean(2)); gam=np.clip(np.log(0.56)/np.log(max(y,1e-3)),0.8,1.25)
    x=np.arange(256)/255.0
    return [np.clip(255*np.clip(x*wb[i],0,1)**gam,0,255).astype(np.uint8) for i in range(3)]
def proc(c,f,t):
    if c not in LUTS: LUTS[c]=mklut(c)
    L=LUTS[c]; return np.dstack([cv2.LUT(f[...,i],L[i]) for i in range(3)])
def reader(clip,t0,n):
    pre=0
    if t0<0: pre=round(-t0*FPS); t0=0
    p=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-ss',f'{t0:.3f}','-i',f'{D}/{clip}.mp4','-vf',f'fps={FPS},scale={W}:{H}',
                        '-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    last=None; k=0
    while k<n:
        b=p.stdout.read(W*H*3)
        if len(b)==W*H*3: last=np.frombuffer(b,np.uint8).reshape(H,W,3)
        elif last is None: break
        for _ in range(pre+1 if k==0 else 1):
            if k<n: yield last; k+=1
    p.kill()
# (klip, t0, durasi, zoom awal, zoom akhir, pusat zoom)
SEG=[('c9827',2.00,4.95,1.00,1.08,(540,800)),  # hook: pasien bercermin
     ('akhir',0,8.10,1,1,None),                # ilustrasi potongan gigi (lapisan)
     ('c9821',1.00,3.00,1.00,1.05,None),       # periksa
     ('c9822',0.50,3.55,1.00,1.05,(540,800)),
     ('c9820',0.30,2.60,1.00,1.05,None),       # harga: baki alat
     ('c9819',0.50,2.50,1.00,1.05,None),
     ('c9825',4.00,2.30,1.00,1.05,(540,900)),  # dokter gigi
     ('c9881',3.00,1.30,1.00,1.05,None),       # sinar biru
     ('c9886',1.00,0.90,1.00,1.03,None),
     ('c9892',3.00,4.00,1.00,1.05,(540,700)),  # garansi: lihat hasil
     ('c9836',0.50,3.50,1.00,1.05,None),       # konsultasi dulu
     ('c9821',8.00,4.20,1.00,1.05,(540,800)),
     ('c9823',12.00,5.00,1.00,1.05,None),      # ajakan
     ('c9886',2.00,3.40,1.00,1.04,None),
     ('c9825',8.30,6.00,1.00,1.04,(540,900)),
     ('akhir',0,4.0,1,1,None)]
MINT=np.full((H,W,3),(246,248,232),np.uint8)
def seg_frames(s):
    clip,t0,dur,z0,z1,zc=s; n=round(dur*FPS); tot=n+2*HF
    if clip=='akhir':
        for i in range(tot): yield MINT
        return
    for i,f in enumerate(reader(clip,t0-HF/FPS,tot)):
        t=t0+(i-HF)/FPS; f=proc(clip,f.copy(),t)
        prog=min(1,max(0,(i-HF)/max(1,n-1))); cx,cy=zc if zc else (540,960)
        yield zoom(f,z0+(z1-z0)*prog,cx,cy)
enc=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
                      '-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',OUT],stdin=subprocess.PIPE)
keep=None; written=0; bounds=[]
for s in SEG:
    n=round(s[2]*FPS); buf=[]
    for idx,f in enumerate(seg_frames(s)):
        if idx<2*HF:
            buf.append(f)
            if idx==2*HF-1:
                if keep is None:
                    for x in buf[HF:]: enc.stdin.write(x.tobytes()); written+=1
                else:
                    bounds.append(written+HF)
                    for k in range(2*HF):
                        a=(k+0.5)/(2*HF); enc.stdin.write(((1-a)*keep[k]+a*buf[k]).astype(np.uint8).tobytes()); written+=1
                buf=[]
            continue
        if idx<n: enc.stdin.write(f.tobytes()); written+=1
        else: buf.append(f)
    keep=buf
for x in keep[:HF]: enc.stdin.write(x.tobytes()); written+=1
enc.stdin.close(); enc.wait()
json.dump({'frames':written,'batas':[round(b/FPS,3) for b in bounds]},open(OUT.replace('.mp4','.json'),'w'))
print('frames',written,written/FPS,[round(b/FPS,2) for b in bounds])
