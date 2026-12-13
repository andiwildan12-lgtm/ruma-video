"""Audio Iklan Gigi Palsu Ruma (Rancangan V4, ACC Dwi 3 Des 2026). Diadaptasi dari mix-v3.py iklan behel:
V4: + ruang tunggu & ajakan sebelum kartu jenis (narasi-v4.mp3). Suara asli dokter 0139 TIDAK dipakai (dihapus atas permintaan Dwi sejak V3).
suara ruangan tiap adegan (low-pass, pelan), tanpa musik, 'kertas dibalik' di perpindahan bagian, pop teks, shimmer penutup.
Narasi: hook V1 (narasi.mp3) + fasilitas (narasi iklan behel V3) + alur & ajakan (narasi-alur.mp3) + jenis (narasi-jenis.mp3).
Pakai: python3 mix-v4.py <folder klip> <folder sfx> <folder kerja> <out.wav> [tanpa-implan]"""
import subprocess, sys
D, X, K, OUT = sys.argv[1:5]
IMPLAN = len(sys.argv) < 6
VOICE = ('pan=mono|c0=0.5*c0+0.5*c1,highpass=f=100,afftdn=nf=-28:nr=12,'
         'equalizer=f=250:t=q:w=1:g=-4,equalizer=f=3200:t=q:w=1.4:g=4,'
         'acompressor=threshold=-24dB:ratio=3:attack=5:release=90:makeup=2,pan=stereo|c0=c0|c1=c0')
T = 75.0
SEG = [(0.0, 'c0139', 5.0, 4.3), (4.3, 'rt9673', 3.0, 1.7), (6.0, 'rt9666', 2.2, 1.5), (7.5, 'rt9668', 0.5, 1.5), (9.0, 'rt9668', 9.0, 1.5), (13.4, 'c0094', 3.0, 2.3), (15.7, 'c0094', 14.6, 1.0), (16.7, 'c0095', 3.8, 2.1), (18.8, 'c0130', 2.0, 1.6), (20.4, 'c0132', 3.0, 1.5), (21.9, 'c0135', 2.0, 2.9), (24.8, 'konsul', 0.5, 3.8), (28.6, 'konsul', 4.5, 18.0), (28.6, 'rt9650', 0.0, 3.3), (31.9, 'rt9667', 10.0, 3.9), (53.8, 'konsul', 5.0, 7.0), (60.8, 'c0103', 0.5, 3.5), (64.3, 'c0129', 2.0, 3.4), (67.7, 'c0137', 3.4, 3.3)]  # fasilitas tanpa suara; klip rt (ruang tunggu/admin) tanpa audio dilewati
VOL = {'konsul': 0.05}
# V4: klip ruang tunggu/admin & fasilitas tanpa audio -> alas suara ruangan dari lobi Ruma (c0094, bagian tanpa ucapan: 0-5,9 & 16,8-20,5)
SEG += [(4.30,'c0094',0.30,5.50),(9.70,'c0094',16.80,3.70),(28.60,'c0094',0.30,5.40),(33.90,'c0094',16.80,1.90)]
ROOMBED = {4.30, 9.70, 28.60, 33.90}
BOOK = [13.40, 28.60, 35.80, 53.80, 60.80]
POP = [0.25, 4.5, 10.7, 13.5, 15.77, 18.92, 22.02, 25.02, 28.75, 31.06, 36.0, 38.46, 42.86, 48.22, 53.92, 55.38, 60.92, 64.39]
SFX = [('book', b-0.18, -12) for b in BOOK] + [('pop', t, -17) for t in POP] + [('shimmer', 71.05, -14)]
NAR = [('narasi.mp3',0,4.17,0.2),('narasi-v4.mp3',0,5.55,4.5),('narasi-behel-v3.mp3',9.15,11.55,10.7),
       ('narasi-alur.mp3',0,2.10,13.4),('narasi-alur.mp3',2.65,5.65,15.7),('narasi-alur.mp3',5.78,8.70,18.9),
       ('narasi-alur.mp3',9.00,11.80,22.0),('narasi-alur.mp3',12.15,15.55,25.0),
       ('narasi-v4.mp3',5.85,12.75,28.75),
       ('narasi-jenis.mp3',0,11.80 if not IMPLAN else 17.63,35.9),
       ('narasi-alur.mp3',15.88,22.60,53.9),('narasi-alur.mp3',22.83,32.44,60.9)]
a = ['ffmpeg','-nostdin','-v','error','-y']; fl = []; k = 0; lab = []
for f, st, en, at in NAR:
    a += ['-i', f'{K}/{f}']
    fl.append(f'[{k}:a]atrim={st}:{en},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.03,afade=t=out:st={en-st-0.06:.2f}:d=0.06,'
              f'adelay={int(at*1000)}|{int(at*1000)}[s{k}]'); lab.append(f'[s{k}]'); k += 1
for g,c,i,d in SEG:
    if c.startswith('rt'): continue
    a += ['-i', f'{D}/{c}.mp4']
    fl.append(f'[{k}:a]atrim={i}:{i+d},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,lowpass=f=2600,volume={0.07 if g in ROOMBED else VOL.get(c,0.10)},'
              f'afade=t=in:d=0.12,afade=t=out:st={d-0.12:.2f}:d=0.12,adelay={int(g*1000)}|{int(g*1000)}[s{k}]'); lab.append(f'[s{k}]'); k += 1
for nm,t,db in SFX:
    a += ['-i', f'{X}/sfx_{nm}.mp3']
    fl.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={db}dB,adelay={int(max(0,t)*1000)}|{int(max(0,t)*1000)}[s{k}]'); lab.append(f'[s{k}]'); k += 1
fl.append(f'anullsrc=r=48000:cl=stereo,atrim=0:{T}[z0]'); lab.append('[z0]'); k += 1
fl.append(''.join(lab)+f'amix=inputs={k}:normalize=0,aresample=48000:async=1:first_pts=0,apad=whole_dur={T},atrim=0:{T},loudnorm=I=-16:TP=-2:LRA=11,aresample=48000[out]')
a += ['-filter_complex', ';'.join(fl), '-map', '[out]', '-c:a', 'pcm_s16le', OUT]
subprocess.run(a, check=True); print('ok', k, 'lapisan')
