"""Story IG Ruma "Yes We Are OPEN" V10 (ACC Dwi 16 Des 2026; V10: posisi teks opsi C + warna Deep Teal bercahaya putih; V9: musik diturunkan 35 dB; V8: sapuan 1123 hanya orang lewat; V7: orang lewat 1116 diperlambat; V6: baki tanpa alat = 1 rekaman IMG_1116). Warna asli iPhone HDR (HLG) dipertahankan,
teks layar (layar-lama.html) diubah ke HLG lewat hlg.py. Pakai: python3 build.py  -> output/*.mp4"""
import os, subprocess, sys, shutil
from multiprocessing import Pool
from hlg import hlg
if subprocess.run(['python3', '../../.claude/skills/ruma-dental-video/scripts/acc_gate.py', 'check', '.']).returncode: sys.exit('Belum ada ACC')
SRC = '../../aset-drive/story-open-ruma'; K = 'kerja/b'; os.makedirs(K + '/ov', exist_ok=True); os.makedirs('output', exist_ok=True)
FPS = 30; TOTAL = 14.95; NF = round(TOTAL * FPS)
TAG = ['-color_primaries', 'bt2020', '-color_trc', 'arib-std-b67', '-colorspace', 'bt2020nc', '-color_range', 'tv']
ENC = ['-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-pix_fmt', 'yuv420p10le', '-r', '30', *TAG]
ENCF = ['-c:v', 'libx265', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p10le', '-r', '30', '-tag:v', 'hvc1', *TAG,
        '-x265-params', 'colorprim=bt2020:transfer=arib-std-b67:colormatrix=bt2020nc:range=limited:log-level=error']
def run(*a): subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *a], check=True)
# (klip, detik sumber mulai, mulai di video, selesai di video, crop1.3 bawah, zoom pelan, blur mulai (detik di segmen))
SEG = [(1116, 4.77, 0.00, 1.95, 0, 0, None),  # V7: orang lewat (6,27-6,45) diperlambat 0,4x, lihat LAMBAT
       (1118, 0.4, 1.95, 3.25, 0, 1, None),
       (1121, 0.5, 3.25, 146 / 30, 0, 1, None), (1123, 4.45, 146 / 30, 5.20, 0, 0, None),  # V8: sapuan 1123 hanya orang lewat
       (1124, 0.5, 5.20, 6.50, 0, 1, None),
       (1148, 6.0, 6.50, 7.80, 1, 0, None),   # meja kosong -> orang lewat (satu rekaman)
       (1144, 0.5, 7.80, 9.10, 1, 1, None),   # meja camilan
       (1128, 3.65, 9.10, 11.05, 0, 0, None), # ruang praktik -> orang lewat (satu rekaman)
       (1133, 0.2, 11.05, 14.95, 0, 1, 1.95)] # drg. Ainun, lalu blur
LAMBAT = {0: (6.27, 0.4, 13), 4: (4.45, 0.6, 10)}  # segmen ke-: (detik sumber mulai lambat, kecepatan, jumlah frame lambat) -- V7 permintaan Dwi
parts = []
for i, (c, s, a, b, cr, zm, bl) in enumerate(SEG):
    n = round(b * FPS) - round(a * FPS); D = n / FPS; out = f'{K}/p{i}.mp4'; parts.append(out)
    v = f"fps={FPS},setsar=1"
    if cr: v += ",crop=iw/1.3:ih/1.3:(iw-iw/1.3)/2:ih-ih/1.3"
    v += ",scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"
    if zm: v += f",scale=w='2*trunc(540*(1+0.04*t/{D}))':h='2*trunc(960*(1+0.04*t/{D}))':eval=frame,crop=1080:1920"
    v += ",format=yuv420p10le"
    if bl is not None:
        v += (f",split[s][t];[t]gblur=sigma=32,format=yuva420p10le,fade=t=in:st={bl}:d=1.0:alpha=1[u];"
              f"[s][u]overlay=0:0:format=yuv420p10,format=yuv420p10le")
    if i in LAMBAT:  # bagian normal lalu bagian diperlambat (frame sisipan halus), digabung jadi satu shot
        sl, kc, nl = LAMBAT[i]; nn = n - nl
        if nn <= 0:  # seluruh shot diperlambat
            run('-ss', f'{s}', '-i', f'{SRC}/IMG_{c}.MOV', '-filter_complex',
                f"[0:v]setpts=PTS/{kc},minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc,{v}", '-frames:v', str(n), '-an', *ENC, out)
        else: run('-ss', f'{s}', '-i', f'{SRC}/IMG_{c}.MOV', '-filter_complex',
            f"[0:v]split[x][y];[x]trim=0:{sl - s:.4f},setpts=PTS-STARTPTS,{v},trim=end_frame={nn}[a];"
            f"[y]trim={sl - s:.4f},setpts=(PTS-STARTPTS)/{kc},minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc,{v},trim=end_frame={nl}[b];[a][b]concat=n=2:v=1:a=0",
            '-frames:v', str(n), '-an', *ENC, out)
    else:
        run('-ss', f'{s}', '-i', f'{SRC}/IMG_{c}.MOV', '-frames:v', str(n), '-filter_complex', f"[0:v]{v}", '-an', *ENC, out)
    print('shot', i + 1, c, n, 'frame')
# --- teks layar per frame (animasi huruf 0-1,6 dtk; membesar 13,0-14,95 dtk) ---
for f in ['layar-lama.html', 'logo.png'] + [x for x in os.listdir('.') if x.endswith('.woff2')]: shutil.copy(f, K)
AW = [f for f in range(NF) if f / FPS < 1.6 or f / FPS >= 13.0]
js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();
const p=await b.newPage({{viewport:{{width:1080,height:1920}}}});await p.goto('file://'+process.cwd()+'/{K}/layar-lama.html');
await p.evaluate(()=>document.fonts.ready);
for(const f of [{','.join(map(str, AW))},48]){{const t=f/{FPS};await p.evaluate(t=>{{go({{t}});
 const k=t<13?1:1+0.08*(1-Math.pow(1-Math.min((t-13)/1.2,1),2));for(const id of ['yes','open'])document.getElementById(id).style.transform='scale('+k+')';}},t);
 await p.screenshot({{path:'{K}/ov/s'+String(f).padStart(4,'0')+'.png',omitBackground:true}});}}await b.close()}})();"""
open(f'{K}/ov.js', 'w').write(js); subprocess.run(['node', f'{K}/ov.js'], check=True)
def conv(f): hlg(f'{K}/ov/s{f:04d}.png', f'{K}/ov/h{f:04d}.png', nit=0.6)  # putih teks ~600 nit = setara bagian paling terang footage
with Pool(4) as pl: pl.map(conv, sorted(set(AW + [48])))
for f in range(NF):
    dst = f'{K}/ov/f{f:04d}.png'
    if os.path.lexists(dst): os.remove(dst)
    os.symlink(f'h{(f if f in AW else 48):04d}.png', dst)
# --- gabung + teks ---
open(f'{K}/list.txt', 'w').write(''.join(f"file '{os.path.basename(p)}'\n" for p in parts))
run('-f', 'concat', '-safe', '0', '-i', f'{K}/list.txt', '-c', 'copy', f'{K}/gambar0.mp4')
run('-i', f'{K}/gambar0.mp4', '-framerate', str(FPS), '-i', f'{K}/ov/f%04d.png', '-filter_complex',
    '[1:v]scale=out_color_matrix=bt2020:out_range=tv,format=yuva444p10le[o];[0:v][o]overlay=0:0:format=yuv420p10,format=yuv420p10le',
    '-frames:v', str(NF), *ENCF, f'{K}/gambar.mp4')
# --- suara: musik (fade-out 0,5 dtk) -14 LUFS; cadangan tanpa musik = senyap ---
DUR = NF / FPS
run('-i', 'aset/musik-draf.mp3', '-af', f"atrim=0:{DUR},afade=t=out:st={DUR - 0.5}:d=0.5,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,volume=-35dB", '-ar', '48000', f'{K}/musik.wav')
run('-i', f'{K}/gambar.mp4', '-i', f'{K}/musik.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-tag:v', 'hvc1', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', 'output/story-open-ruma-v10-musik.mp4')
run('-i', f'{K}/gambar.mp4', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-tag:v', 'hvc1', '-c:a', 'aac', '-b:a', '128k', '-shortest', '-movflags', '+faststart', 'output/story-open-ruma-v10-tanpa-musik.mp4')
print('selesai')
