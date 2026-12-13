"""Audio Iklan Gigi Palsu Ruma (Rancangan V1, ACC Dwi 3 Des 2026). Diadaptasi dari mix-v3.py iklan behel:
narasi Ricky dibagi dua (A mulai 0,2; B mulai 8,0), di tengahnya suara asli dokter 0139 "ini model gigita, ini yang hilang",
suara ruangan tiap adegan (low-pass, pelan), tanpa musik, 'kertas dibalik' di perpindahan bagian, pop teks, shimmer penutup.
Pakai: python3 mix.py <folder klip> <folder sfx> <narasi.mp3> <out.wav>"""
import subprocess, sys
D, X, N, OUT = sys.argv[1:5]
VOICE = ('pan=mono|c0=0.5*c0+0.5*c1,highpass=f=100,afftdn=nf=-28:nr=12,'
         'equalizer=f=250:t=q:w=1:g=-4,equalizer=f=3200:t=q:w=1.4:g=4,'
         'acompressor=threshold=-24dB:ratio=3:attack=5:release=90:makeup=2,pan=stereo|c0=c0|c1=c0')
T = 28.0
SEG = [(0.00,'c0139',5.00,4.30),(7.90,'c0130',2.00,1.60),(9.50,'c0132',3.00,1.60),(11.10,'c0135',2.00,1.20),
       (12.30,'c0137',1.00,2.40),(14.70,'c0139',9.30,1.20),(15.90,'c0141',1.00,2.10),(18.00,'c0129',2.00,3.00),(21.00,'c0137',3.50,3.00)]
BOOK = [7.90, 12.30, 18.00]
POP = [0.25, 9.08, 12.40, 18.24]
SFX = [('book', b-0.18, -12) for b in BOOK] + [('pop', t, -17) for t in POP] + [('shimmer', 24.05, -14)]
a = ['ffmpeg','-nostdin','-v','error','-y']; fl = []; k = 0; lab = []
for st, en, at in [(0, 4.17, 0.2), (4.30, 17.4, 8.0)]:
    a += ['-i', N]
    fl.append(f'[{k}:a]atrim={st}:{en},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=t=out:st={en-st-0.05:.2f}:d=0.05,'
              f'adelay={int(at*1000)}|{int(at*1000)}[s{k}]'); lab.append(f'[s{k}]'); k += 1
for g,c,i,d in SEG:
    a += ['-i', f'{D}/{c}.mp4']
    fl.append(f'[{k}:a]atrim={i}:{i+d},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,lowpass=f=2600,volume=0.10,'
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
