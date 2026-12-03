# Audio: suara latar ruangan + SFX di detik gerakan. Tanpa musik, tanpa narasi.
import subprocess
SFX='/home/user/ruma-video/.claude/skills/produksi-video-klinik/scripts/sfx/sfx_%s.mp3'
D=34.0
ev=[('pop',0.55,-16),('whoosh',4.2,-24),('whoosh',9.0,-24),('whoosh',12.2,-22),('click',14.8,-18),('click',15.0,-18),
    ('whoosh',17.3,-20),('snap',19.85,-12),('whoosh',22.0,-24),('click',23.6,-18),('click',24.0,-18),('click',24.4,-18),
    ('whoosh',26.4,-26),('shimmer',30.0,-16)]
args=['ffmpeg','-y','-f','lavfi','-i',f'anoisesrc=color=brown:amplitude=0.6:d={D},lowpass=f=420,highpass=f=60,volume=0.035']
fl=['[0:a]afade=t=in:d=0.6,afade=t=out:st=%.2f:d=0.5[amb]'%(D-0.5)]
for i,(n,t,db) in enumerate(ev):
    args+=['-i',SFX%n]; ms=int(t*1000)
    fl.append(f'[{i+1}:a]volume={db}dB,adelay={ms}|{ms}[s{i}]')
fl.append('[amb]'+''.join(f'[s{i}]' for i in range(len(ev)))+f'amix=inputs={len(ev)+1}:normalize=0,alimiter=limit=0.9,apad=whole_dur={D}[out]')
args+=['-filter_complex',';'.join(fl),'-map','[out]','-t',str(D),'-ar','48000','-ac','2','track.wav']
subprocess.run(args,check=True,capture_output=True)
print('track.wav ok')
