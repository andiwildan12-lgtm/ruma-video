# Gaya "kata di belakang kepala" (gaya pilihan Ruma)

Disukai Dir 12 Des 2026 ("Sudah bagus… saya suka"). **Ini salah satu pilihan gaya video Ruma, bukan gaya bawaan.** Video Ruma lain tetap memakai gaya label standar (`aturan-berlaku.md` §2) kecuali gaya ini dipilih di rancangan.

## Asal
- Referensi: reel Instagram @viashaan "How Claude edits my videos" (9,3 detik), dibedah per 0,4 detik.
- Uji: rekaman mentah Ruma 25 Nov 2026 (staf berseragam awan, format "pilih satu" 7 pertanyaan), 38 detik.
- Aturan caption: `captions-overlay-heygen/` (heygen-com/hyperframes, Apache 2.0): setiap ucapan = drop / rail / embed; embed jarang dan berjarak.

## Cocok untuk
Rekaman bicara satu orang, kamera diam, **ada dinding polos di atas kepala** (tempat teks bertumpuk). Format tanya-jawab cepat, "pilih satu", mitos/fakta, jawaban satu kata. Tidak cocok untuk rekaman tindakan, banyak orang, kamera bergerak, atau latar ramai.

## Unsur (tempo ikut referensi, bukan dipercepat)
1. **Rail kata per kata:** setiap kata muncul tepat saat diucapkan, bertumpuk rata kiri di atas kepala (x 96, lebar maks 860). Montserrat 800 untuk kata biasa, serif miring (Instrument Serif Italic) untuk kata penghubung/penekanan. Masuk: skala 1,12 → 1 + pudar dalam 0,18 dtk. Teks Deep Teal di dinding terang; berubah putih saat latar digelapkan.
2. **Pilihan dijawab:** opsi yang tidak dipilih dicoret + pudar 30 %, opsi terpilih digaris bawah Turquoise.
3. **Embed:** jawaban jadi satu kata serif besar (±270 px) **di belakang kepala** (segmentasi orang mediapipe selfie_multiclass), muncul 0,35 dtk setelah jawaban terucap, rail menghilang. Maksimal satu embed per pertanyaan.
4. **Momen grafis tiap ±1,5–3 dtk (dipakai seperlunya):**
   - pembuka: latar digelapkan, kotak pelacak wajah + label mono kecil (angka dari pelacakan asli, bukan karangan), angka hitungan besar di samping wajah;
   - kilat siluet 0,35 dtk (latar Deep Teal, orang Mint White);
   - latar Mint polos + garis lengkung Turquoise digambar di belakang badan (untuk "kenapa?");
   - braket di area mulut/rahang + latar gelap saat membahas bagian gigi tertentu;
   - subtitle alasan memakai label Ruma (kotak putih, kata kunci blok Turquoise) yang tumbuh per kata, dalam kotak garis putus-putus.
5. Logo Ruma kiri atas (72, 262), punch-in 1,0 ↔ 1,07 bergantian per pertanyaan, suara asli tanpa musik, jeda kosong dibuang.

## Yang tetap berlaku
Rancangan berversi + ACC (§15), penutup 4 detik, area aman (`cek_area_aman.py`), audit sinkron 2×, klaim klinis dari ucapan narasumber ditandai "perlu cek dokter", privasi pasien, tanpa menyebut UPG. Kata di layar = ucapan asli dari transkrip (salah dengar whisper dibetulkan, mis. "flush" → floss).

## Cara membuat
Skrip: `scripts/kata_belakang_kepala.py` (Python + PIL + OpenCV + mediapipe, ffmpeg). Kebutuhan di folder proyek:
- `.venv` dengan `mediapipe opencv-python-headless numpy pillow`;
- `produksi/model/selfie_multiclass.tflite` (unduh dari storage.googleapis.com/mediapipe-models, image_segmenter/selfie_multiclass_256x256);
- `produksi/font/`: Montserrat-700/800.ttf, InstrumentSerif-Italic.ttf; font mono Menlo (macOS; di Linux ganti DejaVu Sans Mono);
- logo dari `assets/penutup/logo.png` (sesuaikan jalur di skrip).
Langkah: transkrip per kata → isi naskah blok di skrip → pratinjau beberapa detik (`render3.py 4.9 19.6`) → cek teks tidak menabrak logo dan kata embed tertutup sebagian oleh kepala → render penuh → cek area aman.
