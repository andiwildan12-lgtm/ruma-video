# Audio perawatan saluran akar: narasi Ricky (mulai 0,3 dtk, -16 LUFS) + suara latar ruangan + SFX kecil di detik gerakan. Tanpa musik, tanpa whoosh.
import subprocess, json
SFX='/home/user/ruma-video/.claude/skills/produksi-video-klinik/scripts/sfx/sfx_%s.mp3'
A,B=json.load(open('timing.json')); D=A[-1]
def vid(x):  # waktu animasi -> waktu video
    for i in range(len(B)-1):
        if x<B[i+1]: return A[i]+(x-B[i])*(A[i+1]-A[i])/(B[i+1]-B[i])
    return A[-1]
ev=[('pop',vid(1.8),-22),('click',vid(3.0),-24),('click',vid(3.2),-24),('pulse',vid(4.8),-24),('pop',vid(6.6),-22),('click',vid(13.8),-22),('click',vid(21.3),-22),('click',vid(26.2),-24),('click',vid(28.6),-22),('click',vid(31.1),-24),('cure',vid(35.4),-22),('shimmer',A[-2],-20)]
args=['ffmpeg','-y','-i','narasi-ricky.mp3','-f','lavfi','-i',f'anoisesrc=color=brown:amplitude=0.6:d={D},lowpass=f=420,highpass=f=60,volume=0.035']
fl=['[0:a]adelay=300|300,loudnorm=I=-16:TP=-1.5:LRA=7,apad=whole_dur=%s[v]'%D,'[1:a]afade=t=in:d=0.6,afade=t=out:st=%.2f:d=0.5[amb]'%(D-0.5)]
for i,(n,t,db) in enumerate(ev):
    args+=['-i',SFX%n]; ms=int(t*1000); fl.append(f'[{i+2}:a]volume={db}dB,adelay={ms}|{ms}[s{i}]')
fl.append('[v][amb]'+''.join(f'[s{i}]' for i in range(len(ev)))+f'amix=inputs={len(ev)+2}:normalize=0,alimiter=limit=0.89[out]')
args+=['-filter_complex',';'.join(fl),'-map','[out]','-t',str(D),'-ar','48000','-ac','2','track.wav']
subprocess.run(args,check=True,capture_output=True); print('track.wav ok', [(n,round(t,2)) for n,t,_ in ev])
