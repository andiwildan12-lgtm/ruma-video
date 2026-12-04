# Mix audio organik "Disiapkan untukmu" V2: suara asli tiap klip (fade 0,13 dtk) + suara ruangan + kertas dibalik (-12 dB) + pop label (-15 dB) + shimmer penutup, loudnorm -16 LUFS. Tanpa narasi, tanpa musik.
# Pakai: python3 mix_ds.py <dir_klip> <folder_sfx>  (jalankan di folder kerja) -> mix.wav
import subprocess,sys
D,X=sys.argv[1].rstrip('/')+'/',sys.argv[2].rstrip('/')+'/'
T=30.0
SEG=[('IMG_0155',5.0,0,3),('IMG_0165',0.1,3,4),('IMG_0158',0.3,7,4),('IMG_0160',0.4,11,4),('IMG_0141',1.5,15,4),('IMG_0135',3.0,19,4),('IMG_0165',4.0,23,3)]
BOUND=[3,7,11,15,19,23,26]
SFX=[('book',b-0.18,-12) for b in BOUND]+[('pop',t,-15) for t in (0.15,3.15,7.15,11.15,15.15,19.15,23.15)]+[('shimmer',25.93,-14)]
inp=['-stream_loop','-1','-i',X+'m0700.mp4']; fl=['[0:a]aresample=48000,lowpass=f=2800,volume=0.09,atrim=0:%.3f[rt]'%T]; labs=['[rt]']; k=1
for c,t0,st,du in SEG:
    inp+=['-ss',str(max(0,t0-0.13)),'-t',str(du+0.26),'-i',D+c+'.MOV']; d=int(max(0,st-0.13)*1000)
    fl.append(f'[{k}:a]aresample=48000,volume=0.8,afade=t=in:d=0.13,afade=t=out:st={du+0.13}:d=0.13,adelay={d}|{d}[o{k}]'); labs.append(f'[o{k}]'); k+=1
for n,t,db in SFX:
    inp+=['-i',X+'sfx_%s.mp3'%n]; d=int(max(0,t)*1000)
    fl.append(f'[{k}:a]aresample=48000,volume={db}dB,adelay={d}|{d}[s{k}]'); labs.append(f'[s{k}]'); k+=1
fl.append(''.join(labs)+f'amix=inputs={len(labs)}:normalize=0:duration=longest,atrim=0:{T},aresample=48000:async=1:first_pts=0,loudnorm=I=-16:TP=-2[a]')
subprocess.run(['ffmpeg','-y','-loglevel','error']+inp+['-filter_complex',';'.join(fl),'-map','[a]','-ac','2','-ar','48000','-c:a','pcm_s16le','mix.wav'],check=True)
# Tanpa narasi, loudnorm satu tahap tertahan puncak SFX -> koreksi: ukur, naikkan gain, batasi puncak -2 dBFS.
import re
m=subprocess.run(['ffmpeg','-i','mix.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',m)[-1]); g=-16-I
if abs(g)>0.5:
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','mix.wav','-af',f'volume={g:.2f}dB,alimiter=limit=0.79:level=disabled','-c:a','pcm_s16le','mix2.wav'],check=True)
    import os; os.replace('mix2.wav','mix.wav')
