"""Sakit gigi sebulan, drg. Ainun (Rancangan V2, ACC Dwi 30 Nov 2026). Base video 1080x1920/30 fps:
crossfade 8 frame di semua potongan, punch-in 1,08 antar-kalimat, zoom pelan, blur wajah pasien (organik).
Diadaptasi dari produksi-video-klinik/scripts/konsultasi-dokter/build_k10.py. Pakai: python3 build.py <folder klip> <out.mp4>"""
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
# wajah pasien (organik -> blur): titik kunci (t sumber, cx, cy, rx, ry)
KF={'c48':[(2,935,900,135,155),(5,960,950,135,155),(8,955,960,135,155),(51.5,965,1000,135,155)],
    'c24':[(0,645,1205,105,105),(3,670,1195,105,105),(7,670,1195,105,105)],
    'c42':[(0,975,1390,165,160),(4,960,1400,165,160)],
    'c58':[(0,70,1590,150,180)],
    'c30':[(4,1035,1560,115,140),(6.5,1035,1560,115,140)],
    'c56':[(0,215,1560,160,150)]}
L125,L140=lut(1.25),lut(1.4)
def proc(c,f,t):
    if c in KF: f=blur_ell(f,*kf(KF[c],t))
    if c=='c58': f=blur_box(f,0,1170,240,1370)      # cermin yang dipegang pasien
    if c=='c12': f=cv2.LUT(f,L125)
    if c=='c54': f=cv2.LUT(f,L140)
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
SEG=[('c12',0.30,2.95,1.00,1.05,None),          # hook: close-up scaling
     ('c48',2.20,0.68,1.00,1.03,(560,1000)),    # 1/4 "Kenapa giginya?"
     ('c48',4.55,4.65,1.08,1.11,(560,1000)),    # "Berlubang… Kiri bawah."
     ('c48',51.30,1.45,1.00,1.03,(560,1000)),   # "Baru pertama kali ini."
     ('c24',0.00,3.60,1.00,1.03,None),          # 2/4 berdarah?
     ('c24',3.60,3.50,1.08,1.10,(300,1050)),
     ('c42',0.65,3.45,1.00,1.04,(560,1100)),    # "ditambal sementara?"
     ('c58',12.90,4.80,1.00,1.04,(540,1000)),   # 3/4 penjelasan
     ('c58',25.75,5.95,1.08,1.11,(540,1000)),
     ('c58',35.40,3.45,1.00,1.04,(540,1000)),
     ('c59',0.65,2.35,1.00,1.04,None),          # scaling
     ('c30',4.35,1.95,1.00,1.04,None),
     ('c54',0.50,2.20,1.00,1.06,None),
     ('c56',0.50,1.60,1.00,1.04,None),
     ('c55',0.00,10.95,1.00,1.05,(560,1000)),   # 4/4 pesan dokter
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
