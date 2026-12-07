# Mix audio iklan behel BOFU V3: VO Ricky + suara ruangan + kertas dibalik (-12 dB) + pop (-15 dB) + shimmer penutup, loudnorm -16 LUFS.
# Pakai: python3 mix_tb.py <folder_sfx> (jalankan di folder berisi vo.mp3) -> mix.wav
import subprocess,sys
X=sys.argv[1].rstrip('/')+'/'
T=27.467
BOUND=[3.93,7.03,8.97,10.47,13.0,15.67,17.93]
SFX=[('book',b-0.18,-12) for b in BOUND]+[('pop',t,-15) for t in (0.1,2.4,5.68)]+[('shimmer',23.4,-14)]
inp=['-i','vo.mp3','-stream_loop','-1','-i',X+'m0700.mp4']
fl=['[0:a]aresample=48000[v]','[1:a]aresample=48000,lowpass=f=2800,volume=0.09,atrim=0:%.3f[rt]'%T]
labs=['[v]','[rt]']
for i,(n,t,db) in enumerate(SFX):
    inp+=['-i',X+'sfx_%s.mp3'%n]; d=int(max(0,t)*1000)
    fl.append(f'[{i+2}:a]aresample=48000,volume={db}dB,adelay={d}|{d}[s{i}]'); labs.append(f'[s{i}]')
fl.append(''.join(labs)+f'amix=inputs={len(labs)}:normalize=0:duration=longest,atrim=0:{T},aresample=48000:async=1:first_pts=0,loudnorm=I=-16:TP=-2[a]')
subprocess.run(['ffmpeg','-y','-loglevel','error']+inp+['-filter_complex',';'.join(fl),'-map','[a]','-ar','48000','-c:a','pcm_s16le','mix.wav'],check=True)
# Gabung: ffmpeg -i base.mp4 -framerate 30 -i ov/%04d.png -i mix.wav -filter_complex "[0:v][1:v]overlay=0:0:shortest=1,format=yuv420p[v]" -map "[v]" -map 2:a -c:v libx264 -preset medium -profile:v main -crf 18 -c:a aac -b:a 192k -movflags +faststart -shortest out.mp4
