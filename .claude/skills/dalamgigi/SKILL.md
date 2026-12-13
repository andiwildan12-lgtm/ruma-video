---
name: dalamgigi
description: Semua tentang akun TOFU @dalamgigi (Instagram + TikTok) milik Klinik Gigi Ruma Dental, Makassar. Gunakan SETIAP KALI Pak Dir atau staf menyebut Dalam Gigi, @dalamgigi, konten TOFU Ruma, konten edukasi gigi 3D, video "Kenapa/Gimana/Bayangin", sampul/caption/jadwal unggah akun ini, atau meminta konten berikutnya (#02, #03, …). Berisi identitas akun, aturan isi, formula video, gaya visual, sampul, caption, alur kerja, rencana 9 konten, log unggahan, arsip SOP unggah otomatis (tidak dipakai sejak 20 Nov 2026: Claude tidak mengunggah, video dikirim di chat), serta evaluasi & target performa, supaya konten baru bisa langsung dikerjakan tanpa mengulang diskusi.
---

# Akun @dalamgigi

Sapaan mengikuti **Peran pengguna** di CLAUDE.md (pemilik disapa "Dir"/"Pak Dir", staf disapa dengan namanya; "Pak Dir" di skill ini = pemilik). Bahasa Indonesia tegas dan praktis. Kritis, audit sendiri sebelum mengirim.

Strategi besar akun (tujuan, kanal, cara menang, fase): **`references/social-strategy.md`**. Siapa penontonnya (segmen, mitos, bank bahasa): **`references/audience.md`**. Baca keduanya sebelum merencanakan konten.

## 00. ALUR BERLAKU SEKARANG [DISEPAKATI Pak Dir 20 Nov 2026: menggantikan alur otomatis di bagian 12, 14b, 15 bila bertentangan]
1. **Tanpa jadwal tayang tetap (keputusan Pak Dir 10 Des 2026, menggantikan "tanggal ganjil 19.00" dan "selang 1 hari"):** Pak Dir mengunggah kapan saja (bisa 1×/hari, 2 hari sekali, atau 2×/hari). Konten dibuat sebagai **stok**, bukan per tanggal: di log, naskah, caption, dan laporan **jangan tulis "rencana tayang <tanggal>"**, cukup "stok, jadi <tanggal>". Topik berikutnya: request komentar yang lolos uji value dulu, lalu daftar topik cadangan. Karena urutan unggah acak, **tiap video harus berdiri sendiri** (tanpa nomor di layar, tanpa "seperti video kemarin").
2. **Video tidak lewat Google Drive.** Dikirim ke Pak Dir di chat; **Pak Dir mengunggah sendiri ke Instagram.** Claude TIDAK memposting Reel.
3. Jadwal otomatis yang **masih aktif** (chat "Audit akun dan upload otomatis"): balas komentar tgl ganjil 20.22 (`trig_01TnPm9nDRoJYfowrQurgcZY`; request topik → papan status Drive) dan laporan mingguan Senin 07.35 (`trig_015b45txWH6yDG6PUv3nFFNR`). **Dimatikan 20 Nov:** posting otomatis (`trig_01Y5Drz2z5yXBaVX7W2Rx12a`) dan paket naskah mingguan (`trig_01RVnpTZLs6KoojaJQKqn7UA`). Pengingat pagi 08.33 tgl ganjil (`trig_01HMF5MWDpTMx9UFZKA3cdkr`) **dimatikan 10 Des** (tidak ada jadwal tayang lagi).

**Ritme terbaru [Keputusan Dir 7 Des 2026]:** unggah **1 Reel setiap hari** (bukan lagi selang 1 hari), diunggah Dir sendiri ±18.00–20.00 WITA. Cek komentar otomatis tiap hari 21.07 WITA (`trig_01TnPm9nDRoJYfowrQurgcZY`). Target mingguan (bagian 14a) dibaca untuk ±7 Reel/minggu.

## 0. SINKRON ANTAR-CHAT [WAJIB, Pak Dir 20 Nov 2026]
Pak Dir tidak mau menjadi "penghubung" antar-chat. Setiap chat yang mengerjakan @dalamgigi, **sebelum mulai kerja**:
1. `git pull origin main` dulu supaya memakai versi skill terbaru. **Jangan menggabungkan cabang lain** (cabang `claude/*` dan `usulan/*` bisa milik staf; usulan staf hanya masuk lewat tinjauan Dir).
2. Baca **papan status di Drive: `Dalam Gigi/STATUS-dalamgigi.md` (selalu ambil file TERBARU dengan nama ini; versi lama dibuang ke sampah karena konektor tidak bisa menimpa isi file)** (stok, jadwal tayang, menunggu ACC, siapa mengerjakan apa).
3. Setiap selesai satu langkah (naskah, render, unggah, tayang): **perbarui papan status Drive + log skill**, commit & push. **Commit/push ke `main` hanya di sesi Dir**; di sesi staf, perubahan skill/log disimpan sebagai usulan di cabang `usulan/<nama-staf>-<topik>` (CLAUDE.md, Peran pengguna).
4. Jangan menggarap topik/nomor yang di papan status sudah dipegang chat lain.

Skill pendamping (wajib dibaca bersama):
- `produksi-video-klinik` → teknik render 3D, narasi ElevenLabs, SFX, **Gerbang Audit 4 Lapis + QC otomatis**, teks kinetik, motion blur, paket kirim, sampul.
- `ruma-dental-video` → identitas brand Ruma (warna, logo, suara Ricky, aturan iklan kesehatan).

---

## 1. Identitas Akun [DISEPAKATI]

| Unsur | Isi |
|---|---|
| Handle | `@dalamgigi` (Instagram + TikTok) |
| Nama tampilan | Dalam Gigi |
| Jenis akun IG | Kreator (kategori Kreator digital / Pendidikan) |
| Foto profil | Geraham 3D putih + tanda tanya mint di latar teal gelap (`ruma-dental-video/assets/profil-B-gigi-tanya.png`) |
| Bio | `Hal-hal kecil soal gigi yang jarang dibahas 🦷` / `Dijelasin simpel, tanpa ribet` / `oleh Klinik Gigi Ruma Dental · Makassar` |
| Platform utama | Instagram (agar penonton bisa di-retarget iklan Meta Ruma, filter lokasi Makassar); unggah ulang ke TikTok |
| Fungsi | **TOFU murni**: Ruma dikenal dan diingat lewat edukasi |

## 1b. Pegangan Utama: Value Dulu, Baru Konten [DISEPAKATI 16 Nov 2026]

Sumber: prinsip "Before you create content, understand your value first" (dibagikan Pak Dir). Konten adalah wujud value akun. Tanpa value yang jelas, konten hanya ikut tren dan penonton tidak paham kenapa harus mengikuti akun ini.

**Value @dalamgigi (satu kalimat):**
> Membuat yang tidak terlihat di dalam mulut jadi kelihatan dan masuk akal. Dijelaskan dengan cara berpikir dokter gigi, akurat, dan langsung bisa dipraktikkan.

| Pertanyaan | Jawaban @dalamgigi |
|---|---|
| Apa yang kita kuasai? | Pengetahuan klinis dokter gigi: proses di dalam gigi, gusi, dan rahang yang tidak dilihat pasien. |
| Masalah apa yang kita bantu selesaikan? | Orang baru sadar ada masalah saat sudah sakit, percaya mitos, atau tahu anjurannya tapi tidak tahu caranya. |
| Kenapa ini bernilai? | Dijelaskan dokter gigi (bukan konten asal), divisualkan 3D supaya langsung paham, selalu ada cara praktis, tanpa menakut-nakuti dan tanpa jualan. |

**Yang ditunjukkan bukan sekadar tips, tapi cara berpikir dokter gigi:** sebab → proses yang tidak terlihat → akibat → cara mencegah. Penonton harus merasa "oh, ternyata begitu" sekaligus "aku bisa lakukan ini malam ini".

**Uji Value (wajib sebelum menulis naskah; semua harus "ya"):**
1. Apakah ini sesuatu yang dokter gigi tahu tapi pasien tidak lihat atau salah pahami?
2. Apakah video menunjukkan prosesnya (sebab → akibat), bukan hanya daftar tips?
3. Apakah setelah menonton, penonton bisa melakukan sesuatu (ada cara singkat)?
4. Apakah tetap relevan kalau tren berubah (bukan sekadar ikut yang sedang ramai)?
5. Apakah akurat, tenang, dan layak dikaitkan dengan nama Ruma (tanpa menakut-nakuti, tanpa jualan)?

Topik yang gagal di salah satu poin diganti atau dibingkai ulang, bukan dipaksakan. Tren boleh dipakai hanya sebagai **pintu masuk** ke value di atas.

## 1c. Alur Editing [DISEPAKATI 16 Nov 2026]

Editing **tetap dikerjakan Claude sampai video jadi** (animasi 3D, teks, SFX, transisi terkunci ke timing narasi per kata). Tidak memakai CapCut: tidak ada konektor CapCut, dan memindahkan timeline ke edit manual merusak sinkron. Paket bahan CapCut (video tanpa teks + audio terpisah + .srt + cue sheet) hanya dibuat bila Pak Dir minta.

## 2. Aturan Isi [WAJIB]

1. **Tanpa ajakan ke klinik, tanpa "chat admin", tanpa harga.** Brand hanya hadir lewat kartu penutup logo Ruma + tagline, dan baris bio.
2. Niche tunggal: **"Kenapa / Gimana / Bayangin"** soal gigi dan mulut, dijelaskan dengan 3D bersih.
3. **Hook = fakta paling mengejutkan di detik 0–3**, visual sudah bergerak sejak frame pertama.
4. **Setiap anjuran wajib disertai cara singkat**; **setiap istilah klinis dijelaskan satu kalimat**; **jangan pakai angka yang membingungkan**.
5. Durasi **50–70 detik**.
6. Fakta medis **divalidasi Pak Dir** sebelum render. Tanpa menakut-nakuti, tanpa memancing rasa minder, tanpa janji hasil, tanpa foto klinis mulut asli.
7. Ajakan yang boleh: "simpan", "kirim ke teman", pertanyaan di komentar, **follow untuk episode berikutnya**. Tetap **tanpa** ajakan ke klinik.
8. **Interaksi wajib di setiap video [DISEPAKATI 17 Nov 2026]** (alasan: views bagus tapi komentar 0 dan follow sedikit):
   - **Akhir video (±7 dtk sebelum kartu logo) [DISEPAKATI, versi #04]:** "Mau dibahas apa lagi soal gigi? Tulis di komentar, nanti kita jawab lewat video. Jangan lupa follow, ya." Di layar: gelembung komentar + **3 chip contoh topik** (memudahkan orang menjawab) + tombol "+ Follow @dalamgigi" + "Pertanyaanmu bisa jadi video berikutnya". Bunyi `pop`/`click`.
   - **Jangan menjanjikan topik berikutnya secara spesifik** (keputusan Pak Dir 17 Nov 2026). Variasi lain yang boleh: pertanyaan 1 kata (PERNAH/BELUM) bila cocok dengan isi.
   - Pertanyaan harus **gampang dijawab tanpa mikir** (ya/tidak, A/B, angka, satu kata). Hindari pertanyaan terbuka yang berat atau yang membuat orang membuka kondisi kesehatan pribadi secara detail.
   - **Caption** ditutup pertanyaan yang sama + "Pertanyaan terbanyak kita jadikan video berikutnya" + ajakan simpan/follow. **Komentar pertama** (disematkan) = pertanyaan yang sama dari akun.
   - **Balas semua komentar ≤1 jam** setelah unggah (sinyal kuat ke algoritma); jawaban singkat, ramah, edukatif, tanpa jualan. Pertanyaan keluhan pribadi dijawab umum + "sebaiknya diperiksa langsung ke dokter gigi" (tanpa menyebut harga/promo).
   - ~~Collab dengan akun Ruma & share ke Story Ruma~~ **tidak dipakai** (keputusan Pak Dir 18 Nov 2026: @dalamgigi berdiri sendiri).
   - Dilarang komentar palsu/akun bodong; dorong interaksi asli.

## 3. Formula Video

### 3a-0. SYARAT TOPIK: "KEBIASAAN TERBALIK" [Pak Dir 28 Nov 2026] — wajib lolos sebelum naskah
Topik hanya dipilih bila memenuhi salah satu:
1. **Yang orang hindari, padahal justru harus dilakukan** (contoh pemenang #05: gusi berdarah dihindari saat sikat → justru harus disikat).
2. **Yang orang lakukan, padahal justru bikin makin parah.**
Penjelasannya harus di luar dugaan penonton (tidak bisa ditebak dari judul). Topik "pengetahuan umum" (kenapa kopi bikin kuning, kenapa ngilu) tanpa kebiasaan yang dibalik = DITOLAK. Data 28 Nov: #05 61,9 rb vs #06–#10 0,9–2,3 rb; yang turun adalah simpan & bagikan, bukan durasi tonton.
Format ikut: teks hook besar di layar 0–2 dtk (gejala/kebiasaan langsung terlihat), ±45 dtk, ajakan bagikan ("kirim ke yang masih begini"), maks 5 hashtag.

**Gaya tutur [Pak Dir 1 Des 2026]:** label "Tahap satu/dua/tiga" dan "Satu, dua, tiga" di narasi terasa template. Alur formula tetap (hook kontra → follow → penyebab berurutan → analogi → masalahnya → cara → ingat → CTA), tapi diucapkan sebagai cerita mengalir ("Ceritanya begini…", "Kenapa nggak kerasa? Karena…", "Jadi…"). Angka besar di layar boleh tetap sebagai penanda visual.

**Storytelling tanpa tokoh [Pak Dir 2 Des 2026]:** cerita boleh, tapi JANGAN pakai tokoh bernama (Rina, Pak Anto, dll.). Pakai sudut pandang "kamu" + garis waktu (hari ke-1, ke-3, ke-7 / jam 22.00, 22.05 …) atau perjalanan proses di dalam gigi. Suara pilihan saat ini: **Gunawan** (`Bg6KNp66MkNAZdWJECjU`, hangat-dalam).

### 3a. FORMULA PEMENANG (#05 Gusi berdarah, 56,7 rb views) — WAJIB jadi pola naskah [Pak Dir 23 Nov: "tetap pakai gaya konten yang tembus 50 rb"]
Urutan narasi (target ≤75 dtk; retensi #05 34%, jangan lebih panjang):
1. **Hook kontra/relatable (0–4 dtk):** satu kalimat yang membalik anggapan ("Justru…") atau momen yang penonton kenal sendiri ("…lidah sibuk ngorek-ngorek?"). Visual sudah bergerak di frame 1.
2. Satu kalimat follow singkat ("Follow Dalam Gigi, ya.").
3. **"Kok bisa?" → TEPAT 3 tahap bernomor** (angka besar di pojok), tiap tahap satu proses yang terlihat.
4. **Satu analogi sehari-hari** di tahap kunci (#05: kerak di dasar teko; #04: jari terjepit cincin; #07: pindah rumah bata). Analogi harus bisa digambar.
5. **"Masalahnya, banyak orang malah…"** = kebiasaan salah yang penonton akui ("oh pantas, saya juga begitu"), suasana redup.
6. **"Kabar baiknya…" → 3 cara konkret bernomor** + patokan waktu/hasil (mis. "1–2 minggu"), suasana terang.
7. **"Ingat, X itu tanda Y, bukan Z."** (#05: "gusi berdarah itu tanda minta dibersihkan, bukan minta dihindari").
8. CTA standar ("Mau dibahas apa lagi soal gigi?…") + "Jangan lupa follow, ya."
Kalau topik punya banyak penyebab, pilih maksimal 2 yang paling sering; sisanya jadi video terpisah atau caption. Lebih baik satu proses jelas daripada banyak daftar.

Gaya isi mengikuti referensi yang disukai Pak Dir:
- **jktlagi** ("Bayangin kalau seluruh Jakarta tinggal di menara"): pengandaian → **rantai angka** → **"sisanya?"** → manfaat pribadi.
- **Studio AnakArsi** (The Interlace): "Coba bayangin…" → jawaban gampang → **"tapi…"** → solusi bertahap.

Struktur baku ±60 detik:
1. Hook fakta mengejutkan + angka besar (0–7 dtk)
2. "Kok bisa?" → rantai angka / proses (7–24 dtk)
3. Masalahnya (24–30 dtk), suasana sedikit redup
4. Solusi **dengan cara**, langsung disebut ("Caranya dua: …", "Jadi butuh …") (30–55 dtk), suasana lebih terang. Jangan membuka dengan "Kabar baiknya…" (rumus AI, audit antislop 001 no. 18, 2 Des 2026)
5. Penutup ringkas yang mudah diingat (55–62 dtk)
6. Kartu logo Ruma + tagline, tanpa ajakan (3–4 dtk)

## 4. Gaya Visual dan Audio

- 3D bersih: latar krem hangat #F4EFE6, gigi putih matte, gusi #E3A49B, **satu aksen teal #2CCDBD**, teks gelap #0F4F4B. Dunia 3D krem ini **pengecualian resmi khusus @dalamgigi** (keputusan Pak Dir 2 Des 2026, demi konsistensi grid; `ruma-dental-video/references/aturan-berlaku.md` §5). Akun utama Ruma tetap palet resmi.
- **Pixel art tidak dipakai** untuk @dalamgigi (keputusan Pak Dir 9 Des 2026: tidak cocok dengan gaya editing akun ini; dipakai di proyek lain). Referensi seperti @seeinnerworks hanya diambil alur isinya, bukan gaya gambarnya.
- Gigi berbentuk dikenali (seri pipih, taring runcing, premolar 2 tonjol, geraham 4 tonjol). Ilustrasi senyum/lengkung gigi, **tanpa wajah dan tanpa mata**.
- **Anti-monoton**: kamera berganti tiap 2–4 detik (atas → menyusur rendah → mengitari → masuk lorong sela gigi → close-up → naik), blend 0,75 detik + bunyi whoosh. **Setiap shot wajib bergerak pelan (drift)**, tidak boleh diam ≥1,5 detik (QC akan menandai).
- **Angka besar** di pojok kanan atas (Outfit 200) + **subtitle kinetik** di tengah (Outfit 700): kata muncul tepat saat diucapkan, kata kunci berlatar teal pop (`kinetic.js`, sejak #04). Label kecil (tag) menempel ke objek 3D.
- **Motion blur** di momen cepat: dive, whoosh, perpindahan kamera besar (`cfg.blur`).
- **Narasi**: ElevenLabs Ricky (`2VMRgGhWXuHXWN2xNHM8`), eleven_v4, satu generasi mengalir, `[conversational] [warmly]`.
- **SFX di setiap gerakan** (pustaka `produksi-video-klinik/scripts/sfx/`), suara latar ruangan pelan, **tanpa musik**.
- Pustaka SFX: `whoosh` (ganti kamera), `click` (angka/label muncul), `pop` (objek muncul), `dive` (menyelam/masuk), `fizz` (asam), `pulse` (denyut saraf, lembut), `shimmer` (momen positif, kartu), `book` (rak buku), `snap` (benda pas masuk), `brush`, `floss`, `scaler`, `crack`.
- Transisi antar-set adegan: kilau krem 0,3 dtk (atau gelap untuk "menyelam") + shimmer/whoosh.

**Pustaka scene 3D (pakai ulang, di `produksi-video-klinik/scripts/`):**
| File | Isi | Dipakai |
|---|---|---|
| `arch3.html` | Lengkung gigi atas-bawah dari atas, 160 permukaan, plak/karang, sikat, benang huruf C, alat scaling | #01 |
| `gua.html` | Lengkung gigi + **penampang gigi** (enamel/dentin/pulpa), lubang tumbuh, asam, lensa cermin, panel sehari, gigi transparan | #02 |
| `domino.html` | **Rahang atas-bawah tampak samping** (gigi miring, gigi lawan turun, gigi pengganti), **rak buku**, penampang + saluran akar, sikat sela gigi | #03 |

## 5. Sampul (seragam di grid)

- Latar: frame 3D bersih dari video (tanpa teks), render ulang dengan overlay disembunyikan (`scripts/clean.js`).
- Gradasi teal gelap #072624 di 60% bawah.
- Judul 2 baris di tengah: **baris 1 putih** (Outfit 700), **baris 2 mint #5FE3D3 HURUF BESAR** (Outfit 800), berbentuk pertanyaan.
- Simbol Ruma kecil di lingkaran krem, pojok kiri atas.
- Teks di zona crop grid 3:4 (y 240–1680 dari 1920).
- **Nomor konten/seri tidak ditampilkan** di sampul maupun di video (keputusan Pak Dir 9 Des 2026: urutan unggah acak, angka di grid jadi tidak rapi). Label pojok cukup "DALAM GIGI" atau "SEJARAH GIGI" tanpa "#N". Nomor tetap dipakai di dalam: nama file, folder kerja, log, dan judul file caption.
- Template: `scripts/cover.html` + `scripts/cover.js`. Sudut kamera sampul selang-seling (close-up ↔ dari atas).

## 6. Caption

Pola: kalimat hook → isi singkat (2 baris) → solusi bernomor dengan cara → **pertanyaan komentar (sama dengan di video)** → ajakan simpan/kirim + follow → 5–7 hashtag.
Hashtag dasar: `#dalamgigi #faktagigi #kesehatangigi #makassar` + 2–3 sesuai topik. TikTok: tambah `#edukasigigi #faktaunik`.
Komentar pertama: satu pertanyaan ringan (contoh: "Jujur, kamu pernah pakai benang gigi nggak? 👇"). Emoji: paling banyak satu yang berfungsi (👇 untuk ajakan komentar); tanpa emoji hiasan (🦷, 🙏, 1️⃣) di caption dan balasan; nomor ditulis "1." biasa.
Unggah: sampul dari rol kamera, atur crop grid, tanpa musik, lokasi Makassar, jam **19.00–21.00 WITA**.

## 7. Alur Kerja Konten Baru (cepat)

1. Ambil topik berikutnya dari tabel di bagian 8, atau dari permintaan Pak Dir. **Lolos Uji Value (bagian 1b)** dulu; sertakan hasilnya singkat saat mengajukan naskah.
2. Tulis **naskah** (narasi + adegan + angka pojok + subtitle) sesuai formula bagian 3 dan aturan bagian 2. Sertakan daftar fakta medis yang perlu divalidasi.
3. Pak Dir validasi / OK naskah.
3b. **Papan gambar** (frame probe per adegan) dikirim → **ACC Pak Dir**. Tanpa ACC papan gambar: dilarang membuat suara atau render.
4. Narasi ElevenLabs **1 versi saja (generations_count: 1)**, keputusan Pak Dir 20 Nov: hemat kredit → **transkripsi Scribe** (timestamp per kata) → kunci waktu adegan + `words` di cfg. Perbaikan kecil: sambung potongan TTS pendek.
5. **Gerbang Audit 4 Lapis** (naskah/fakta → frame probe → sinkron teknis → setelah encode: `qc.sh` harus LULUS), tanpa saran baru; perbaiki sendiri. Tampilkan ke Pak Dir tabel "sebelum → sesudah" bila naskah diubah.
6. Render penuh di latar → lembar kontak render penuh → mix SFX → encode tanpa `-shortest` → `qc.sh` → sampul.
7. **Paket kirim**: video `dalamgigi-NN-topik-vN.mp4`, sampul, caption IG, caption TikTok, komentar pertama (file `output/dalamgigi-NN-caption.md`). Caption wajib lolos **Checklist Caption** (bagian 12d).
8. **Kirim di chat**: video + sampul + caption dikirim ke Pak Dir; **Pak Dir mengunggah sendiri** (bagian 00). Bagian 12 dan 15 adalah arsip.
9. **Kelola**: +1 jam cek & balas komentar (bagian 12b); +24 jam dan +72 jam tarik data, isi log (bagian 9) dan tabel evaluasi (bagian 13).
10. Setelah terbit: perbarui **log unggahan** (bagian 9) dan status di tabel rencana. Pelajaran baru → bagian 11.

**[TIDAK BERLAKU sejak 10 Des 2026: unggah bebas waktu, lihat bagian 00 no. 1]** Ritme lama: posting SELANG 1 HARI (19 Nov, 21 Nov, 23 Nov, …) jam 19.00 WITA, ±15 Reel/30 hari, bergantian video utama ↔ Reel pendek (bagian 14b). Selalu ada **stok ≥2 konten jadi**. Fakta medis divalidasi Pak Dir **sekaligus seminggu sekali**.

## 8. Rencana Konten

| # | Topik | Sampul (baris 1 / BARIS 2) | Inti cerita | Status |
|---|---|---|---|---|
| 01 | 160 permukaan gigi | 40% gigimu / NGGAK KESIKAT? | Hook 40% → 32×5=160 → 64 sela kelewat → plak/karang → benang gigi (cara) + scaling (definisi) | ✅ Terbit v3 |
| 02 | Lubang kecil "gua" | Lubang sekecil ini / KOK BISA SAKIT? | Enamel keras vs dentin lunak → asam (1×→5× ngemil) → pintu kecil gua besar → tanpa saraf/ngilu/sakit → 4 cara (cermin, fluoride, ngemil dikumpulkan, periksa 6 bulan) | ✅ Terbit |
| 03 | Gigi hilang, efek domino | Satu gigi hilang / GIGI LAIN IKUT GESER? | 1 dicabut → 3 terdampak; analogi rak buku; tetangga miring, lawan turun; 3 cara (jangan buru-buru cabut/saluran akar, gigi pengganti, sikat sela) | ⏭️ Dilewati (kurang materi), arsip; bisa diolah ulang |
| 04 | Sakit gigi hilang | Sakit gigi hilang / BERARTI SEMBUH? | Lanjutan #02: 4 tahap (lubang → saraf radang, analogi jari terjepit cincin → saraf mati, dikira sembuh → nanah, gusi bengkak) → 3 cara + tanda bahaya → **CTA "mau dibahas apa lagi?" + follow** | ✅ Terbit 18 Nov |
| 05 | Gusi berdarah | Gusi berdarah / BERHENTI SIKAT? | Sisa makanan → plak (jam) → mineral air liur → karang (analogi kerak teko) → karang kasar, gusi meradang, berdarah → sikat miring, benang, scaling, 1–2 minggu → CTA. Ilustrasi M1 bawah, gusi bergelombang | 🎬 v2 jadi (74,6 dtk), QC lulus |
| 06 | Bau mulut (request penonton) | Sudah sikat gigi, / KOK MASIH BAU MULUT? | Lapis demi lapis: 1 lidah (pangkal, tidur → air liur turun → gas belerang, sikat lidah belakang→depan + minum air) → 2 sela gigi & gusi (sisa makanan, karang, radang, lubang → benang + scaling/tambal) → 3 luar mulut (hidung, tenggorokan, lambung → dokter) → "dicari sumbernya, bukan cuma ditutupi" → CTA | 🎬 v1 jadi 20 Nov (73,9 dtk), QC lulus |
| 07 | Behel menggeser gigi | Gimana behel / MENGGESER GIGI? | Tulang dibongkar di sisi tertekan, dibangun di sisi tertarik (analogi pindah rumah bata demi bata) → dorongan kawat melemah → kontrol = setel ulang (grafik progres tangga) → CTA. Naskah `references/naskah-behel-07.md` | ⛔ v1 DITAHAN (anatomi belum benar, lihat bagian 11); perbaikan menunggu instruksi Pak Dir, narasi tetap |
| 08 | Makanan nyangkut di gigi belakang (request penonton #05) | Makanan nyangkut / DI GIGI BELAKANG? | Celah antar geraham → 4 penyebab (lubang sisi, tambalan kurang pas, bungsu miring, gigi dicabut) → serat terjepit → gusi sela radang & berdarah → benang/sikat sela, jangan dicungkil → 1–2 minggu → periksa, tambalan menutup celah → CTA | ✅ v1 jadi 23 Nov (90 dtk, QC lulus), dikirim ke Pak Dir untuk tayang 23 Nov 19.00 |
| 09 | Sikat keras bikin ngilu (cadangan, tanpa request) | Sikat keras-keras / JUSTRU BIKIN NGILU? | Formula #05: gosok keras → 1 gusi terkikis turun (analogi panci antilengket + sabut kawat) → 2 leher gigi terbuka tanpa email, ribuan saluran mikro → 3 dingin → cairan bergerak → saraf kaget → "malah ganti sikat lebih keras" → 3 cara (bulu lembut pegang pensil · pendek pelan miring ke gusi · pasta sensitif, menetap → dokter) → "bersih itu soal cara, bukan soal tenaga" → CTA | ✅ v1 jadi 25 Nov (73,8 dtk) |
| 10 | 365 cangkir kopi (✅ jadi 27 Nov) | Setahun 365 cangkir / GIGIMU IKUT NGOPI? | Noda menempel lalu meresap; permukaan vs lapisan dalam | Ide |
| 10 | Gigi bungsu miring | Kenapa gigi bungsu / TUMBUH MIRING? | Rahang tidak cukup ruang | Ide |
| 11 | Retainer | Behel lepas / GIGI BISA BALIK? | Gigi cenderung kembali; retainer menjaga hasil | Ide |

## 8b. Daftar Request Penonton [mulai #04]

Isi dari komentar "mau dibahas apa lagi?". Topik dengan peminta terbanyak diprioritaskan, **tetap wajib lolos Uji Value + validasi Pak Dir**. Admin membalas "Siap, masuk daftar. Makasih idenya."; saat video tayang, balas komentar pengusul "Sudah kami jawab di video terbaru, ya." Nama akun pengusul **tidak** disebut di video (privasi kesehatan).

| Topik | Jumlah peminta | Sumber (video #) | Tanggal pertama | Status |
|---|---|---|---|---|
| Gigi patah setengah, harus gimana? | 1 (@alifputra4a_, 11 Des) | video gigi copot (susu/tisu) | 11 Des 2026 | Kandidat topik pertolongan pertama; perlu OK Dir |
| Proses bau mulut | 1 (@ryzenx_86) | #05 | 19 Nov 2026 | ✅ Tayang #06 21 Nov; pengusul sudah dibalas "Sudah kami jawab" |
| (kandidat) Makanan nyangkut di geraham paling belakang + gusi berdarah saat dibersihkan | 1 (keluhan, bukan request langsung) | #05 | 20 Nov 2026 | Usul: video "Kenapa makanan sering nyangkut di gigi paling belakang?" (sela renggang, lubang, gusi menutupi gigi bungsu). Perlu OK Pak Dir |

## 9. Log Unggahan

| # | Tanggal | File | Sampul | Catatan |
|---|---|---|---|---|
| 01 | 16 Nov 2026 | `dalamgigi-01-160-permukaan-v3.mp4` (66 dtk) | `cover-160-a.png` | v2 diarsipkan. Validasi: benang ±40 cm huruf C, scaling = pembersihan karang oleh dokter gigi pakai alat bergetar, scaling tiap 6 bulan |

| 02 | ±17 Nov 2026 (terbit) | `dalamgigi-02-lubang-gua-v1.mp4` (72 dtk, QC lulus) | `cover-lubang-a.png` | Caption `output/dalamgigi-02-caption.md`. Validasi tambahan: "mulai ngilu saat sampai dentin" |
| 03 | ⏭️ DILEWATI (keputusan Pak Dir 18 Nov: "kurang materinya") | `dalamgigi-03-efek-domino-v1.mp4` (69 dtk, QC lulus) | `cover-domino-a.png` | Caption `output/dalamgigi-03-caption.md`. Asumsi: definisi saluran akar, gigi pengganti tanpa sebut jenis. Sampul `cover-domino-a.png`: **arsip, jangan dijadikan acuan gaya** (gigi tampil seperti kapsul, tidak dikenali; audit antislop 001 no. 11) |
| 04 | 18 Nov 2026 (terbit 11.50 WITA, di luar jam utama) | `dalamgigi-04-sakit-hilang-v1.mp4` (75,5 dtk, QC lulus) | `cover-sakit-a.png` | Caption `output/dalamgigi-04-caption.md` (+ balasan admin). CTA request topik. Caption terbit tanpa #makassar & tanpa ajakan simpan/follow |
| 05 | 19 Nov 2026 19.11 WITA (posting otomatis Windsor) | `dalamgigi-05-gusi-berdarah-v2.mp4` (74,6 dtk) | sampul: frame 1,5 dtk (`thumb_offset`), PNG tidak bisa dipakai | https://www.instagram.com/reel/Df68RvBDpuV/ · media_id 18042968876907330 · komentar pertama 18119640761114393. Video diunggah manual ke Drive oleh Pak Dir |
| 06 | 21 Nov 2026 (diunggah Pak Dir) | `dalamgigi-06-bau-mulut-v1.mp4` (73,9 dtk, QC lulus) + `-drive.mp4` 9,5 MB | `cover-bau-mulut.png` | Caption `output/dalamgigi-06-caption.md` (+ balasan ke pengusul). Adegan `napas.html`: lidah 3D (papila + lapisan putih instanced), panel siluet kepala (tanpa wajah). Narasi take B |
| 07 | (DITAHAN, jangan diunggah) | `dalamgigi-07-behel-v1.mp4` (79,5 dtk, QC lulus) | `cover-behel.png` | Caption `output/dalamgigi-07-caption.md`. Adegan `behel.html`: braket+kawat, diorama gigi dalam tulang (bantalan, tulang diurai/dibangun), rumah bata, meter per, grafik tangga |
| 08 | v2 jadi 23 Nov (dikirim ke Pak Dir; v1 diganti) | `dalamgigi-08-makanan-nyangkut-v2.mp4` (88 dtk, QC lulus; formula pemenang, irisan gigi, resleting) | `cover-makanan-nyangkut.png` | Caption `output/dalamgigi-08-caption.md` (format lengkap). Adegan `celah.html` (lengkung rahang diperbaiki). Request keluhan penonton #05 |
| 09 | v1 jadi 25 Nov (dikirim ke Pak Dir) | `dalamgigi-09-sikat-keras-v1.mp4` (73,8 dtk) | `cover-sikat-keras.png` | Caption `output/dalamgigi-09-caption.md`. Adegan `sikat.html`: sikat berbulu (tuft, mekar saat ditekan), resesi gusi + pita leher gigi kuning, panci + sabut kawat (lapisan terkelupas), irisan mikro SVG (saluran → saraf merah berkedip) |
| 10 | v1 jadi 27 Nov (dikirim ke Pak Dir) | `dalamgigi-10-kopi-v1.mp4` (59,5 dtk, ≤60 dtk pertama; narasi atempo 1,07) | `cover-kopi.png` | Caption `output/dalamgigi-10-caption.md` (teks polos 1. 2. 3.). Adegan `kopi.html`: gigi seri bawah rapat + noda leher gigi, irisan permukaan SVG (selaput → zat warna → pori → lapisan), cangkir putih bercincin, es kopi + sedotan. Papan diaudit 2× sendiri sebelum dikirim |
| 11 | v1 jadi 28 Nov, tayang 29 Nov | `dalamgigi-11-kumur-v1.mp4` (53 dtk; narasi atempo 1,1) | `cover-kumur.png` | Topik kebiasaan terbalik pertama (kumur setelah sikat). Adegan `kumur.html`: satu mulut penuh, rahang atas dibangun terpisah (koreksi anatomi Pak Dir), kilau fluoride, irisan cekungan asam ditambal, tembok dicat disiram, CTA ajakan kirim. Caption 5 hashtag |
| 12 | v1 jadi 1 Des (UJI GAYA BARU) | `dalamgigi-12-scaling-v1.mp4` (64 dtk; narasi atempo 1,18) | `cover-scaling.png` | Gaya kolase kertas ala Vox (panduan github.com/ilomon10/vox-style-animation, MIT) + potongan animasi 3D bergerak di dalam foto (`scripts/vox12/`). Suara **Lucky Adrian** (`Bwqn6cc0SdnxwdEP80mf`). Hook open-loop: "ada sesuatu yang menyembunyikannya" → dibuka di dtk ±29 ("kayak semen"). Bandingkan angka dengan #11 untuk putuskan gaya tetap |
| 14 | v1 jadi 3 Des | `dalamgigi-14-gertak-gigi.mp4` (52,8 dtk; narasi Gunawan eleven_v4, tanpa atempo) | `cover-gertak-gigi.png` | Gertak gigi saat tidur (bruxism). Adegan `gertak14.html`: ilustrasi 2D orang tidur tanpa mata (permintaan Pak Dir: siluet, natural) + mulut penuh 3D menggertak, keausan ujung gigi (clipping), retak halus, pasangan dengar krek-krek, pelindung gigi. Dorongan kamera pelan di 0–5,5 dtk agar pembuka tidak diam. Caption `output/dalamgigi-14-caption.md`. Validasi medis Pak Dir: tanda-tanda, pelindung gigi |
| 15 | v2 jadi 5 Des (tempo dilambatkan atas masukan Pak Dir) | `dalamgigi-15-zaman-gigi.mp4` (56 dtk; jeda 0,2–0,75 dtk disisipkan di 10 pergantian zaman, titik potong dicari di bagian paling sunyi; narasi Gunawan eleven_v4, angka tahun ditulis dengan kata agar terbaca benar) | `cover-zaman-gigi.png` | Sejarah perawatan gigi (ide Pak Dir: storytelling dulu vs sekarang). Adegan `zaman15.html`: ilustrasi 2D orang tanpa mata ("kamu" baju toska hadir di tiap zaman: bor busur, tukang cukur di pasar, gigi palsu, gas bius 1844, klinik sekarang) lalu zoom ke geraham 3D (bentuk baru: 2 akar menyatu). Pembuka ilustrasi, bukan gigi 3D, untuk uji retensi. Caption `output/dalamgigi-15-caption.md` |
| 16 | v1 jadi 5 Des, rencana tayang 7 Des | `dalamgigi-16-sejarah-gigi-1.mp4` (69,4 dtk; narasi Gunawan eleven_v4, jeda disisipkan di 11 titik; layar akhir: pertanyaan BERANI/NGGAK + follow, caption + komentar sematan sesuai aturan 2.8) | `cover-sejarah-gigi-1.png` | Seri baru **Sejarah Gigi #1** (ide Pak Dir: satu sejarah per episode, dibahas tuntas). Bor batu Mehrgarh, fakta dicek ke Coppa dkk. Nature 2006 (klaim dilunakkan: 7.500–9.000 th, "diduga", "kemungkinan mengobati"; tanpa klaim gigi berlubang meningkat/tanpa tambalan). Pola pembuka seri: "Zaman dulu, sakit gigi diapain?" + pertanyaan pancingan "apa mereka selamat?" dijawab di akhir. Adegan `bor16.html`: siluet orang (anggota tubuh meruncing, kepala proporsional), geraham dengan dua akar lathe yang mulai di dalam mahkota (tanpa pita silinder). Durasi melebihi 60 dtk karena jeda tempo; pantau rata-rata tonton. |
| 17 | v1 jadi 5 Des, rencana tayang 9 Des | `dalamgigi-17-sejarah-gigi-2.mp4` (64,5 dtk; narasi Gunawan eleven_v4, jeda disisipkan di 12 titik, jeda tegang 0,7 dtk setelah "apa yang sering terjadi?"; layar akhir BERANI/NGGAK + follow; caption + komentar sematan aturan 2.8) | `cover-sejarah-gigi-2.png` | **Sejarah Gigi #2**: kunci gigi (dental key) Eropa ±1700–1800-an. Fakta dicek ke Science Museum Group, Pacific Dental Museum, Wikipedia Dental key: patah gigi/akar tertinggal/gusi robek/rahang patah; tang anatomis ±1840-an (Tomes). Tidak menyebut siapa pencabutnya dan tidak memberi tahun bius. Adegan `kunci17.html`: mahkota & akar dua bagian terpisah (mahkota terangkat, akar tertinggal); label ganda dicegah dengan fill-opacity + render dua rAF. |
| 18 | v1 jadi 5 Des, rencana tayang 11 Des | `dalamgigi-18-sejarah-gigi-3.mp4` (69,3 dtk; narasi Gunawan eleven_v4, jeda 0,7 dtk setelah "cacing gigi itu benar ada?"; layar akhir PERNAH/BELUM + follow; caption + komentar sematan aturan 2.8) | `cover-sejarah-gigi-3.png` | **Sejarah Gigi #3**: mitos cacing gigi (sudut lokal "gigi berulat"). Fakta dicek: mantra Babilonia (tahun tidak disebut, klaim "Sumeria 5000 SM" dihindari), pengasapan biji henbane (disebut "tanaman beracun", tanpa klaim ampuh), saraf dikira cacing ("diduga"), Fauchard 1728 tolak teori cacing & kaitkan dengan gula, Miller 1890 bakteri→asam. Klaim "cacing = kecambah henbane" sengaja tidak dipakai (tak ada sumber kuat). Adegan dengan cacing diberi chip "kepercayaan zaman dulu" supaya potongan video tidak menyebar mitos. Adegan `cacing18.html`; QC menangkap 2 frame beku (gigi terlalu pelan) → ayunan gigi dipercepat. |
| 19 | v1 jadi 5 Des, rencana tayang 13 Des | `dalamgigi-19-sejarah-gigi-4.mp4` (72,7 dtk; narasi Gunawan eleven_v4, jeda 0,7 dtk setelah "dari mana mereka dapat?"; layar akhir MAU/NGGAK + follow; caption + komentar sematan aturan 2.8) | `cover-sejarah-gigi-4.png` | **Sejarah Gigi #4**: gigi palsu dari gigi orang lain (gigi Waterloo). Fakta dicek: gigi manusia di dudukan gading (Eropa 1700–1800-an), dijual orang miskin/diambil dari jenazah/medan perang, Waterloo 1815 tanpa angka korban pasti ("puluhan ribu"), istilah "dijuluki", porselen Prancis akhir 1700-an (penemu tidak disebut), vulcanite ~1850-an. Klaim perampok makam & gigi George Washington sengaja tidak dipakai. Visual: revisi Dir papan v1 ("ilustrasi gigi goreng") → gigi tiruan 3D satu mulut atas-bawah + siluet tersenyum zoom ke mulut (`palsu19.html`, `dent3d.js`). Cek glitch menangkap potongan kasar era→gading → ditambah fade. |
| 20 | v1 jadi 9 Des, rencana tayang 15 Des | `dalamgigi-20-tambal-gigi.mp4` (73,7 dtk; narasi Gunawan eleven_v4 1 take, jeda disisipkan di 9 titik; layar akhir BELUM LAMA/SUDAH LUPA + follow; caption + komentar sematan aturan 2.8) | `cover-dalamgigi-20-tambal.png` | **Tambal gigi sakit gak?** Topik dari riset pencarian Google (pola "takut sakit"), lolos uji kebiasaan terbalik: takut → nunda → justru lebih berat. Struktur email (tanpa saraf) → dentin (saluran halus, ngilu dingin/manis) → saraf (tambal saja tak cukup) + analogi atap bocor. Fakta dijaga: "biasanya singkat dan nyaman" (tidak menjanjikan tanpa sakit), "periksa rutin" tanpa angka bulan, tidak menyebut perawatan saraf/harga. Adegan `tambal20.html` (indikator rasa TENANG/NGILU/SAKIT, kotak LAPISAN 1/2/3 di layar, tanpa ucapan "tahap"). Loudness awal -18 LUFS → audio dinaikkan 1,8 dB. |
| 21 | v1 jadi 10 Des, stok (unggah bebas) | `dalamgigi-21-sejarah-bius.mp4` (±79,5 dtk; narasi Gunawan eleven_v4 1 take 70,2 dtk, jeda disisipkan di 19 titik; layar akhir TAKUT/BIASA AJA + follow; caption + komentar sematan) | `cover-dalamgigi-21-bius.png` | **Sejarah Gigi: bius.** Ilustrasi orang tanpa mata gaya #15 (permintaan Dir: papan v1 ikon ditolak, v2 orang di-OK). Alur tanpa bius → Wells gas tertawa 1844, demo gagal (layar 1845) → Morton eter Boston 1846 ("operasinya", bukan cabut gigi) → bius lokal: kokain 1884 (candu), procaine awal 1900-an, lidocaine 1948 → gel bius sebelum suntik. Indikator "rasa pasien" SAKIT/TENANG/TIDAK SADAR/MATI RASA. Label pojok "SEJARAH GIGI" **tanpa nomor** (aturan 9 Des). Adegan `bius21.html`. |

| 08 | 23 Nov 2026 (diunggah manual Pak Dir) | `dalamgigi-08-makanan-nyangkut-v2.mp4` (88 dtk) | `cover-makanan-nyangkut.png` | Dari keluhan @mwiwaiii (#05); pengeluh sudah dibalas 23 Nov. Windsor baca data terhenti 23 Nov (paket Free, 3 akun tersambung) |

| 09 | 25 Nov 2026 18.46 WITA (manual Pak Dir) | sikat keras → ngilu kena dingin | - | Caption tanpa #makassar & tanpa cara bernomor (melanggar keputusan 23 Nov #3). #08: 2 hashtag terakhir tanpa # (benanggigi makassar), simpan 2 / 1,4 rb views. Windsor pulih 25 Nov setelah akun Facebook dilepas |

| 10/11 | 27 Nov (kopi, 2 hashtag tanpa #, ditambal komentar) · 29 Nov 18.53 WITA (habis sikat jangan kumur banyak) | - | - | #11: caption lolos checklist (5 hashtag, #makassar, cara bernomor) — aturan 5 hashtag terbukti jalan. 1,3 rb views & 5 simpan ±1,5 jam |

Naskah + hasil audit per konten (di `ruma-dental-video/references/`): #01 `naskah-scaling-160.md`, #02 `naskah-lubang-gua-02.md`, #03 `naskah-domino-03.md`, #04 `naskah-sakit-04.md`, #05 `naskah-gusi-05.md`, #06 naskah di caption + `scripts/napas_cfg.json`. Rencana dan caption #01: `rencana-konten-dalamgigi.md`.
File video tidak masuk Git (sesi cloud sementara): selalu ingatkan Pak Dir mengunduh.

## 10. Ukuran Keberhasilan

Cek 48–72 jam setelah terbit: bertahan lewat 3 detik, rata-rata waktu tonton, % selesai, **disimpan**, **dibagikan**. Views minggu pertama belum patokan; akun baru butuh 5–10 video.

## 11. Pelajaran yang Tidak Boleh Diulang

- **Prinsip "oh pantas, saya juga begitu" (Pak Dir 23 Nov):** tiap video harus menampilkan kebiasaan/pengalaman penonton yang dikenali (mis. lidah ngorek-ngorek setelah makan ayam, takut membersihkan gusi yang berdarah, tusuk gigi terasa lega). Tunjukkan di narasi DAN visual, lalu jelaskan akibatnya. Gerakan halus: tiap langkah ditahan ±2 dtk, kamera mengalir (blend 1,2 dtk). Gigi sehat digambar rapat dengan gusi sela (papila) mengisi penuh sampai titik kontak.

- **#08 v1 (23 Nov), koreksi Pak Dir:** (1) jangan pakai kalimat "tiap 2 hari" di narasi/layar/caption, cukup "Follow Dalam Gigi, ya." / "Jangan lupa follow, ya."; (2) proses inti harus tergambar jelas dan halus: makanan tersangkut (dikunyah → tertekan → serat masuk pelan → tertahan), cara benang gigi (masuk maju-mundur → peluk sisi gigi bentuk C → naik-turun → sisi sebelahnya), gigi berlubang dilihat dari samping (gigi tetangga dibuat transparan), tambalan rusak (pinggir tidak rapat + menonjol + sisa makanan). Perbaikan narasi kecil: sambung potongan TTS pendek, jangan generate ulang semua.

- **Bug lengkung rahang (ditemukan 23 Nov, #08):** di `gusi.html`/`napas.html`/`behel.html` lengkung `a=3.0,b=3.5,cz=-0.4` terlalu pendek, jadi M2 (k6) bertumpuk dengan M1 (k5) dan M3 salah posisi. Mulai `celah.html` pakai `a=3.0,b=4.8,cz=-1.4` (jarak M1–M2 benar ±1,1). Adegan baru wajib pakai nilai ini; cek posisi gigi sebelum membuat adegan sela/celah.

- **#07 behel (20 Nov): papan dikirim dan dirender walau anatomi belum benar.** Temuan Pak Dir + audit: (1) gigi berjejal dibuat terangkat tapi gusi tidak ikut, jadi gigi tampak melayang; (2) di lengkung gigi bergerak naik-turun, di irisan tulang geser ke samping (tidak nyambung); (3) ada celah putih akar–tulang; (4) gusi di irisan berupa balok terpisah; (5) panah dorongan dari atas mahkota & terlalu besar; (6) tidak ada momen "gigi jadi rapi"; (7) rumah analogi hanya 2 dinding; (8) label bertabrakan. Aturan: jalankan **Audit anatomi** (skill produksi-video-klinik, Audit 2) sebelum papan dikirim, dan tulis hasil audit singkat di pesan papan. Perbaikan #07 **ditahan sampai instruksi Pak Dir** (usulan: gigi menonjol keluar lengkung + miring, gusi ikut, sudut ¾, celah diisi bantalan, gusi membungkus leher, panah dari arah kawat, +1,5 dtk gigi rapi, rumah utuh, label dirapikan; narasi tidak diulang).

- **20 Nov: konsep serial interaktif/voting A-B ("Jelajah Mulut") ditolak Pak Dir** ("gak usah alur-alur"). Tetap format tunggal + CTA "Mau dibahas apa lagi?". Draf arsipnya dihapus 2 Des 2026 (ada di riwayat git).

- **#05: Pak Dir minta proses plak/karang/gusi ditunjukkan di gigi geraham** (lebih jelas & paling sering terjadi di sana). Default untuk topik gusi/karang/lubang: tampak samping geraham bawah, gigi sisi seberang disembunyikan.
- **#05: Pak Dir minta bentuk geraham dibuat betul-betul seperti asli.** Pakai fungsi `sculpt()` di `gusi.html` (mahkota menggembung, leher menyempit, 4–5 cusp menyatu + fisur; premolar 2 cusp). Plak/karang = salinan geometri gigi yang diperbesar sedikit dan dipotong (clipping) di tepi gusi, bukan kotak.
- **Ilustrasi utama = geraham bawah (M1) dengan bentuk seperti M2** (keputusan Pak Dir 18 Nov, setelah mencoba versi 5-cusp anatomis): `sculpt()` 4 cusp + 1 kecil menyatu halus, leher menyempit. Kamera dipusatkan ke M1.
- **Gusi harus menutupi semua gigi dan gigi berdiri di atasnya** (pelajaran #05 "offside"): tube gusi th −1,86…1,86, radius 0,7; shot lengkung dari atas harus **tegak lurus** (kamera tepat di atas), bukan miring dari depan.
- **Gusi membungkus leher setiap gigi** (disukai Pak Dir, #05 v3): "kerah gusi" = salinan geometri gigi diperbesar ±12% berwarna gusi, dipotong (clipping) di y≈0,27, di atas tube gusi. Bentuk geraham/premolar dari `sculpt()` = standar (yang dilingkari Pak Dir).
- **Gigi kiri & kanan wajib simetris (dicerminkan)** (pelajaran #05 v4): bentuk `sculpt()` tidak simetris, jadi mesh gigi sisi kanan (side=1) diberi `scale.z=-1` (juga kerah gusi & pita plak), bukan hanya diputar.
- **Gusi standar = satu massa bergelombang (`gumRidge` di `gusi.html`)** (referensi Pak Dir 18 Nov, gaya ilustrasi 3D gigi profesional; hanya prinsip, bukan stok): papila meruncing di sela gigi, melengkung di leher gigi, material mengilap (clearcoat), pink sehat #F4BDB6; radang = merah #C7404A **terlokalisasi** di sekitar gigi bermasalah (vertex color) + papila sedikit membengkak. Gantikan tube + kerah gusi.

- **#03 dilewati Pak Dir ("kurang materinya").** Sebelum naskah diajukan, pastikan isi cukup padat: ada fakta "wah" yang jarang diketahui, proses yang ditunjukkan bertahap, dan cara yang konkret (bukan sekadar "ke dokter gigi"). Bandingkan kepadatan dengan #02/#04 yang diterima.

- **#04 (17 Nov): render dimulai tanpa persetujuan naskah final.** Pak Dir OK cerita, lalu naskah diubah (CTA ditambah, kalimat dipindah, janji topik berikutnya) dan langsung dinarasikan + dirender. Aturan: **setiap perubahan naskah setelah OK → tampilkan tabel audit "Sebelum → Sesudah → Alasan" + narasi final → tunggu "OK/gas" Pak Dir → baru narasi ElevenLabs dan render.** Persetujuan cerita ≠ persetujuan naskah final.

- QC pertama (17 Nov): `-shortest` saat encode membuang 1–3 frame → pakai `-frames:v` + `-t`. Suara latar fade-out hanya 0,5 dtk terakhir (1,2 dtk = hening mati di kartu). Kamera diam 1,7 dtk di #03 lolos dari mata → selalu jalankan `qc.sh`.
- Label 3D (tag) harus menunjuk objek yang benar dan tidak di jalur subtitle; cek di lembar kontak (pelajaran #03 "gigi pengganti").

- #02: material three.js yang diubah jadi transparan di tengah video wajib `needsUpdate=true` (kalau tidak, efek transparan tidak muncul di render penuh walau probe benar). Selalu cek lembar kontak dari render penuh, bukan hanya probe.
- #03: sinkron gambar pakai **transkripsi Scribe (timestamp per kata)**, bukan tebakan dari jeda. Saat kamera menyorot rahang dari samping, sembunyikan gigi sisi seberang supaya tidak ramai. Objek utama di 15–50% tinggi layar, jangan di jalur subtitle (y 1035–1200).

- v1 #01: hook lemah (layar kosong 4 detik), "benang gigi" tanpa cara, "scaling" tanpa penjelasan, "1 jam setahun" membingungkan, visual monoton (kotak-kotak, satu sudut kamera).
- Narasi dipotong per kalimat + jeda panjang = kaku dan patah-patah (pelajaran iklan bleaching v1).

## 12. SOP Unggah & Kelola Otomatis (Windsor.ai) [ARSIP: tidak dipakai sejak 20 Nov 2026, Claude tidak mengunggah; Checklist Caption 12d tetap berlaku]

**Hak unggah tetap [DISEPAKATI Pak Dir 19 Nov 2026]:** setiap video @dalamgigi yang sudah lolos QC & naskahnya di-OK Pak Dir **langsung diunggah ke Drive dan diposting sesuai jadwal tanpa menunggu perintah lagi**. Pak Dir tidak memasukkan file ke Drive sendiri. Mulai #06, produksi **dan** posting dikerjakan di sesi "Audit akun dan upload otomatis" (punya Windsor, Drive, ElevenLabs, repo); sesi "Konten Dalam Gigi #02" hanya menyerahkan #05 lewat Drive.

**Semua otomatis [DISEPAKATI Pak Dir 19 Nov 2026]:** Claude menjalankan seluruh siklus tanpa menunggu perintah. Pak Dir hanya dihubungi lewat **PushNotification** bila perlu ACC (paket naskah mingguan, komentar sensitif) atau ada masalah (stok kosong, Windsor gagal, ElevenLabs putus).

**Jadwal otomatis aktif (semua masuk ke sesi ini, zona Asia/Makassar):**
| Jadwal | ID | Kapan |
|---|---|---|
| Paket naskah mingguan → notifikasi ACC | `trig_01RVnpTZLs6KoojaJQKqn7UA` | Kamis 10.13 |
| Posting Reel | `trig_01Y5Drz2z5yXBaVX7W2Rx12a` | Tanggal ganjil 19.07 |
| Balas komentar | `trig_01TnPm9nDRoJYfowrQurgcZY` | Tanggal ganjil 20.22 |
| Laporan mingguan | `trig_015b45txWH6yDG6PUv3nFFNR` | Senin 07.35 |
Catatan: tanggal 31 → tanggal 1 tayang dua hari berturut-turut (wajar).

**Windsor trial [DISEPAKATI]:** dipakai sampai habis; begitu posting otomatis gagal, langsung beri tahu Pak Dir (posting manual dari paket Drive).

Akun IG @dalamgigi terhubung ke Claude lewat konektor **Windsor.ai for Social Media** (`instagram`, account id `17841463796300521`). TikTok **tidak** bisa diposting lewat Windsor → tetap manual.

### 12a. Pembagian Kerja

| Tugas | Claude (otomatis) | Pak Dir / Admin (manual di HP, ±3 menit) |
|---|---|---|
| Posting Reel + caption + sampul (`create_video_post`) | ✅ | |
| Jadwal tayang 19.00–21.00 WITA (`send_later` ke sesi ini) | ✅ | |
| Komentar pertama dari akun (`create_comment`) | ✅ | **Sematkan (pin)** |
| Tag lokasi Makassar, atur crop sampul di grid | | ✅ (edit postingan) |
| Unggah ulang ke TikTok | | ✅ |
| Balas komentar (`reply_to_comment`), sembunyikan spam (`hide_comment`) | ✅ sesuai 12b | Keluhan kesehatan pribadi → cek dulu |
| Tarik data performa (+24 jam, +72 jam) | ✅ | |

### 12b. Gerbang Persetujuan (wajib)

1. **Tidak ada yang tayang tanpa "gas" Pak Dir** untuk paket final: video, sampul, caption persis, komentar pertama, jam tayang. Tampilkan semuanya sekali dalam satu pesan sebelum menjadwalkan.
2. Persetujuan berlaku **per video**, bukan untuk seterusnya.
3. Balasan komentar yang boleh langsung dikirim setelah video di-"gas": terima kasih/pujian ("Makasih, ya."), usulan topik ("Siap, masuk daftar."), pertanyaan umum yang jawabannya **sudah ada di video/caption**.
4. Yang **ditahan dan dikirim ke Pak Dir dulu**: keluhan/kondisi kesehatan pribadi, pertanyaan medis di luar isi video, komentar negatif/kritik, pertanyaan harga/lokasi klinik (dijawab netral, tanpa promo; arahkan ke bio @rumadentalmks hanya bila ditanya).
5. Spam/akun bodong/promosi orang lain → `hide_comment` (bukan hapus), laporkan di ringkasan.
6. Dilarang: komentar palsu, like/komentar dari akun lain, menyebut harga/promo, membalas dengan diagnosis.

**Gaya balasan komentar [Keputusan Dir 11 Des 2026]:** singkat 1–2 kalimat, santai, tanpa daftar bernomor dan tanpa kesan mengajari. Beri satu saran kecil, lalu ajak cek ke dokter gigi. Tanpa basa-basi pembuka ("Waduh, semoga cepat beres…") dan tanpa langkah-langkah. Contoh yang di-OK: "Jangan dipakai mengunyah dulu ya kak, langsung cek ke dokter gigi biar bisa ditangani secepatnya 🙏"

### 12c. Langkah Teknis Unggah

1. Claude unggah MP4 + sampul ke Google Drive lewat konektor (`create_file`, `base64Content` = referensi file `sha256:<hash>:<path>`, `disableConversionToGoogleType: true`, folder `Dalam Gigi/Siap Tayang`), lalu `share_file` `permissionId: "anyoneWithLink"`, role reader. (Cadangan: Pak Dir kirim link Drive manual.)
2. Claude ubah ke link unduhan langsung (`https://drive.google.com/uc?export=download&id=<ID>`), cek dengan `curl -sIL` bahwa yang terambil `video/mp4` (bukan halaman HTML peringatan virus). Bila gagal (file besar / halaman peringatan) → minta Pak Dir posting manual, atau cari hosting publik lain; **jangan memaksa**.
3. Sampul untuk `cover_url` harus **JPEG** publik. PNG dikonversi dulu (`ffmpeg -i cover.png -q:v 2 cover.jpg`). Tanpa sampul publik → pakai `thumb_offset` (ms) pada frame terbaik.
4. Spesifikasi IG: MP4/MOV, ≤1 GB, 3 dtk–15 menit, 9:16; caption ≤2.200 karakter; `share_to_feed: true`.
5. Jadwalkan dengan `send_later` pada jam tayang (zona `Asia/Makassar`); saat terpicu → `create_video_post` → tunggu selesai → ambil `media_id` & permalink lewat `get_data` → `create_comment` (komentar pertama) → kirim checklist manual 12a ke Pak Dir.
6. **Trial Reel** (`trial_params`, hanya tampil ke non-follower) dipakai hanya untuk uji A/B atas izin Pak Dir (mis. dua versi hook).
7. Windsor masih **paket TRIAL** (18 Nov 2026): data bisa tertunda (cache, tanpa `force_refresh`) dan koneksi bisa putus saat trial habis. Kalau aksi gagal → laporkan, Pak Dir unggah manual dari paket kirim.

### 12c-2. Pelajaran Teknis Posting #05 (19 Nov 2026) [WAJIB]
- **27 Nov (#10):** dicoba posting otomatis atas permintaan Pak Dir → gagal: video 3,9 MB (versi kecil 2-pass 450k, kualitas masih bersih) tetap di atas batas ±3,1 MB per panggilan, dan `share_file anyoneWithLink` ditolak sistem izin sesi. Pak Dir memilih unggah manual. Posting otomatis hanya bisa bila Pak Dir sendiri menaruh video di Drive + membuka akses link.
- **Konektor Drive Claude hanya bisa mengunggah ±3 MB per file** → video (10–15 MB) TIDAK bisa diunggah Claude ke Drive. Video harus diunggah manual ke `Dalam Gigi/Siap Tayang` (atau pakai hosting lain, mis. repo publik + GitHub Pages bila Pak Dir buat).
- Link yang terbukti diterima Instagram: `https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t` (file `anyoneWithLink` reader). Container ini tidak bisa mengecek link Drive (proxy memblokir), jadi cek izin dengan `get_file_permissions`.
- `create_video_post` bisa **timeout 60 dtk padahal berhasil**. JANGAN ulang. Cek `media_count` (user_info, data segar) lalu ambil media_id dengan `get_data` `date_from`=hari ini (field berbeda dari tarikan sebelumnya supaya tidak kena cache).
- Sampul `cover_url` harus JPEG publik; PNG di Drive tidak bisa → pakai `thumb_offset` (ms) atau unggah sampul JPEG (<3 MB, bisa lewat konektor).

### 12d. Checklist Caption (sebelum tayang)

- [ ] Kalimat pertama = hook yang sama dengan video
- [ ] Daftar bernomor rapi (`1. ` dengan spasi), tiap anjuran ada caranya
- [ ] Pertanyaan komentar sama dengan di video + "Pertanyaan terbanyak kita jadikan video berikutnya"
- [ ] Ajakan **simpan + follow @dalamgigi** ada
- [ ] **MAKSIMAL 5 hashtag**, urutan baku `#dalamgigi #faktagigi #makassar` + 2 topik (temuan Audit 27 Nov: hashtag ke-6 dst. selalu kehilangan # saat diunggah, terjadi di #01, #02, #08, #10)
- [ ] Semua hashtag pakai `#` (pelajaran #01/#02: `scaling makassar` tanpa #), **#makassar wajib**
- [ ] **Maksimal 5 hashtag, #makassar di antara 5 itu** (temuan 27 Nov: di #01, #02, #08, #10 yang diunggah manual, hashtag ke-6 dst. selalu kehilangan tanda #. Pola konsisten → batas 5 hashtag per postingan di Instagram). Urutan baku: #dalamgigi #faktagigi #makassar + 2 topik.
- [ ] Tanpa harga, promo, "chat admin", ajakan ke klinik
- [ ] ≤2.200 karakter
- [ ] **Caption dikirim ke Pak Dir sebagai teks polos siap salin** (blok kode di chat, bukan hanya file .md), angka `1. 2. 3.` bukan emoji keycap, hashtag satu baris di akhir. Pelajaran 25 Nov: caption #08 terbit dengan `benanggigi makassar` tanpa #, #09 terbit tanpa cara bernomor & tanpa #makassar padahal file benar → bagian hilang saat disalin. Setelah terbit, cocokkan caption yang tayang dengan file.

## 13. Evaluasi & Target [USULAN 18 Nov 2026, dari audit 3 video pertama]

**Patokan awal (audit 18 Nov):**

| # | Views | Rata-rata tonton | Skip <3 dtk | Simpan | Bagikan | Jam tayang |
|---|---|---|---|---|---|---|
| 01 | 10.609 | 24,6 dtk / 66 (37%) | 26% | 57 | 15 | 18.16 |
| 02 | 6.856 | 23,3 dtk / 72 (32%) | 28% | 49 | 36 | 16.44 |
| 04 | 1.723 (<24 jam) | 19,4 dtk / 75 (26%) | 47% | 11 | 12 | 11.50 |

Total jangkauan ±17 ribu → hanya **18 follower** (0,1%). Masalah utama akun = **penonton tidak jadi follower**, bukan jangkauan.

**Target per video (cek +72 jam):**

| Ukuran | Target | Bila gagal |
|---|---|---|
| Skip <3 dtk | ≤30% | Hook diganti: fakta + visual bergerak di detik 0, tanpa kalimat pembuka |
| Rata-rata tonton | ≥40% durasi | Potong bagian proses yang mengulang |
| Disimpan | ≥0,6% jangkauan | Solusi kurang konkret |
| Dibagikan | ≥0,3% jangkauan | Kurang "oh ternyata" / kurang relatable |
| Follower baru | ≥0,5% jangkauan | Perkuat ajakan follow + identitas seri |

**Keputusan dari audit:**
1. Ajakan follow wajib di video **dan** caption (sudah sejak #04/#05).
2. **Uji durasi [DISEPAKATI]:** #06 (Behel menggeser gigi) dibuat versi **40–45 dtk** (satu proses inti + 2 cara). Bandingkan rata-rata tonton & % selesai dengan #01/#02 sebelum mengubah aturan durasi 50–70 dtk di bagian 2.
3. Semua video tayang **19.00–21.00 WITA** (belum pernah terpenuhi di #01–#04).
4. Pola #02 (benda kecil → ternyata besar di dalam) paling banyak dibagikan → prioritaskan topik yang punya "pembalikan" serupa.
5. Profil: ganti nama tampilan jadi **"Dalam Gigi | Fakta Gigi 3D"** (kolom nama ikut dicari di IG) [DISEPAKATI, eksekusi manual Pak Dir].
6. Setiap evaluasi ditulis ringkas di log (bagian 9) + pelajaran baru di bagian 11.

### 13b. Laporan Mingguan #1 (Senin 23 Nov 2026, data s.d. 22 Nov)
Follower 44 (18 → 44 sejak 18 Nov) · 5 reel · total views 81,8 rb · perkiraan like ±1,7 rb (2,1%).
| # | Views | Tonton rata2 | Skip | Simpan | Bagikan | ±Like |
|---|---|---|---|---|---|---|
| 01 | 13.083 | 24,2 dtk (37%) | 26,5% | 77 | 22 | ±290 |
| 02 | 7.622 | 23,2 dtk (32%) | 28,6% | 57 | 46 | ±275 |
| 04 | 2.279 | 17,9 dtk (24%) | 50,9% | 17 | 16 | ±60 |
| 05 | **56.695** | 25,4 dtk (34%) | 31% | 161 | 97 | ±1.070 |
| 06 (36 jam) | 2.092 | 21,5 dtk (29%) | 33,7% | 6 | 2 | ±35 |
KPI 30 hari: views 82% ✅ · like 58% ⚠️ (rate 2,1% < 3%) · follower 9% ❌ (44/500).
Temuan: (1) #05 viral 50 rb jangkauan tapi follower hanya +±20 → konversi follow ±0,05% = masalah utama; (2) hook kontra ("Justru bagian itu yang paling perlu disikat") & "kecil→besar" (#02) menang, pembuka "sakit" kalah (#04); (3) caption #06 dipangkas tanpa isi/cara → simpan 0,3% (terendah).
**Keputusan [DISEPAKATI Pak Dir 23 Nov 2026, "OK 123"] — berlaku untuk semua video mulai 23 Nov:**
1. **Mesin follow:** label "DALAM GIGI #NN" di pojok tiap video & sampul; alasan follow di ±detik 3–5 DAN di penutup. **Revisi Pak Dir 23 Nov: JANGAN pakai kalimat "tiap 2 hari"**; pakai "Follow Dalam Gigi, ya." (awal) dan "Jangan lupa follow, ya." (penutup). Pak Dir menyematkan #05, #01, #02 di grid (manual).
2. **Hook:** pola membalik anggapan ("justru…") atau "kecil ternyata besar". Jangan membuka dengan kata "sakit".
3. **Caption lengkap** (bagian 6): hook → isi 2 baris → cara bernomor → pertanyaan komentar → simpan & follow → 5–7 hashtag dengan #makassar. Caption pendek dilarang (pelajaran #06: simpan 0,3%).

### 13c. Laporan Mingguan #2 (Senin 30 Nov 2026, data 22–28 Nov)
Follower 54 (+10) · 9 reel · views minggu ini 13,6 rb (target ≥25 rb ❌) · KPI 30 hari: views 95,9 rb (96%, ditopang #05) ✅ · like ±2,0 rb (rate 2,1%) ⚠️ · follower 54/500 ❌.
| # | Views | Tonton rata2 | Skip | Simpan | Bagikan |
|---|---|---|---|---|---|
| 06 bau mulut | 2.119 | 21,5 dtk | 33,6% | 7 | 2 |
| 08 makanan nyangkut (88 dtk) | 1.431 | 26,0 dtk | 37,8% | 2 | 0 |
| 09 sikat keras→ngilu | 1.151 | 11,5 dtk | 35,9% | 2 | 2 |
| 10 kopi | 904 | 16,1 dtk | 41,5% | 4 | 1 |
| 11 jangan kumur (13 jam) | 1.372 | 23,5 dtk | 37,1% | 7 | 3 |
Temuan: semua reel setelah #05 tertahan 1–2 rb views; skip naik dari 26–31% (minggu 1) ke 34–42% → 3 detik pertama melemah; rata-rata tonton tetap ±23–26 dtk berapa pun durasinya → video panjang = persentase tonton rendah.
Usulan keputusan (menunggu OK): (1) 2 opsi hook per video, target skip ≤30%, pembuka = fakta mengejutkan + visual bergerak; (2) durasi video utama 35–45 dtk; (3) sekuel pola #05 (kebiasaan harian yang ternyata salah).

### 13d. Laporan Mingguan #3 (Senin 7 Des 2026, data 29 Nov–5 Des)
Follower 65 (+11) · 13 reel · views minggu ini 10,1 rb (target ≥25 rb ❌) · like rate ±1,9% ⚠️ · follower 65/500 ❌.
| # | Views | Tonton rata2 | Skip | Simpan | Bagikan |
|---|---|---|---|---|---|
| 11 jangan kumur | 1.518 | 22,6 dtk | 37,2% | **12** | 3 |
| 12 scaling bikin goyang? | 1.497 | 15,4 dtk | 35,1% | 5 | 1 |
| 13 bruxism | 1.502 | 13,5 dtk | 45,8% | 4 | **6** |
| 14 sejarah bor gigi | 1.338 | 17,5 dtk | 40,8% | 0 | 0 |
| 15 sejarah kunci cabut (6 Des, 13 jam) | 522 | 11,7 dtk | 50,9% | 1 | 0 |
Temuan: seri "Sejarah Gigi" (#14, #15) paling lemah: tanpa "cara malam ini" → simpan 0–1, skip 41–51%; menyimpang dari Uji Value 1b (#2, #3). Kebiasaan harian yang ternyata salah (#11) tetap paling banyak disimpan. Ajakan "kirim ke yang krek-krek" (#13) memicu bagikan terbanyak.
Usulan (menunggu OK): (1) hentikan/batasi seri Sejarah Gigi (maks 1 per 2 minggu, wajib ada pelajaran praktis); (2) 2 opsi hook, target skip ≤30%; (3) video utama 35–45 dtk.

### 13e. Laporan Mingguan #4 (Senin 14 Des 2026, data 6–12 Des)
Follower 73 (+8) · 20 reel · views minggu ini 9,9 rb ❌ · like rate ±2,4% ⚠️.
Terbaik: tambal gigi sakit? (simpan 8, bagikan 4) & behel (1.645 views, tonton 28,6 dtk). Terlemah: sejarah kunci cabut (621 views, skip 50%) & mitos cabut atas bikin buta (tonton 14,6 dtk). Hook terbaik minggu ini: sejarah gigi palsu (skip 26%) tapi simpan rendah. Rata-rata tonton naik ke 22–30 dtk di video berproses (behel, bungsu).
Usulan: prioritaskan topik praktis yang dekat keluhan pasien (tambal, behel, gigi copot); seri sejarah maks 1/minggu; pakai pola hook pertanyaan + plot twist (gigi palsu, bungsu).

## 14. Strategi Pertumbuhan & KPI (TOFU / Awareness) [DISEPAKATI 18 Nov 2026]

**Tujuan akun:** awareness. Orang Makassar kenal & ingat "Dalam Gigi oleh Ruma Dental". **KPI utama: Views, Like, Follow.** Indikator pendukung (penyebab): skip <3 dtk, rata-rata tonton, simpan, bagikan, komentar.

### 14a. KPI 30 hari (19 Nov – 18 Des 2026): disesuaikan untuk ±15 Reel (selang 1 hari)
Baseline: 3 video, ±19 rb views, rata-rata ±6 rb views/video 3D, 18 follower, like ±2,5% views.

| KPI | Minimum | **Target** | Stretch |
|---|---|---|---|
| Total views / 30 hari | 60 rb | **100 rb** | 200 rb |
| Median views video 3D utama | 3 rb | **5 rb** | 10 rb |
| Like rate (like ÷ views) | 2,5% | **3%** | 4% |
| Total like / 30 hari | 1.500 | **3.000** | 8.000 |
| Follower (dari 18) | 250 | **500** | 1.000 |
| Konversi follow (follower baru ÷ jangkauan) | 0,3% | **0,5%** | 1% |

Mingguan (3–4 Reel): views ≥25 rb, follower +120. Catatan: API Windsor tidak memberi angka like langsung untuk reel → like = `media_reel_total_interactions` − simpan − bagikan − komentar (perkiraan); cocokkan dengan aplikasi bila selisih.

### 14b. Format: FULL REELS motion 3D [DISEPAKATI 18 Nov 2026]
Tanpa carousel/foto. Semua konten = Reel motion 3D gaya @dalamgigi (narasi Ricky, SFX, subtitle kinetik).

**Jadwal selang 1 hari [DISEPAKATI 19 Nov 2026]:** urutan bergantian **Utama → Pendek → Utama → Pendek**. Tabel di bawah = menu format; hari diikuti tanggal tayang, bukan nama hari. Pendek dipilih bergilir: Mitos vs Fakta → Jawab Komentar → 1 Fakta 1 Visual → Tebak → Daur ulang.


| Hari | Format Reel | Durasi | Biaya produksi |
|---|---|---|---|
| Senin | **Video 3D utama** (Kenapa/Gimana) | 40–60 dtk | Tinggi |
| Selasa | **Mitos vs Fakta** (1 mitos → "faktanya…" → 1 visual proses) | 15–25 dtk | Sedang |
| Rabu | **1 Fakta 1 Visual**, pakai ulang scene pustaka | 15–25 dtk | Rendah |
| Kamis | **Video 3D utama** | 40–60 dtk | Tinggi |
| Jumat | **Jawab Komentar** (pertanyaan penonton) | 20–35 dtk | Sedang |
| Sabtu | **Tebak/kuis** ("Menurutmu gigi mana…?" jeda 2 dtk → jawaban) | 15–20 dtk | Rendah |
| Minggu | **Daur ulang pemenang**: potongan video terbaik + hook baru, sebagai Trial Reel | 15–30 dtk | Rendah |

Reel pendek (15–35 dtk) tetap lolos Uji Value (1b) versi ringkas: 1 proses + 1 cara. Aturan durasi 50–70 dtk (bagian 2) hanya untuk video utama, dan sedang diuji turun ke 40–45 dtk (bagian 13).

Semua format tetap lolos Uji Value (1b), aturan isi (2), dan validasi fakta Pak Dir.

### 14c. Mesin Follow (masalah utama: 0,1%)
1. Identitas seri: label kecil "DALAM GIGI #NN" di pojok kiri atas tiap video/sampul; grid seragam (bagian 5).
2. Ajakan follow dengan alasan: "Follow, tiap hari satu hal soal gigi yang jarang dibahas."
3. Profil: 3 postingan disematkan di grid (#01, #02, terbaik terbaru); Sorotan Story "Mulai di sini".
4. Siklus komentar → video: request penonton dijawab tiap Jumat, pengusul dibalas "Sudah kami jawab 🙌".

### 14d. Distribusi & Uji
- **Trial Reel**: uji 2 hook untuk topik yang sama; hook pemenang (skip lebih rendah) jadi versi utama.
- TikTok: unggah ulang manual tiap video (format yang sama, hashtag TikTok).
- **Tidak dipakai** (keputusan Pak Dir 18 Nov 2026): Collab/Story Ruma, boost berbayar, retarget iklan Ruma. Pertumbuhan murni organik.

### 14e. Laporan
- Harian (setelah unggah +1 jam): balas komentar, ringkasan singkat.
- **Senin 07.35 WITA: laporan mingguan** [AKTIF, jadwal otomatis `trig_015b45txWH6yDG6PUv3nFFNR`, masuk ke sesi "Audit akun dan upload otomatis"] (views, like, follow vs target, 3 video terbaik/terburuk + penyebab, keputusan minggu ini).
- Akhir 30 hari: evaluasi apakah ritme harian dipertahankan (kualitas > kuantitas bila median views turun >30%).

## 15. Mesin Produksi Mingguan Otomatis [ARSIP: dimatikan 20 Nov 2026, lihat bagian 00]

Tujuan: Pak Dir cukup **1 kali persetujuan per minggu**; sisanya (produksi, unggah, posting, balas komentar ringan, laporan) jalan sendiri.

| Kapan | Siapa | Apa |
|---|---|---|
| Jumat | Claude | Siapkan **paket minggu depan**: 7 naskah (sesuai 14b) + papan gambar + daftar fakta medis yang perlu divalidasi, dalam 1 pesan |
| Sabtu/Minggu | **Pak Dir** (±15 menit) | Balas "OK semua" atau koreksi per nomor. Ini satu-satunya gerbang manusia (fakta medis & nama Ruma) |
| Minggu–Senin | Claude | Narasi ElevenLabs, render, QC 4 lapis, sampul, caption (checklist 12d) → unggah ke Drive `Dalam Gigi/Siap Tayang` |
| Selang 1 hari 19.00 WITA | Claude (jadwal otomatis) | Posting reel hari itu + komentar pertama → kirim ringkasan singkat |
| Hari tayang 20.15 WITA | Claude (jadwal otomatis) | Cek komentar, balas yang ringan (12b), tahan yang sensitif untuk Pak Dir |
| Senin 07.35 WITA | Claude (jadwal otomatis, AKTIF) | Laporan mingguan |
| HP Pak Dir (±1 menit/hari) | **Pak Dir/admin** | Sematkan komentar pertama, tag lokasi (opsional), unggah ulang ke TikTok |

Syarat teknis:
- **Satu sesi produksi + posting** (sesi "Audit akun dan upload otomatis") karena sesi ini yang memegang konektor Windsor, Drive, dan repo. Sesi lain tidak bisa saling ambil file (container terpisah); file video hanya bisa dipindah lewat Drive.
- File video tidak masuk Git; stok tayang ada di Drive `Dalam Gigi/Siap Tayang`, nama `dalamgigi-NN-topik-vN.mp4` + `-caption.md`. Setelah tayang → pindah ke `Dalam Gigi/Sudah Tayang`.
- Konektor ElevenLabs sering minta masuk ulang; bila putus, produksi narasi berhenti dan Pak Dir diberi tahu (tanpa suara pengganti).
- Windsor paket TRIAL: bila habis, posting otomatis berhenti → paket kirim tetap tersedia di Drive untuk diunggah manual.

## 16. Alur Hari Upload [DIPERBARUI 20 Nov 2026 di chat produksi, menggantikan aturan Drive 19 Nov; lihat juga bagian 00]

Keputusan Pak Dir 20 Nov:
- **Konten dibuat di hari upload.** Tayang 19.00 WITA → video harus jadi paling lambat **12.00 WITA**.
- **Komentar didahulukan:** kalau ada request topik di komentar (lolos Uji Value), itu yang dibuat; topik cadangan di tabel rencana ditunda ke upload berikutnya. Tidak ada request → pakai topik cadangan.
- **Pengingat:** scheduled task "Pengingat konten @dalamgigi" (`trig_01HMF5MWDpTMx9UFZKA3cdkr`), 08.33 WITA tiap tanggal ganjil, masuk ke chat produksi ini.
- Target jam: naskah + papan di-OK ±10.30 → narasi + render (±30–45 mnt) → QC → kirim.
- **Tidak diunggah ke Google Drive.** mp4 + sampul + caption dikirim langsung ke Pak Dir di chat; Pak Dir upload sendiri.
- Topik cadangan disiapkan lebih awal sampai tahap papan gambar, supaya hari-H tinggal narasi + render.
