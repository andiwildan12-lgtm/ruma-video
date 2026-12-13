"""Iklan Gigi Palsu Ruma "Satu gigi hilang, dijelaskan dulu" (Rancangan V4, ACC Dwi 3 Des 2026). Diadaptasi dari build-v3.py iklan behel.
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
    if c=='konsulb': f=cv2.addWeighted(cv2.GaussianBlur(f,(0,0),28),0.85,np.full_like(f,255),0.15,0)  # latar kartu: buram + sedikit terang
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
SEG=[('c0139',5.00,4.30,1.00,1.07,(540,900)),   # hook: dokter dengan model gigi
     ('rt9673',3.00,1.70,1.00,1.05,(540,1100)), # V4: ruang tunggu (toples camilan, pasien membaca)
     ('rt9666',2.20,1.50,1.00,1.04,(540,1000)),
     ('rt9668',0.50,1.50,1.00,1.04,(540,1000)), # staf mengobrol dengan pasien
     ('rt9668',9.00,1.50,1.00,1.04,(540,1000)), # pasien membaca
     ('fas9709',1.00,1.00,1.00,1.04,None),      # fasilitas
     ('fas9779',0.80,0.95,1.00,1.04,None),
     ('fas9777',0.40,0.95,1.00,1.04,None),
     ('c0094',3.00,2.30,1.00,1.04,None),        # "Begini alurnya" (penyambutan Ruma, sesi behel)
     ('c0094',14.60,1.00,1.04,1.00,None),       # 1/4 disambut admin
     ('c0095',3.80,2.10,1.00,1.04,(560,1100)),
     ('c0130',2.00,1.60,1.00,1.04,(540,900)),   # 2/4 diperiksa
     ('c0132',3.00,1.50,1.00,1.04,(540,900)),
     ('c0135',2.00,2.90,1.00,1.04,(540,600)),   # 3/4 kamera mulut
     ('konsul',0.50,3.80,1.00,1.04,(540,800)),  # 4/4 dijelaskan
     ('rt9650',0.00,3.30,1.00,1.05,(540,800)),  # V4: ajakan sebelum kartu jenis, admin menyambut
     ('rt9667',10.00,3.90,1.00,1.04,(540,1000)),# staf menemani pasien di ruang tunggu
     ('konsulb',4.50,18.00,1.00,1.06,(540,900)),# latar buram kartu jenis
     ('konsul',5.00,7.00,1.00,1.05,(540,800)),  # ajakan tengah
     ('c0103',0.50,3.50,1.00,1.04,(560,1100)),  # "Belum siap?" meja admin Ruma
     ('c0129',2.00,3.40,1.00,1.04,(540,900)),   # reservasi
     ('c0137',3.40,3.30,1.00,1.04,(540,800)),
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
