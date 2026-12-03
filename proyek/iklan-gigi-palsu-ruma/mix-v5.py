"""Audio Iklan Gigi Palsu Ruma (Rancangan V5, ACC Dwi 3 Des 2026). Diadaptasi dari mix-v3.py iklan behel:
V5: + penjelasan model gigi (narasi-v5.mp3), ruang nyaman pindah sebelum kartu jenis, "Begini alurnya" dipotong. Suara asli dokter 0139 TIDAK dipakai (dihapus atas permintaan Dwi sejak V3).
suara ruangan tiap adegan (low-pass, pelan), tanpa musik, 'kertas dibalik' di perpindahan bagian, pop teks, shimmer penutup.
Narasi: hook V1 (narasi.mp3) + fasilitas (narasi iklan behel V3) + alur & ajakan (narasi-alur.mp3) + jenis (narasi-jenis.mp3).
Pakai: python3 mix-v5.py <folder klip> <folder sfx> <folder kerja> <out.wav> [tanpa-implan]"""
import subprocess, sys
D, X, K, OUT = sys.argv[1:5]
IMPLAN = len(sys.argv) < 6
VOICE = ('pan=mono|c0=0.5*c0+0.5*c1,highpass=f=100,afftdn=nf=-28:nr=12,'
         'equalizer=f=250:t=q:w=1:g=-4,equalizer=f=3200:t=q:w=1.4:g=4,'
         'acompressor=threshold=-24dB:ratio=3:attack=5:release=90:makeup=2,pan=stereo|c0=c0|c1=c0')
T = 85.4
SEG = [(0.00,'c0139',5.00,4.30),(14.70,'c0094',3.00,2.30),(20.10,'c0130',2.00,1.60),(21.70,'c0132',3.00,1.50),
       (23.20,'c0135',2.00,2.90),(26.10,'konsul',0.50,3.80),(37.10,'nb0158',0.50,3.10),(40.20,'nb0160',0.50,3.10),(43.30,'c0141',1.00,2.90),
       (46.20,'konsul',4.50,18.00),(64.20,'konsul',5.00,7.00),(71.20,'c0103',0.50,3.50),(74.70,'c0129',2.00,3.40),(78.10,'c0137',3.40,3.30)]
# 4,3-14,7: gambar 0139/0137/konsul tanpa suara asli (ucapan dokter tidak dipakai) -> alas suara lobi
VOL = {'konsul': 0.05, 'c0139': 0.03}  # V5: ucapan dokter di bawah hook dikecilkan agar tidak terdengar
# V4: klip ruang tunggu/admin & fasilitas tanpa audio -> alas suara ruangan dari lobi Ruma (c0094, bagian tanpa ucapan: 0-5,9 & 16,8-20,5)
SEG += [(4.30,'c0094',0.30,5.50),(9.70,'c0094',16.80,3.70),(13.30,'c0094',0.30,1.50),(17.00,'c0094',16.80,3.10),(29.90,'c0094',0.30,5.40),(35.20,'c0094',16.80,1.90)]
ROOMBED = {4.30, 9.70, 13.30, 17.00, 29.90, 35.20}
BOOK = [14.70, 29.90, 37.10, 46.20, 64.20, 71.20]
POP = [0.25, 4.50, 14.80, 17.07, 20.22, 23.32, 26.32, 30.05, 32.36, 37.25, 43.40, 46.40, 48.86, 53.26, 58.62, 64.32, 65.78, 71.32, 74.79]
SFX = [('book', b-0.18, -12) for b in BOOK] + [('pop', t, -17) for t in POP] + [('shimmer', 81.45, -14)]
NAR = [('narasi.mp3',0,4.17,0.2),('narasi-v5.mp3',0,10.11,4.5),('narasi-alur.mp3',0,0.98,14.85),
       ('narasi-alur.mp3',2.65,5.65,17.1),('narasi-alur.mp3',5.78,8.70,20.3),('narasi-alur.mp3',9.00,11.80,23.4),('narasi-alur.mp3',12.15,15.55,26.4),
       ('narasi-v4.mp3',5.85,12.75,30.05),('narasi-v4.mp3',0,5.55,37.3),('narasi-behel-v3.mp3',9.15,11.55,43.5),
       ('narasi-jenis.mp3',0,11.80 if not IMPLAN else 17.63,46.3),
       ('narasi-alur.mp3',15.88,22.60,64.3),('narasi-alur.mp3',22.83,32.44,71.3)]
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
