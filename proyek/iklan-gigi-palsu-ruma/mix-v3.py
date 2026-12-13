"""Audio Iklan Gigi Palsu Ruma (Rancangan V3, ACC Dwi 3 Des 2026). Diadaptasi dari mix-v3.py iklan behel:
narasi Ricky dibagi dua (A mulai 0,2; B mulai 8,0), di tengahnya suara asli dokter 0139 "ini model gigita, ini yang hilang",
suara ruangan tiap adegan (low-pass, pelan), tanpa musik, 'kertas dibalik' di perpindahan bagian, pop teks, shimmer penutup.
Narasi: hook V1 (narasi.mp3) + fasilitas (narasi iklan behel V3) + alur & ajakan (narasi-alur.mp3) + jenis (narasi-jenis.mp3).
Pakai: python3 mix-v3.py <folder klip> <folder sfx> <folder kerja> <out.wav> [tanpa-implan]"""
import subprocess, sys
D, X, K, OUT = sys.argv[1:5]
IMPLAN = len(sys.argv) < 6
VOICE = ('pan=mono|c0=0.5*c0+0.5*c1,highpass=f=100,afftdn=nf=-28:nr=12,'
         'equalizer=f=250:t=q:w=1:g=-4,equalizer=f=3200:t=q:w=1.4:g=4,'
         'acompressor=threshold=-24dB:ratio=3:attack=5:release=90:makeup=2,pan=stereo|c0=c0|c1=c0')
T = 61.6
SEG = [(0.00,'c0139',5.00,4.30),(7.20,'c0094',3.00,2.30),(9.50,'c0094',14.60,1.00),(10.50,'c0095',3.80,2.10),
       (12.60,'c0130',2.00,1.60),(14.20,'c0132',3.00,1.50),(15.70,'c0135',2.00,2.90),(18.60,'konsul',0.50,3.80),
       (22.40,'konsul',4.50,18.00),(40.40,'konsul',5.00,7.00),(47.40,'c0103',0.50,3.50),(50.90,'c0129',2.00,3.40),(54.30,'c0137',3.40,3.30)]  # fasilitas tanpa suara
VOL = {'konsul': 0.05}
BOOK = [7.20, 22.40, 40.40, 47.40]
POP = [0.25, 4.50, 7.30, 9.57, 12.72, 15.82, 18.82, 22.60, 25.06, 29.46, 34.82, 40.52, 41.98, 47.52, 50.99]
SFX = [('book', b-0.18, -12) for b in BOOK] + [('pop', t, -17) for t in POP] + [('shimmer', 57.65, -14)]
NAR = [('narasi.mp3',0,4.17,0.2),('narasi-behel-v3.mp3',9.15,11.55,4.5),
       ('narasi-alur.mp3',0,2.10,7.2),('narasi-alur.mp3',2.65,5.65,9.5),('narasi-alur.mp3',5.78,8.70,12.7),
       ('narasi-alur.mp3',9.00,11.80,15.8),('narasi-alur.mp3',12.15,15.55,18.8),
       ('narasi-jenis.mp3',0,11.80 if not IMPLAN else 17.63,22.5),
       ('narasi-alur.mp3',15.88,22.60,40.5),('narasi-alur.mp3',22.83,32.44,47.5)]
a = ['ffmpeg','-nostdin','-v','error','-y']; fl = []; k = 0; lab = []
for f, st, en, at in NAR:
    a += ['-i', f'{K}/{f}']
    fl.append(f'[{k}:a]atrim={st}:{en},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.03,afade=t=out:st={en-st-0.06:.2f}:d=0.06,'
              f'adelay={int(at*1000)}|{int(at*1000)}[s{k}]'); lab.append(f'[s{k}]'); k += 1
for g,c,i,d in SEG:
    a += ['-i', f'{D}/{c}.mp4']
    fl.append(f'[{k}:a]atrim={i}:{i+d},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,lowpass=f=2600,volume={VOL.get(c,0.10)},'
              f'afade=t=in:d=0.12,afade=t=out:st={d-0.12:.2f}:d=0.12,adelay={int(g*1000)}|{int(g*1000)}[s{k}]'); lab.append(f'[s{k}]'); k += 1
a += ['-i', f'{D}/c0139.mp4']   # suara asli dokter, adegan 4,3-7,9 (klip 0,0-3,6)
fl.append(f'[{k}:a]atrim=0:3.6,asetpts=PTS-STARTPTS,aresample=48000,{VOICE},aformat=channel_layouts=stereo,volume=1.0,'
          f'afade=t=in:d=0.06,afade=t=out:st=3.45:d=0.15,adelay=4300|4300[s{k}]'); lab.append(f'[s{k}]'); k += 1
for nm,t,db in SFX:
    a += ['-i', f'{X}/sfx_{nm}.mp3']
    fl.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={db}dB,adelay={int(max(0,t)*1000)}|{int(max(0,t)*1000)}[s{k}]'); lab.append(f'[s{k}]'); k += 1
fl.append(f'anullsrc=r=48000:cl=stereo,atrim=0:{T}[z0]'); lab.append('[z0]'); k += 1
fl.append(''.join(lab)+f'amix=inputs={k}:normalize=0,aresample=48000:async=1:first_pts=0,apad=whole_dur={T},atrim=0:{T},loudnorm=I=-16:TP=-2:LRA=11,aresample=48000[out]')
a += ['-filter_complex', ';'.join(fl), '-map', '[out]', '-c:a', 'pcm_s16le', OUT]
subprocess.run(a, check=True); print('ok', k, 'lapisan')
