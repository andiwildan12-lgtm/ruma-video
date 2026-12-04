"""Iklan gigi palsu MOFU-BOFU V2 "Harga gigi palsu memang beda-beda" (turunan build_bh.py iklan behel). Asal: (Ruma, 4 Des 2026). Base video 1080x1920 dari klip iPhone 4K potret:
crop per klip, zoom pelan / punch-in, crossfade 8 frame, kartu penawaran di atas ruang tunggu blur, ruang penutup mint.
Iklan: wajah pasien tidak diblur. Pemakaian: build_gp.py <dir_klip> <out.mp4>"""
import subprocess, numpy as np, cv2, sys, json
D, OUT = sys.argv[1], sys.argv[2]
W, H, FPS, HF = 1080, 1920, 30, 4
def zoom(f,s,cx=540,cy=960):
    if abs(s-1)<1e-4: return f
    return cv2.warpAffine(f,cv2.getRotationMatrix2D((cx,cy),0,s),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def reader(clip,t0,n,crop,vf_extra=''):
    pre=0
    if t0<0: pre=round(-t0*FPS); t0=0
    c=f'crop={crop[0]}:{crop[1]}:{crop[2]}:{crop[3]},' if crop else ''
    p=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-ss',f'{t0:.3f}','-i',f'{D}/{clip}.MOV','-vf',
        f'{c}fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}{vf_extra}','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    last=None; k=0
    while k<n:
        b=p.stdout.read(W*H*3)
        if len(b)==W*H*3: last=np.frombuffer(b,np.uint8).reshape(H,W,3)
        elif last is None: raise SystemExit(f'gagal baca {clip}')
        for _ in range(pre+1 if k==0 else 1):
            if k<n: yield last; k+=1
    p.kill()
BR=',eq=brightness=0.04:gamma=1.12'
# (klip, mulai, durasi, zoom0, zoom1, crop(w,h,x,y) di 2160x3840, pusat zoom, filter)
SEG=[('IMG_0139',0.3,2.50,1.00,1.05,(1200,2133,0,300),(540,900),''),
     ('IMG_0139',3.0,3.50,1.00,1.05,(900,1600,0,1250),(540,1000),''),
     ('IMG_0129',2.0,2.40,1.00,1.04,None,(540,800),''),
     ('IMG_0132',3.0,2.00,1.02,1.06,None,(540,800),''),
     ('IMG_0133',1.0,1.70,1.00,1.04,None,(540,600),''),
     ('IMG_0137',1.0,4.70,1.00,1.05,None,(540,800),''),
     ('IMG_0139',7.0,3.30,1.04,1.00,None,(540,960),''),
     ('IMG_0158',1.5,1.30,1.00,1.04,None,(540,900),''),
     ('IMG_0160',1.5,1.20,1.00,1.04,None,(540,1100),''),
     ('kartu',0,3.40,1,1,None,None,''),
     ('akhir',0,4.00,1,1,None,None,'')]
MINT=np.full((H,W,3),(246,248,232),np.uint8)
def card_bg():
    f=next(reader('IMG_0158',2.0,1,None)); return cv2.GaussianBlur(f,(0,0),28)
CB=None
def seg_frames(s):
    global CB
    clip,t0,dur,z0,z1,crop,zc,vf=s; n=round(dur*FPS); tot=n+2*HF
    if clip=='akhir':
        for i in range(tot): yield MINT
        return
    if clip=='kartu':
        if CB is None: CB=card_bg()
        for i in range(tot): yield zoom(CB,1.06+0.03*i/tot)
        return
    for i,f in enumerate(reader(clip,t0-HF/FPS,tot,crop,vf)):
        prog=min(1,max(0,(i-HF)/max(1,n-1))); cx,cy=zc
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
