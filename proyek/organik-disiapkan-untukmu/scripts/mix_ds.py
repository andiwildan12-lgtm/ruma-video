# Mix audio organik "Disiapkan untukmu" v2 (revisi audio, permintaan Pak Dir 4 Des 2026: backsound v1 mengganggu).
# Suara benda per adegan (efek suara AI ElevenLabs), dipasang tepat di gerakan yang terlihat di gambar.
# Tanpa musik, tanpa narasi. Suara asli klip dibuang (4 klip bisu, 2 klip bising klinik). Kertas dibalik dibuang.
# Room tone sangat pelan tanpa desis (lowpass 700). Gain akhir +9 dB, puncak dibatasi -2 dBFS (organik tanpa narasi, tidak dipaksa -16 LUFS).
# Pakai: python3 mix_ds.py <folder_sfx_benda> <folder_sfx_lama>  (jalankan di folder kerja) -> mix.wav
import subprocess,sys,re
N,X=sys.argv[1].rstrip('/')+'/',sys.argv[2].rstrip('/')+'/'
T=30.0
# (file, detik mulai, puncak target dBFS) -- waktu dicocokkan dengan gerakan di base.mp4
SFX=[(N+'bel.mp3',0.15,-11),          # 0-3 papan nama: bel pintu
     (N+'langkah.mp3',3.05,-16),      # 3-4 kaki melangkah masuk
     (N+'sandal.mp3',6.05,-13),       # sandal diletakkan di lantai
     (N+'snack.mp3',11.6,-15),        # 11-15 meja camilan
     (N+'alat.mp3',15.3,-13),         # 15-17 tangan menata alat di nampan
     (N+'klik.mp3',20.4,-15),         # 20,5 gambar gigi muncul di layar
     (N+'sandal.mp3',23.25,-14),      # 23 sandal diletakkan (slow-mo)
     (N+'langkah.mp3',24.4,-15),      # 24,5-26 kaki masuk ke sandal
     (X+'sfx_shimmer.mp3',25.93,None)]# penutup (tetap seperti v1, -14 dB)
TIK=[3.15,7.15,11.15,15.15,19.15,23.15]  # label muncul: tik kayu halus
def peak(f):
    m=subprocess.run(['ffmpeg','-i',f,'-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'max_volume: (-?[\d.]+) dB',m)[0])
inp=['-stream_loop','-1','-i',X+'m0700.mp4']; fl=['[0:a]aresample=48000,lowpass=f=700,volume=0.05,atrim=0:%.3f[rt]'%T]; labs=['[rt]']; k=1
items=[(f,t,(-14 if p is None else p-peak(f))) for f,t,p in SFX]
gt=-21-peak(N+'tik.mp3'); items+=[(N+'tik.mp3',t,gt) for t in TIK]
for f,t,g in items:
    inp+=['-i',f]; d=int(t*1000)
    fl.append(f'[{k}:a]aresample=48000,volume={g:.2f}dB,adelay={d}|{d}[s{k}]'); labs.append(f'[s{k}]'); k+=1
fl.append(''.join(labs)+f'amix=inputs={len(labs)}:normalize=0:duration=longest,atrim=0:{T},volume=9dB,alimiter=limit=0.79:level=disabled[a]')
subprocess.run(['ffmpeg','-y','-loglevel','error']+inp+['-filter_complex',';'.join(fl),'-map','[a]','-ac','2','-ar','48000','-c:a','pcm_s16le','mix.wav'],check=True)
