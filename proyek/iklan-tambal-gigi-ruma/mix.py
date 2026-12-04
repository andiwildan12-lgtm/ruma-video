"""Audio Iklan Tambal Gigi Ruma storytelling (Rancangan V4, ACC Dwi 4 Des 2026). Diadaptasi dari mix-v6.py iklan cabut.
Narasi Ricky (kerja/narasi.mp3, satu kali generate) mulai 0,3 dtk; footage tambal tanpa suara, jadi suara ruangan diambil dari
klip ruang perawatan Ruma tanpa ucapan (iklan cabut c0143b, dicek Whisper), low-pass, sangat pelan, diulang; tanpa musik; 'kertas dibalik' di pergantian bagian, pop teks, shimmer penutup.
Pakai: python3 mix.py <klip suara ruangan> <folder sfx> <folder kerja> <out.wav>"""
import subprocess, sys
ROOM, X, K, OUT = sys.argv[1:5]
T = 59.3
BOOK = [4.95, 13.05, 19.6, 24.7, 29.2, 33.2, 40.9]
POP = [0.25, 5.0, 8.4, 13.1, 19.65, 24.75, 27.05, 29.25, 33.4, 36.15, 41.0]
SFX = [('book', b-0.18, -12) for b in BOOK] + [('pop', t, -17) for t in POP] + [('shimmer', 55.35, -14)]
a = ['ffmpeg','-nostdin','-v','error','-y','-i',f'{K}/narasi.mp3','-stream_loop','-1','-i',ROOM]
fl = ['[0:a]aresample=48000,aformat=channel_layouts=stereo,adelay=300|300[s0]',
      f'[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{T},lowpass=f=1200,highpass=f=80,volume=0.5,afade=t=in:d=0.5,afade=t=out:st={T-1.2}:d=1.2[s1]']
lab = ['[s0]','[s1]']; k = 2
for nm,t,db in SFX:
    a += ['-i', f'{X}/sfx_{nm}.mp3']
    fl.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={db}dB,adelay={int(max(0,t)*1000)}|{int(max(0,t)*1000)}[s{k}]'); lab.append(f'[s{k}]'); k += 1
fl.append(f'anullsrc=r=48000:cl=stereo,atrim=0:{T}[z0]'); lab.append('[z0]'); k += 1
fl.append(''.join(lab)+f'amix=inputs={k}:normalize=0,aresample=48000:async=1:first_pts=0,apad=whole_dur={T},atrim=0:{T},loudnorm=I=-16:TP=-2:LRA=11,aresample=48000[out]')
a += ['-filter_complex', ';'.join(fl), '-map', '[out]', '-c:a', 'pcm_s16le', OUT]
subprocess.run(a, check=True); print('ok', k, 'lapisan')
