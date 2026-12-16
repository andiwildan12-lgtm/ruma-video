"""Story IG Ruma #2 "Yes We Are OPEN" (tap to color) V3 (ACC Dwi 16 Des 2026; V3: posisi teks opsi C + warna Deep Teal bercahaya putih; V2: cermin = IMG_1178 distabilkan). Tiap shot hitam-putih sampai jari menyentuh,
lalu berwarna. Warna asli iPhone HDR (HLG), teks layar = story #1 (layar-lama.html) diubah ke HLG (putih ~600 nit).
Pakai: python3 build.py -> output/*.mp4"""
import os, subprocess, sys, shutil
from multiprocessing import Pool
from hlg import hlg
if subprocess.run(['python3', '../../.claude/skills/ruma-dental-video/scripts/acc_gate.py', 'check', '.']).returncode: sys.exit('Belum ada ACC')
SRC = '../../aset-drive/story-open-ruma-2'; K = 'kerja/b'; os.makedirs(K + '/ov', exist_ok=True); os.makedirs('output', exist_ok=True)
FPS = 30; TOTAL = 10.40; NF = round(TOTAL * FPS); AKHIR = TOTAL - 1.95  # mulai blur + teks membesar
TAG = ['-color_primaries', 'bt2020', '-color_trc', 'arib-std-b67', '-colorspace', 'bt2020nc', '-color_range', 'tv']
ENC = ['-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-pix_fmt', 'yuv420p10le', '-r', '30', *TAG]
ENCF = ['-c:v', 'libx265', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p10le', '-r', '30', '-tag:v', 'hvc1', *TAG,
        '-x265-params', 'colorprim=bt2020:transfer=arib-std-b67:colormatrix=bt2020nc:range=limited:log-level=error']
def run(*a): subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *a], check=True)
# (klip, detik sumber mulai, mulai di video, selesai di video, detik sumber jari menyentuh = mulai berwarna)
STAB = {1178}  # V2: cermin distabilkan ringan (vidstab, perbesar 4%)
SEG = [(1141, 1.30, 0.00, 1.30, 1.95), (1138, 4.55, 1.30, 2.60, 5.20), (1187, 2.50, 2.60, 3.90, 3.15),
       (1181, 5.75, 3.90, 5.20, 6.40), (1178, 1.90, 5.20, 6.50, 2.55), (1189, 2.10, 6.50, TOTAL, 2.75)]
parts = []
for i, (c, s, a, b, sentuh) in enumerate(SEG):
    n = round(b * FPS) - round(a * FPS); out = f'{K}/p{i}.mp4'; parts.append(out); w = sentuh - s
    v = (f"fps={FPS},setsar=1,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,format=yuv420p10le,"
         f"hue=s=0:enable='lt(t,{w:.4f})'")
    if b == TOTAL:  # shot terakhir: blur mulai di AKHIR
        bl = AKHIR - a
        v += (f",split[s][t];[t]gblur=sigma=32,format=yuva420p10le,fade=t=in:st={bl:.3f}:d=1.0:alpha=1[u];"
              f"[s][u]overlay=0:0:format=yuv420p10,format=yuv420p10le")
    if c in STAB:  # pass 1: deteksi goyang pada potongan yang sama
        trf = f'{K}/stab{c}.trf'
        run('-ss', f'{s}', '-i', f'{SRC}/IMG_{c}.MOV', '-frames:v', str(n), '-vf', f"fps={FPS},vidstabdetect=shakiness=5:result={trf}", '-f', 'null', '-')
        v = v.replace(f"fps={FPS},setsar=1,", f"fps={FPS},vidstabtransform=input={trf}:smoothing=30:zoom=4,setsar=1,", 1)
    run('-ss', f'{s}', '-i', f'{SRC}/IMG_{c}.MOV', '-frames:v', str(n), '-filter_complex', f"[0:v]{v}", '-an', *ENC, out)
    print('shot', i + 1, c, n, 'frame, berwarna di frame', round(w * FPS))
# --- teks layar per frame (animasi huruf 0-1,6 dtk; membesar mulai AKHIR) ---
for f in ['layar-lama.html', 'logo.png'] + [x for x in os.listdir('.') if x.endswith('.woff2')]: shutil.copy(f, K)
AW = [f for f in range(NF) if f / FPS < 1.6 or f / FPS >= AKHIR]
js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();
const p=await b.newPage({{viewport:{{width:1080,height:1920}}}});await p.goto('file://'+process.cwd()+'/{K}/layar-lama.html');
await p.evaluate(()=>document.fonts.ready);
for(const f of [{','.join(map(str, AW))},48]){{const t=f/{FPS};await p.evaluate(t=>{{go({{t}});
 const k=t<{AKHIR}?1:1+0.08*(1-Math.pow(1-Math.min((t-{AKHIR})/1.2,1),2));for(const id of ['yes','open'])document.getElementById(id).style.transform='scale('+k+')';}},t);
 await p.screenshot({{path:'{K}/ov/s'+String(f).padStart(4,'0')+'.png',omitBackground:true}});}}await b.close()}})();"""
open(f'{K}/ov.js', 'w').write(js); subprocess.run(['node', f'{K}/ov.js'], check=True)
def conv(f): hlg(f'{K}/ov/s{f:04d}.png', f'{K}/ov/h{f:04d}.png', nit=0.6)  # putih teks ~600 nit (pelajaran story #1)
with Pool(4) as pl: pl.map(conv, sorted(set(AW + [48])))
for f in range(NF):
    dst = f'{K}/ov/f{f:04d}.png'
    if os.path.lexists(dst): os.remove(dst)
    os.symlink(f'h{(f if f in AW else 48):04d}.png', dst)
open(f'{K}/list.txt', 'w').write(''.join(f"file '{os.path.basename(p)}'\n" for p in parts))
run('-f', 'concat', '-safe', '0', '-i', f'{K}/list.txt', '-c', 'copy', f'{K}/gambar0.mp4')
run('-i', f'{K}/gambar0.mp4', '-framerate', str(FPS), '-i', f'{K}/ov/f%04d.png', '-filter_complex',
    '[1:v]scale=out_color_matrix=bt2020:out_range=tv,format=yuva444p10le[o];[0:v][o]overlay=0:0:format=yuv420p10,format=yuv420p10le',
    '-frames:v', str(NF), *ENCF, f'{K}/gambar.mp4')
# --- suara: musik -14 LUFS lalu -35 dB (permintaan Dwi), fade-out 0,5 dtk; cadangan tanpa musik ---
DUR = NF / FPS
run('-i', 'aset/musik-draf.mp3', '-af', f"atrim=0:{DUR},afade=t=out:st={DUR - 0.5}:d=0.5,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,volume=-35dB", '-ar', '48000', f'{K}/musik.wav')
run('-i', f'{K}/gambar.mp4', '-i', f'{K}/musik.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-tag:v', 'hvc1', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', 'output/story-open-ruma-2-v3-musik.mp4')
run('-i', f'{K}/gambar.mp4', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-tag:v', 'hvc1', '-c:a', 'aac', '-b:a', '128k', '-shortest', '-movflags', '+faststart', 'output/story-open-ruma-2-v3-tanpa-musik.mp4')
print('selesai')
