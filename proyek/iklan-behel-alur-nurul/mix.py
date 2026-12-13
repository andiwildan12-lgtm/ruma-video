"""Audio Iklan Behel Ruma (Rancangan V2, ACC Dwi 3 Des 2026). Diadaptasi dari sakit-sebulan-ainun/mix.py:
narasi Ricky (mulai 0,2 dtk), suara ruangan asli tiap adegan (low-pass, pelan) tanpa musik, ucapan asli admin "kak, hati-hati"
sesudah narasi, 'kertas dibalik' di perpindahan bagian, pop saat teks muncul, shimmer penutup.
Pakai: python3 mix.py <folder klip> <folder sfx> <narasi.mp3> <out.wav>"""
import subprocess, sys
D, X, N, OUT = sys.argv[1:5]
VOICE = ('pan=mono|c0=0.5*c0+0.5*c1,highpass=f=100,afftdn=nf=-28:nr=12,'
         'equalizer=f=250:t=q:w=1:g=-4,equalizer=f=3200:t=q:w=1.4:g=4,'
         'acompressor=threshold=-24dB:ratio=3:attack=5:release=90:makeup=2,pan=stereo|c0=c0|c1=c0')
T = 36.0
# suara ruangan per adegan: (detik global, klip, masuk, durasi)  = SEG di build.py
SEG = [(0.00,'c0111',7.00,3.50),(3.50,'c0101',0.80,3.40),(6.90,'c0101',9.60,3.00),(9.90,'c0094',3.00,3.34),
       (13.24,'c0094',14.60,1.56),(14.80,'c0095',3.80,1.44),(16.24,'c0121',0.30,2.16),(18.40,'c0119',5.60,1.18),
       (19.58,'c0113',0.30,1.42),(21.00,'c0110',3.00,1.94),(22.94,'c0122',0.50,1.40),(24.34,'c0105',0.30,1.40),
       (25.74,'c0118',3.00,1.28),(27.02,'c0103',2.90,4.98)]
BOOK = [3.50, 9.90, 16.24, 22.94, 27.02]
POP = [0.25, 3.62, 7.38, 8.76, 10.04, 13.30, 16.30, 18.46, 19.62, 23.56, 24.24, 25.20, 26.04, 27.06]
SFX = [('book', b-0.18, -12) for b in BOOK] + [('pop', t, -17) for t in POP] + [('shimmer', 32.05, -14)]
a = ['ffmpeg','-nostdin','-v','error','-y']; fl = []; k = 0; lab = []
a += ['-i', N]
fl.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume=1.0,adelay=200|200[s{k}]'); lab.append(f'[s{k}]'); k += 1
for g,c,i,d in SEG:
    a += ['-i', f'{D}/{c}.mp4']
    fl.append(f'[{k}:a]atrim={i}:{i+d},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,lowpass=f=2600,volume=0.10,'
              f'afade=t=in:d=0.12,afade=t=out:st={d-0.12:.2f}:d=0.12,adelay={int(g*1000)}|{int(g*1000)}[s{k}]'); lab.append(f'[s{k}]'); k += 1
# ucapan asli admin "kak, hati-hati" (c0103 6,2-7,9) sesudah narasi selesai (30,2)
a += ['-i', f'{D}/c0103.mp4']
fl.append(f'[{k}:a]atrim=6.2:7.9,asetpts=PTS-STARTPTS,aresample=48000,{VOICE},aformat=channel_layouts=stereo,volume=0.9,'
          f'afade=t=in:d=0.06,afade=t=out:st=1.6:d=0.1,adelay=30350|30350[s{k}]'); lab.append(f'[s{k}]'); k += 1
for nm,t,db in SFX:
    a += ['-i', f'{X}/sfx_{nm}.mp3']
    fl.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={db}dB,adelay={int(max(0,t)*1000)}|{int(max(0,t)*1000)}[s{k}]'); lab.append(f'[s{k}]'); k += 1
fl.append(f'anullsrc=r=48000:cl=stereo,atrim=0:{T}[z0]'); lab.append('[z0]'); k += 1
fl.append(''.join(lab)+f'amix=inputs={k}:normalize=0,aresample=48000:async=1:first_pts=0,apad=whole_dur={T},atrim=0:{T},loudnorm=I=-16:TP=-2:LRA=11,aresample=48000[out]')
a += ['-filter_complex', ';'.join(fl), '-map', '[out]', '-c:a', 'pcm_s16le', OUT]
subprocess.run(a, check=True); print('ok', k, 'lapisan')
