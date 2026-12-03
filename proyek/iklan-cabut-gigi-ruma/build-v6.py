"""Iklan Cabut Gigi Ruma "Pertama kali mau cabut gigi?" (Rancangan V6, ACC Dwi 3 Des 2026). Diadaptasi dari build-v5.py iklan gigi palsu.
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
KF={}
def proc(c,f,t):
    return f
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
SEG=[('c0151',8.00,3.00,1.00,1.05,(540,700)),   # V6: hook layar TV kamera mulut
     ('c0151',12.00,2.20,1.00,1.15,(320,380)),  # V6: zoom pelan ke layar TV
     ('c0154',0.00,2.00,1.00,1.04,None),        # datang (spanduk harga belum tampil)
     ('c0158',0.20,3.40,1.00,1.06,None),        # V4: 3010 dibuang, ruang tunggu lebih panjang
     ('c0160',0.50,1.60,1.00,1.06,(540,1100)),  # camilan "It's free"
     ('c0142',0.50,1.40,1.00,1.05,(540,800)),   # dicek
     ('c0143b',2.00,1.50,1.00,1.05,(540,800)),
     ('c0146',0.30,1.50,1.00,1.05,(540,700)),
     ('c0152',1.00,2.10,1.00,1.05,(540,600)),   # kamera mulut
     ('c0151',5.00,2.20,1.00,1.05,(540,500)),
     ('c0153',0.50,3.50,1.00,1.05,(540,800)),   # dijelaskan
     ('c0152',5.00,3.40,1.00,1.05,(540,700)),
     ('c0148',0.00,1.80,1.00,1.04,(540,700)),   # V4: ajakan tengah
     ('c0146',4.00,4.90,1.00,1.05,(540,700)),
     ('c0141',1.00,2.00,1.00,1.05,(540,900)),   # belum siap?
     ('c0149',2.00,3.00,1.00,1.04,(540,700)),
     ('c0149',5.00,5.20,1.00,1.05,(540,700)),   # kartu reservasi
     ('c0142',1.95,2.00,1.00,1.04,(540,800)),   # V4: alamat dibacakan
     ('c0143b',8.40,2.50,1.00,1.04,(540,800)),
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
