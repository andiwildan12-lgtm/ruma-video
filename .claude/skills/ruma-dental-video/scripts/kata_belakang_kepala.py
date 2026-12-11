"""Uji gaya reel referensi (plek) pada rekaman mentah Ruma (bahan/VID_20261125_163329.mp4).

Tempo dan unsur mengikuti reel @viashaan (9,3 dtk, dibedah per 0,4 dtk):
- SEMUA ucapan tampil kata per kata tepat saat diucapkan (rail), bertumpuk rata kiri,
  campur Montserrat tebal + serif miring; kata masuk skala 1,12 -> 1 + pudar 0,18 dtk
  (pola "Editorial Emphasis" heygen-com/hyperframes, skill captions-overlay).
- Jawaban = satu kata besar DI BELAKANG kepala (embed), jarang dan berjarak.
- Momen grafis: pelacak wajah + label mono + latar gelap (hitungan), kilat matte
  (siluet), latar polos + garis lengkung di belakang badan ("kenapa?"), braket rahang
  + latar gelap ("dicabut"), kotak putus-putus di subtitle alasan.
GAYA PILIHAN, bukan bawaan (SKILL.md 10f). Contoh asli: uji 12 Des 2026, rekaman 25 Nov 2026.
Untuk footage lain: ganti SRC/OUT, CUT_*, dan isi QB/COUNT/KENAPA/REASON/JAW dengan waktu ucapan
dari transkrip per kata (faster-whisper large-v3-turbo). Kebutuhan: lihat references/gaya-kata-belakang-kepala.md.
Jalankan dari folder proyek: .venv/bin/python produksi/render3.py            (render penuh)
                             .venv/bin/python produksi/render3.py 4.9 19.6   (pratinjau frame)
"""
import subprocess, sys, os
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import mediapipe as mp
from mediapipe.tasks import python as mpt
from mediapipe.tasks.python import vision

SRC = "bahan/VID_20261125_163329.mp4"
OUT = "out/uji-gaya-reel-ruma-mentah-v4.mp4"
TMP = "produksi/video_tmp3.mp4"
CUT_A, CUT_B, END = 28.6, 29.9, 39.3
GAP = CUT_B - CUT_A
FPS, W, H = 30, 1080, 1920
LX, MAXW = 96, 860            # rail rata kiri, kanan maks 956 (< 960 area aman)
EX = 520                      # tengah kata embed
DEEP, TURQ, GREY, WHITE, MINT = (53, 75, 73), (40, 205, 189), (84, 102, 93), (255, 255, 255), (232, 248, 246)

F = "produksi/font/"
fnt = lambda n, s: ImageFont.truetype(F + n, max(8, int(s)))
M7 = lambda s: fnt("Montserrat-700.ttf", s)
M8 = lambda s: fnt("Montserrat-800.ttf", s)
SERIF = lambda s: fnt("InstrumentSerif-Italic.ttf", s)
MONO = lambda s: ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", int(s), index=0)

def ease(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3

def src_t(t):
    return t if t < CUT_A else t + GAP

def lerp(c1, c2, k):
    return tuple(int(a + (b - a) * k) for a, b in zip(c1, c2))

def win(s, t0, t1, fi=0.18, fo=0.08):
    if s < t0 or s >= t1: return 0.0
    a = ease((s - t0) / fi)
    if s > t1 - fo: a *= 1 - ease((s - (t1 - fo)) / fo)
    return a

# ---------- naskah (waktu sumber, whisper large-v3-turbo; "Flush"=floss, "Disabut"=dicabut) ----------
# blok: (baris [(kata, waktu, gaya b/s, tag opsi)], indeks jawaban, waktu jawaban, kata embed)
QB = [
    ([[("sikat", 1.92, "b", None), ("gigi", 2.60, "s", None)],
      [("manual", 3.00, "b", 0), ("atau", 3.34, "s", None), ("elektrik?", 3.76, "b", 1)]], 1, 4.44, "elektrik."),
    ([[("dental", 5.20, "b", 0), ("floss", 5.54, "b", 0)],
      [("atau", 5.94, "s", None), ("water", 6.22, "b", 1), ("flosser?", 6.48, "b", 1)]], 0, 7.28, "dental floss."),
    ([[("coffee", 8.60, "b", 0), ("atau", 9.22, "s", None), ("teh?", 9.56, "b", 1)]], 1, 10.52, "teh."),
    ([[("floss", 12.02, "s", None)],
      [("sebelum", 12.34, "b", 0), ("sikat", 12.98, "b", 0), ("gigi", 13.18, "b", 0)],
      [("atau", 13.60, "s", None), ("sesudah", 13.88, "b", 1), ("sikat", 14.28, "b", 1), ("gigi?", 14.50, "b", 1)]], 0, 15.18, "sebelum."),
    ([[("gigi", 16.74, "b", None), ("bungsu", 17.06, "s", None)],
      [("dipertahankan", 17.52, "b", 0)],
      [("atau", 18.80, "s", None), ("dicabut?", 19.14, "b", 1)]], 1, 20.50, "dicabut."),
    ([[("obat", 30.00, "b", None), ("kumur?", 30.66, "s", None)],
      [("yes", 31.26, "b", 0), ("atau", 31.78, "s", None), ("no?", 32.16, "b", 1)]], 0, 33.26, "yes."),
    ([[("kalau", 34.44, "b", None), ("kerja", 34.88, "b", None), ("weekend", 35.38, "s", None)],
      [("suka", 35.72, "b", 0), ("atau", 36.12, "s", None), ("tidak?", 36.32, "b", 1)]], 1, 37.78, "no."),
]
STARTS = [b[0][0][0][1] for b in QB]
COUNT = [("1", 0.00, 0.40), ("2", 0.40, 0.90), ("3", 0.90, 1.55)]
FLASH = (1.55, 1.90)
KENAPA = (21.62, 22.64)
REASON = [[("karena", 22.64, 0), ("sebagian", 23.16, 0), ("besar", 23.74, 0), ("orang", 24.24, 0)],
          [("ruang", 25.02, 1), ("untuk", 26.62, 0), ("tumbuh", 26.88, 0)],
          [("gigi", 27.22, 0), ("bungsunya", 27.48, 0), ("tidak", 27.82, 1), ("cukup.", 28.02, 1)]]
REASON_END = 28.60
JAW = (19.14, 21.62)

def embed_end(i):
    if i == 4: return KENAPA[0]
    if i == len(QB) - 1: return END + 1
    return STARTS[i + 1] - 0.04

def dim_amount(s):
    a = win(s, 0.0, FLASH[0], 0.01, 0.05) * 0.62
    b = win(s, JAW[0], JAW[1], 0.25, 0.15) * 0.55
    return max(a, b)

# ---------- rail: kata per kata ----------
def draw_word(d, x, base_y, txt, style, size, p, col, alpha):
    sc = 1 + 0.12 * (1 - p)
    f = M8(size * sc) if style == "b" else SERIF(size * 1.12 * sc)
    d.text((x, base_y), txt, font=f, fill=col + (int(255 * alpha * p),), anchor="ls")

def rail(s, d, dim):
    col = lerp(DEEP, WHITE, dim / 0.55 if dim else 0)
    for i, (lines, ans, ta, _) in enumerate(QB):
        t0, t_out = lines[0][0][1], ta + 0.45
        A = win(s, t0, min(t_out, embed_end(i)), 0.01, 0.12)
        if not A: continue
        size = 84
        wid = lambda w, st, sz: d.textlength(w, font=M8(sz) if st == "b" else SERIF(sz * 1.12))
        maxl = max(sum(wid(w, st, size) for w, _, st, _ in ln) + 22 * (len(ln) - 1) for ln in lines)
        size *= min(1.0, MAXW / maxl)
        lh = size * 1.12
        y = 540 - (len(lines) - 1) * lh * 0.5
        for ln in lines:
            x = LX
            for w, tw, st, tag in ln:
                ww = wid(w, st, size)
                if s >= tw:
                    p = ease((s - tw) / 0.18)
                    a = A
                    if tag is not None and s >= ta:
                        u = ease((s - ta) / 0.22)
                        if tag == ans:
                            d.rectangle([x, y + 14, x + ww * u, y + 22], fill=TURQ + (int(255 * A),))
                        else:
                            a *= 1 - 0.7 * u
                            d.line([(x - 4, y - size * 0.32), (x - 4 + (ww + 8) * u, y - size * 0.32)],
                                   fill=col + (int(200 * A),), width=5)
                    draw_word(d, x, y, w, st, size, p, col, a)
                x += ww + 22
            y += lh

# ---------- embed: kata besar di belakang kepala ----------
def embed_text(d, s, txt, t0, t1, col, size=270, top=590):
    a = win(s, t0, t1, 0.2, 0.1)
    if not a: return
    p = ease((s - t0) / 0.2)
    f = SERIF(size)
    while d.textlength(txt, font=f) > 820 and size > 120:
        size -= 10; f = SERIF(size)
    f = SERIF(size * (1 + 0.12 * (1 - p)))
    w = d.textlength(txt, font=f)
    d.text((EX - w / 2, top), txt, font=f, fill=col + (int(240 * a),))

def behind(s, d, dim, face):
    col = lerp(DEEP, WHITE, dim / 0.55 if dim else 0)
    for i, (lines, ans, ta, big) in enumerate(QB):
        embed_text(d, s, big, ta + 0.35, embed_end(i), col)
    embed_text(d, s, "kenapa?", KENAPA[0] + 0.04, KENAPA[1], DEEP)
    # hitungan 1-2-3: angka tebal di kanan atas wajah (seperti "10x" referensi)
    for n, t0, t1 in COUNT:
        a = win(s, t0, t1, 0.08, 0.04)
        if a and face is not None:
            p = ease((s - t0) / 0.15)
            f = M8(300 * (1 + 0.12 * (1 - p)))
            w = d.textlength(n, font=f)
            x = min(face[2] + 40, 955 - w)
            d.text((x, face[1] - 260), n, font=f, fill=WHITE + (int(255 * a),))

def swoosh(s, d):
    a = win(s, KENAPA[0], KENAPA[1], 0.01, 0.1)
    if not a: return
    p = ease((s - KENAPA[0]) / 0.5)
    pts = []
    P = [(-80, 1180), (240, 420), (860, 1060), (1160, 520)]
    for k in range(int(80 * p) + 1):
        u = k / 80
        x = sum(c * (1 - u) ** (3 - j) * u ** j * [1, 3, 3, 1][j] for j, (c, _) in enumerate(P))
        y = sum(c * (1 - u) ** (3 - j) * u ** j * [1, 3, 3, 1][j] for j, (_, c) in enumerate(P))
        pts.append((x, y))
    if len(pts) > 1:
        d.line(pts, fill=TURQ + (int(255 * a),), width=34, joint="curve")

# ---------- depan: pelacak, subtitle alasan ----------
def corners(d, box, c, L=38, wdt=5):
    x0, y0, x1, y1 = box
    for cx, cy, sx, sy in [(x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)]:
        d.line([(cx, cy), (cx + sx * L, cy)], fill=c, width=wdt)
        d.line([(cx, cy), (cx, cy + sy * L)], fill=c, width=wdt)

def tracker(s, d, face, conf, jaw):
    a = win(s, 0.0, FLASH[0], 0.01, 0.05)
    if a and face is not None:
        pad = 24 + (1 - ease(s / 0.3)) * 40
        b = (face[0] - pad, face[1] - pad, face[2] + pad, face[3] + pad)
        c = WHITE + (int(255 * a),)
        corners(d, b, c)
        f = MONO(24)
        cx, cy = (face[0] + face[2]) / 2 / W, (face[1] + face[3]) / 2 / H
        d.text((b[0], b[3] + 14), f"wajah {conf:.2f}", font=f, fill=c)
        d.text((b[0], b[3] + 44), f"x {cx:.3f}  y {cy:.3f}", font=f, fill=c)
    a = win(s, JAW[0], JAW[1], 0.25, 0.15)
    if a and jaw is not None:
        pad = 20 + (1 - ease((s - JAW[0]) / 0.3)) * 50
        b = (jaw[0] - pad, jaw[1] - pad, jaw[2] + pad, jaw[3] + pad)
        c = WHITE + (int(255 * a),)
        corners(d, b, c)
        f = MONO(24)
        cx, cy = (jaw[0] + jaw[2]) / 2 / W, (jaw[1] + jaw[3]) / 2 / H
        d.text((b[0], b[3] + 14), "gigi bungsu", font=f, fill=c)
        d.text((b[0], b[3] + 44), f"x {cx:.3f}  y {cy:.3f}", font=f, fill=c)

def dashed_rrect(d, box, c, dash=18, gap=12, r=24, w=4):
    x0, y0, x1, y1 = box
    segs = [((x0 + r, y0), (x1 - r, y0)), ((x1, y0 + r), (x1, y1 - r)), ((x1 - r, y1), (x0 + r, y1)), ((x0, y1 - r), (x0, y0 + r))]
    for (ax, ay), (bx, by) in segs:
        L = ((bx - ax) ** 2 + (by - ay) ** 2) ** 0.5
        n = 0.0
        while n < L:
            e = min(n + dash, L)
            d.line([(ax + (bx - ax) * n / L, ay + (by - ay) * n / L), (ax + (bx - ax) * e / L, ay + (by - ay) * e / L)], fill=c, width=w)
            n += dash + gap
    for cx, cy, st in [(x0 + r, y0 + r, 180), (x1 - r, y0 + r, 270), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90)]:
        d.arc([cx - r, cy - r, cx + r, cy + r], st, st + 90, fill=c, width=w)

def reason(s, d):
    for li, ln in enumerate(REASON):
        t0 = ln[0][1]
        t1 = REASON[li + 1][0][1] if li + 1 < len(REASON) else REASON_END
        A = win(s, t0, t1, 0.01, 0.08)
        if not A: continue
        f = M7(54)
        vis = [(w, tw, k) for w, tw, k in ln if s >= tw]
        ws = [d.textlength(w, font=f) for w, _, _ in vis]
        tot = sum(ws) + 16 * (len(ws) - 1)
        full = sum(d.textlength(w, font=f) for w, _, _ in ln) + 16 * (len(ln) - 1)
        x0 = 480 - full / 2
        y0 = 1400
        d.rounded_rectangle([x0 - 28, y0 - 18, x0 + tot + 28, y0 + 76], 18, fill=WHITE + (int(245 * A),))
        dp = ease((s - t0) / 0.3)
        dashed_rrect(d, (x0 - 52, y0 - 42, x0 - 52 + (full + 104) * max(dp, 0.02), y0 + 100), WHITE + (int(230 * A),))
        x = x0
        for (w, tw, k), ww in zip(vis, ws):
            p = ease((s - tw) / 0.18)
            if k:
                d.rounded_rectangle([x - 6, y0 - 4, x + ww + 6, y0 + 64], 10, fill=TURQ + (int(255 * A * p),))
            sz = 54 * (1 + 0.12 * (1 - p))
            d.text((x, y0 + 52), w, font=M7(sz), fill=DEEP + (int(255 * A * p),), anchor="ls")
            x += ww + 16

def zoom_at(s):
    k = sum(1 for t in STARTS if s >= t)
    base = 1.0 if k % 2 == 0 else 1.07
    start = max([t for t in STARTS if s >= t] or [0])
    return base + 0.012 * (s - start)

def main():
    seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
        base_options=mpt.BaseOptions(model_asset_path="produksi/model/selfie_multiclass.tflite"),
        running_mode=vision.RunningMode.VIDEO, output_confidence_masks=True))
    vf = (f"[0:v]trim=0:{CUT_A},setpts=PTS-STARTPTS[a];[0:v]trim={CUT_B}:{END},setpts=PTS-STARTPTS[b];"
          f"[a][b]concat=n=2:v=1,fps={FPS},eq=contrast=1.04:saturation=0.95:brightness=0.012[v]")
    rd = subprocess.Popen(["ffmpeg", "-v", "error", "-i", SRC, "-filter_complex", vf, "-map", "[v]",
                           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, stdin=subprocess.DEVNULL)
    wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "medium",
                           "-pix_fmt", "yuv420p", TMP], stdin=subprocess.PIPE)
    logo = Image.open("../../.claude/skills/ruma-dental-video/assets/penutup/logo.png").convert("RGBA")
    logo = logo.resize((int(logo.width * 72 / logo.height), 72), Image.LANCZOS)
    sh = Image.new("RGBA", (logo.width + 40, 112), (0, 0, 0, 0))
    sh.alpha_composite(Image.merge("RGBA", (*[Image.new("L", logo.size, 0)] * 3, logo.getchannel("A").point(lambda v: v * 0.35))), (20, 22))
    sh = sh.filter(ImageFilter.GaussianBlur(6))
    prev, pz, jaw_s, face_s, conf, i = None, 1.0, None, None, 0.0, 0
    FS = W * H * 3
    PREV = {int(round(float(x) * FPS)) for x in sys.argv[1:]}
    while True:
        raw = rd.stdout.read(FS)
        if len(raw) < FS: break
        fr = np.frombuffer(raw, np.uint8).reshape(H, W, 3)
        t = i / FPS
        s = src_t(t)
        if PREV and not any(0 <= k - i <= 3 for k in PREV):
            i += 1
            if i > max(PREV): break
            continue
        z = zoom_at(s)
        cw, ch = W / z, H / z
        x0 = min(max(W / 2 - cw / 2, 0), W - cw); y0 = min(max(940 - ch / 2, 0), H - ch)
        img = cv2.resize(np.ascontiguousarray(fr[int(y0):int(y0 + ch), int(x0):int(x0 + cw)]), (W, H), interpolation=cv2.INTER_LANCZOS4) if z > 1.001 else np.ascontiguousarray(fr)
        small = cv2.resize(img, (540, 960))
        res = seg.segment_for_video(mp.Image(image_format=mp.ImageFormat.SRGB, data=small), int(t * 1000))
        person = cv2.resize(np.squeeze(1.0 - res.confidence_masks[0].numpy_view()), (W, H))
        if prev is None or abs(z - pz) > 0.02: prev = person
        else: prev = 0.55 * person + 0.45 * prev
        pz = z
        m = cv2.GaussianBlur(np.clip((prev - 0.35) / 0.3, 0, 1), (0, 0), 2.5)
        fm = np.squeeze(res.confidence_masks[3].numpy_view())
        ys, xs = np.nonzero(fm > 0.5)
        if len(xs) > 30:
            fx0, fy0, fx1, fy1 = np.array([xs.min(), ys.min(), xs.max(), ys.max()], float) * 2
            fh, fw = fy1 - fy0, fx1 - fx0
            fb = np.array([fx0, fy0, fx1, fy1])
            jb = np.array([fx0 - 0.12 * fw, fy1 - 0.05 * fh, fx1 + 0.12 * fw, fy1 + 0.95 * fh])
            face_s = fb if face_s is None else 0.7 * face_s + 0.3 * fb
            jaw_s = jb if jaw_s is None else 0.7 * jaw_s + 0.3 * jb
            conf = 0.8 * conf + 0.2 * float(fm[fm > 0.5].mean()) if conf else float(fm[fm > 0.5].mean())

        dim = dim_amount(s)
        flash = FLASH[0] <= s < FLASH[1]
        mintbg = KENAPA[0] <= s < KENAPA[1]
        if flash:
            base = Image.new("RGBA", (W, H), DEEP + (255,))
        elif mintbg:
            base = Image.new("RGBA", (W, H), MINT + (255,))
        else:
            bg = img.astype(np.float32) * (1 - dim)
            base = Image.fromarray(bg.astype(np.uint8)).convert("RGBA")
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dl = ImageDraw.Draw(lay)
        if not flash:
            swoosh(s, dl)
            behind(s, dl, dim, face_s)
        base.alpha_composite(lay)
        alpha = Image.fromarray((m * 255).astype(np.uint8))
        if flash:
            fg = Image.new("RGBA", (W, H), MINT + (255,))
        else:
            fg = Image.fromarray(img).convert("RGBA")
        fg.putalpha(alpha)
        base.alpha_composite(fg)
        top = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dt = ImageDraw.Draw(top)
        if not flash:
            rail(s, dt, dim)
            tracker(s, dt, face_s, conf, jaw_s)
            reason(s, dt)
        base.alpha_composite(top)
        base.alpha_composite(sh, (52, 240))
        base.alpha_composite(logo, (72, 262))
        if PREV:
            if i in PREV: base.convert("RGB").resize((540, 960)).save(f"produksi/pratinjau/r3_{t:05.2f}.jpg")
        else:
            wr.stdin.write(np.array(base.convert("RGB")).tobytes())
        if i % 150 == 0: print("frame", i, flush=True)
        i += 1
    wr.stdin.close(); wr.wait(); rd.stdout.close(); rd.kill(); rd.wait()
    if PREV:
        os.remove(TMP); print("pratinjau selesai"); return
    af = (f"[1:a]atrim=0:{CUT_A},asetpts=PTS-STARTPTS,afade=out:st={CUT_A-0.06}:d=0.06[a];"
          f"[1:a]atrim={CUT_B}:{END},asetpts=PTS-STARTPTS,afade=in:d=0.06,afade=out:st={END-CUT_B-0.3}:d=0.3[b];"
          f"[a][b]concat=n=2:v=0:a=1,aresample=async=1:first_pts=0[aud]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", TMP, "-i", SRC, "-filter_complex", af,
                    "-map", "0:v", "-map", "[aud]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", "-shortest", OUT], check=True)
    print("selesai", OUT, i, "frame")

if __name__ == "__main__":
    main()
