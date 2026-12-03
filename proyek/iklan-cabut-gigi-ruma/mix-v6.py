"""Audio Iklan Cabut Gigi Ruma (Rancangan V3, ACC Dwi 3 Des 2026). Diadaptasi dari mix-v6.py iklan gigi palsu:
narasi Ricky (narasi.mp3, satu kali generate) mulai 0,3; suara ruangan tiap adegan (low-pass, pelan; klip berucapan lebih pelan),
tanpa musik, 'kertas dibalik' di perpindahan bagian, pop teks, shimmer penutup.
Pakai: python3 mix-v6.py <folder klip> <folder sfx> <folder kerja> <out.wav>"""
import subprocess, sys
D, X, K, OUT = sys.argv[1:5]
VOICE = ('pan=mono|c0=0.5*c0+0.5*c1,highpass=f=100,afftdn=nf=-28:nr=12,'
         'equalizer=f=250:t=q:w=1:g=-4,equalizer=f=3200:t=q:w=1.4:g=4,'
         'acompressor=threshold=-24dB:ratio=3:attack=5:release=90:makeup=2,pan=stereo|c0=c0|c1=c0')
T = 53.2
SEG = [(0.0,'c0151',8.00,3.00),(3.0,'c0151',12.00,2.20),(5.2,'c0154',0.00,2.00),(7.2,'c0158',0.20,3.40),
       (10.6,'c0160',0.50,1.60),(12.2,'c0142',0.50,1.40),(13.6,'c0143b',2.00,1.50),(15.1,'c0146',0.30,1.50),(16.6,'c0152',1.00,2.10),
       (18.7,'c0151',5.00,2.20),(20.9,'c0153',0.50,3.50),(24.4,'c0152',5.00,3.40),(27.8,'c0148',0.00,1.80),(29.6,'c0146',4.00,4.90),
       (34.5,'c0141',1.00,2.00),(36.5,'c0149',2.00,3.00),(39.5,'c0149',5.00,5.20),(44.7,'c0142',1.95,2.00),(46.7,'c0143b',8.40,2.50)]
VOL = {'c0145': 0.05, 'c0151': 0.05, 'c0153': 0.05, 'c0152': 0.05, 'c0148': 0.05, 'c0149': 0.05, 'c0146': 0.05}  # klip berucapan: ucapan dokter tidak dipakai
BOOK = [5.2, 7.2, 12.2, 16.6, 20.9, 27.8, 34.5]
POP = [0.25, 5.45, 9.30, 12.40, 16.70, 21.00, 24.10, 27.95, 29.70, 34.65, 38.10]
SFX = [('book', b-0.18, -12) for b in BOOK] + [('pop', t, -17) for t in POP] + [('shimmer', 49.25, -14)]
NAR = [('narasi.mp3',0,27.50,0.3),('narasi-v4.mp3',0,6.55,27.9),('narasi-alur.mp3',22.83,32.44,34.6),('narasi-v4.mp3',6.75,11.28,44.4)]
a = ['ffmpeg','-nostdin','-v','error','-y']; fl = []; k = 0; lab = []
for f, st, en, at in NAR:
    a += ['-i', f'{K}/{f}']
    fl.append(f'[{k}:a]atrim={st}:{en},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.03,afade=t=out:st={en-st-0.06:.2f}:d=0.06,'
              f'adelay={int(at*1000)}|{int(at*1000)}[s{k}]'); lab.append(f'[s{k}]'); k += 1
for g,c,i,d in SEG:
    a += ['-i', f'{D}/{c}.mp4']
    fl.append(f'[{k}:a]atrim={i}:{i+d},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,lowpass=f=2600,volume={VOL.get(c,0.10)},'
              f'afade=t=in:d=0.12,afade=t=out:st={d-0.12:.2f}:d=0.12,adelay={int(g*1000)}|{int(g*1000)}[s{k}]'); lab.append(f'[s{k}]'); k += 1
for nm,t,db in SFX:
    a += ['-i', f'{X}/sfx_{nm}.mp3']
    fl.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={db}dB,adelay={int(max(0,t)*1000)}|{int(max(0,t)*1000)}[s{k}]'); lab.append(f'[s{k}]'); k += 1
fl.append(f'anullsrc=r=48000:cl=stereo,atrim=0:{T}[z0]'); lab.append('[z0]'); k += 1
fl.append(''.join(lab)+f'amix=inputs={k}:normalize=0,aresample=48000:async=1:first_pts=0,apad=whole_dur={T},atrim=0:{T},loudnorm=I=-16:TP=-2:LRA=11,aresample=48000[out]')
a += ['-filter_complex', ';'.join(fl), '-map', '[out]', '-c:a', 'pcm_s16le', OUT]
subprocess.run(a, check=True); print('ok', k, 'lapisan')
