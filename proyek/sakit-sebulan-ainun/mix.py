"""Audio Sakit gigi sebulan, drg. Ainun (Rancangan V2). Diadaptasi dari mix_k10.py: suara asli dokter/pasien dibersihkan, suara ruangan terus,
'kertas dibalik' (sfx_book) di perpindahan adegan (-12 dB) dan punch-in (-19 dB), pop saat label, shimmer penutup. Pakai: python3 mix.py <folder klip> <folder sfx> <out.wav>"""
import subprocess, sys
D, X, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
VOICE = ('pan=mono|c0=0.5*c0+0.5*c1,highpass=f=100,afftdn=nf=-28:nr=12,'
         'equalizer=f=250:t=q:w=1:g=-5,equalizer=f=500:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1.4:g=4,'
         'agate=threshold=0.02:ratio=2.5:attack=5:release=150:range=0.25,'
         'acompressor=threshold=-24dB:ratio=3:attack=5:release=90:makeup=2,pan=stereo|c0=c0|c1=c0')
T = 57.5
# (detik global, klip, masuk, durasi, volume, suara orang?)
P = [(0.10,'c48',9.40,1.15,1.0,True),(1.35,'c48',12.20,1.50,1.0,True),(0.0,'c12',0.30,2.93,0.18,False),
     (2.98,'c48',2.25,0.61,1.0,True),(3.60,'c48',4.55,4.60,1.0,True),(8.32,'c48',51.35,1.40,1.0,True),
     (9.73,'c24',0.00,7.05,1.0,True),(16.88,'c42',0.70,3.35,1.0,True),
     (20.35,'c58',12.95,4.70,1.0,True),(25.15,'c58',25.80,5.85,1.0,True),(31.08,'c58',35.45,3.35,1.0,True),
     (34.55,'c59',0.70,2.16,1.0,True),(36.88,'c30',4.40,1.85,1.0,True),
     (38.77,'c54',0.50,2.20,0.30,False),(40.97,'c56',0.50,1.60,0.30,False),
     (42.57,'c55',0.00,10.90,1.0,True)]
BOUND = [2.93,9.73,16.83,20.30,34.50,36.83,38.77,40.97,42.57,53.50]
PUNCH = [3.60,8.27,13.33,25.10,31.03]
POP = [0.10,2.93,9.73,20.30,23.85,28.85,32.35,34.50,42.57]
SFX = [('book', b-0.18, -12) for b in BOUND] + [('book', b-0.18, -19) for b in PUNCH] + [('pop', t, -15) for t in POP] + [('shimmer', 53.6, -14)]
a = ['ffmpeg','-nostdin','-v','error','-y']; fl = []; k = 0; lab = []
for g,c,i,d,v,vo in P:
    a += ['-i', f'{D}/{c}.mp4']; ch = (VOICE+',') if vo else ''
    fl.append(f'[{k}:a]atrim={i}:{i+d},asetpts=PTS-STARTPTS,aresample=48000,{ch}aformat=channel_layouts=stereo,volume={v},'
              f'afade=t=in:d=0.06,afade=t=out:st={d-0.08:.2f}:d=0.08,adelay={int(g*1000)}|{int(g*1000)}[s{k}]'); lab.append(f'[s{k}]'); k += 1
a += ['-stream_loop','-1','-i', f'{D}/c04.mp4']
fl.append(f'[{k}:a]atrim=0:{T},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,lowpass=f=2800,volume=0.15,'
          f'afade=t=in:d=0.4,afade=t=out:st={T-2.5}:d=2.5[s{k}]'); lab.append(f'[s{k}]'); k += 1
for nm,t,db in SFX:
    a += ['-i', f'{X}/sfx_{nm}.mp3']
    fl.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={db}dB,adelay={int(max(0,t)*1000)}|{int(max(0,t)*1000)}[s{k}]'); lab.append(f'[s{k}]'); k += 1
fl.append(f'anullsrc=r=48000:cl=stereo,atrim=0:{T}[z0]'); lab.append('[z0]'); k += 1
fl.append(''.join(lab)+f'amix=inputs={k}:normalize=0,aresample=48000:async=1:first_pts=0,apad=whole_dur={T},atrim=0:{T},loudnorm=I=-16:TP=-2:LRA=11,aresample=48000[out]')
a += ['-filter_complex', ';'.join(fl), '-map', '[out]', '-c:a', 'pcm_s16le', OUT]
subprocess.run(a, check=True); print('ok', k, 'lapisan')
