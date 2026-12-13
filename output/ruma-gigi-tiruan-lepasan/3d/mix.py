# Audio gigi tiruan akrilik/fleksi (python3 mix.py akrilik|fleksi): narasi Ricky (mulai 0,3 dtk, -16 LUFS) + suara latar ruangan + SFX kecil di detik gerakan. Tanpa musik, tanpa whoosh.
import subprocess, json, sys
J=sys.argv[1]
SFX='/home/user/ruma-video/.claude/skills/produksi-video-klinik/scripts/sfx/sfx_%s.mp3'
A,B=json.load(open(f'timing-{J}.json')); D=A[-1]
def vid(x):  # waktu animasi -> waktu video
    for i in range(len(B)-1):
        if x<B[i+1]: return A[i]+(x-B[i])*(A[i+1]-A[i])/(B[i+1]-B[i])
    return A[-1]
ev=[('pop',vid(0.55),-20),('pop',vid(4.5),-22),('click',vid(6.0),-22),('click',vid(6.4),-22),('click',vid(6.8),-22),('snap',vid(17.3),-16),
    ('click',vid(17.6),-22),('click',vid(17.8),-22),('snap',vid(27.1),-18),('shimmer',A[-2],-20)]
args=['ffmpeg','-y','-i',f'narasi-{J}.mp3','-f','lavfi','-i',f'anoisesrc=color=brown:amplitude=0.6:d={D},lowpass=f=420,highpass=f=60,volume=0.035']
fl=['[0:a]adelay=300|300,loudnorm=I=-16:TP=-1.5:LRA=7,apad=whole_dur=%s[v]'%D,'[1:a]afade=t=in:d=0.6,afade=t=out:st=%.2f:d=0.5[amb]'%(D-0.5)]
for i,(n,t,db) in enumerate(ev):
    args+=['-i',SFX%n]; ms=int(t*1000); fl.append(f'[{i+2}:a]volume={db}dB,adelay={ms}|{ms}[s{i}]')
fl.append('[v][amb]'+''.join(f'[s{i}]' for i in range(len(ev)))+f'amix=inputs={len(ev)+2}:normalize=0,alimiter=limit=0.89[out]')
args+=['-filter_complex',';'.join(fl),'-map','[out]','-t',str(D),'-ar','48000','-ac','2',f'track-{J}.wav']
subprocess.run(args,check=True,capture_output=True); print(f'track-{J}.wav ok', [(n,round(t,2)) for n,t,_ in ev])
