---
name: desain-grafis-ruma
description: Desain grafis statis Klinik Gigi Ruma Dental (feed 3:4, story 9:16, sampul carousel, promo, before-after, pengumuman/info jadwal, tebak, polling, istilah). Semua desain dibuat dari template gaya rubrik di templates/rubrik/ (Mint untuk konten harian, Turquoise untuk promo/pengumuman, Deep Teal hanya huruf/logo, Montserrat, logo kiri atas, satu benda utama). Gunakan setiap kali Dir atau staf minta poster, desain feed/story, carousel, materi iklan statis, pengumuman, atau grafis pendamping video untuk Ruma Dental. Pakai bersama skill ruma-dental-video untuk data resmi.
---

# Desain Grafis Ruma Dental

Sapaan mengikuti **Peran pengguna** di CLAUDE.md (pemilik disapa "Dir"/"Pak Dir", staf disapa dengan namanya; "Pak Dir" di skill ini = pemilik). Panduan resmi: `references/panduan-visual-ruma.md` (**wajib**; sumber Canva `DAHbTZUHi_Q`, versi 20 Nov 2026). Data resmi (harga, alamat, WA, SOP) diambil dari skill `ruma-dental-video` bagian 4.

> **Pembaruan 1 Jan 2027 (acuan: postingan Instagram Ruma yang disetujui Dir 31 Des 2026).** `before-after.html` dan `pengumuman-story.html` sudah diganti: latar foto ruang klinik **buram** di bawah lapisan Mint, judul dua suara dengan garis Turquoise di kata kunci, satu kartu putih. Before-after = satu kartu berisi dua foto besar. Story = kartu **lurus**, blok Turquoise di bawah berisi WA, Instagram, dan alamat (Jl. Rusa No. 65A). Jenis lain tetap memakai template rubrik; lihat dulu postingan terakhir akun supaya senada.

## 0. GAYA BAKU RUBRIK [KEPUTUSAN Pak Dir 2 Des 2026: "masukkan semua di skill, tidak keluar dari skill ini"]

**Semua desain grafis Ruma (feed, sampul carousel, promo, before-after, pengumuman, story) dibuat dari template di `templates/rubrik/`.** Jangan membuat gaya baru di luar ini; kalau ada kebutuhan yang belum ada templatenya, turunkan dari template terdekat dengan aturan di bawah, lalu tunjukkan ke Pak Dir sebelum dipakai. Thumbnail Reels **tidak berubah** (tetap `ruma-dental-video/assets/thumbnail/thumb.html`, disukai Pak Dir).

**Template siap pakai** (ukuran desain 540 px, hasil render 2x):
| File | Rubrik | Warna | Hasil |
|---|---|---|---|
| `tebak-3-clue.html` | Tebak alat/benda dari 3 clue | Mint | 1080×1440 |
| `kamu-tim-mana.html` | Polling A/B "kamu tim mana?" | Mint | 1080×1440 |
| `istilah-dokter-gigi.html` | Sampul carousel edukasi (slide isi pakai gaya v2 di 0b) | Mint + lantai Turquoise | 1080×1440 |
| `before-after.html` | Sebelum & sesudah | Mint + lantai Turquoise | 1080×1440 |
| `promo.html` | Promo layanan | **Turquoise** | 1080×1440 |
| `pengumuman-feed.html` | Pengumuman (contoh: perubahan jam layanan) | **Turquoise** | 1080×1440 |
| `pengumuman-story.html` | Pengumuman versi story | **Turquoise** | 1080×1920 |

**Platform:** template rubrik untuk **Instagram** (feed + story). **TikTok Ruma full video** (keputusan Pak Dir 3 Des 2026), jadi tidak ada template foto TikTok; sampul TikTok memakai thumbnail Reels (`ruma-dental-video` bagian 10, catatan TikTok).

**Cara pakai:** salin **satu file** template ke `proyek/<slug>/` (file asli di skill tidak diubah; bila proyek itu juga punya video, taruh di `proyek/<slug>/desain/`), ganti teks (dan foto) sesuai komentar di kepala file, lalu jalankan `node .claude/skills/desain-grafis-ruma/templates/rubrik/render.js proyek/<slug>/<file>.html --out proyek/<slug>/out`. `rubrik.css`, `aset/`, `fonts/` otomatis diambil dari folder template, jadi jalurnya tidak perlu diubah. Skrip melaporkan gambar yang tidak ditemukan. Foto pasien ditaruh di `foto/` (diabaikan git, sumbernya dicatat di `FOTO.md`). Tunjukkan dulu di kanvas/PNG, **ACC dulu, baru render final**.

**Aturan warna (keputusan Pak Dir 2 Des 2026: "pakai warna yang lebih muda; Deep Teal sebagai latar terlalu tua"):**
| Warna | Tugas | Catatan |
|---|---|---|
| **Mint #E8F8F6** | Latar konten harian: edukasi, tebak, polling, istilah, before-after | Warna dominan grid |
| **Turquoise #28CDBD** | Latar **momen**: promo, pengumuman, info jadwal. Juga "lantai" (blok bawah) di before-after dan istilah | Supaya promo/pengumuman langsung beda di grid. Teks di atasnya **Deep Teal** (≈4,6:1), **jangan putih** (≈2:1, gagal) |
| **Deep Teal #354B49** | Hanya huruf, logo satu warna (`aset/logo-deep.png` di latar Turquoise), pil kecil/tombol WA | **Tidak dipakai sebagai latar atau blok besar** |
| Kertas #FFFDF8 | Kartu dan bingkai foto cetak | |
| Silver #54665D | Teks pendukung kecil di latar Mint/Kertas | |

**Rumus rubrik (berlaku untuk semua template):**
- **Logo kiri atas** (36 px desain). Di Mint: logo asli. Di Turquoise: `logo-deep.png`. Tanpa kotak putih di belakang logo.
- **Judul dua suara:** baris 1 Montserrat **800** tegak, baris 2 Montserrat **300 miring**, ±46–56 px desain. Maks. ±6 kata. Label kecil 16–20 px di atas judul boleh (bukan pil).
- **Satu benda utama yang miring dan berbayangan** per desain (shade guide, kartu jam, foto sesudah, foto cetak promo). Kartu/benda lain **datar tanpa bayangan**. Bayangan memakai warna Deep Teal transparan, bukan hitam.
- **Benda asli Ruma** sebagai pemanis yang keluar dari bingkai (cutout shade guide, kursi, foto ruang tunggu, daun mural). Tidak memakai ikon, emoji, ilustrasi stok, atau lingkaran hiasan.
- **Motif daun mural** (`aset/daun.png`) tipis (opacity 0,2–0,45) di tepi, tidak menimpa teks.
- **Teks terkecil 13 px desain (= 26 px hasil)**; isi 15–20 px desain.
- **Ajakan** berupa kalimat tenang di bawah ("Tulis tebakanmu di kolom komentar.", "Chat admin untuk atur ulang jadwal."), bukan tombol bergaya iklan. Pengecualian: pil WA Deep Teal di story pengumuman/promo.
- **Nomor clue 01–03** hanya di rubrik tebak (fungsional, urutan clue), bukan untuk daftar biasa.
- **Data** (harga, WA, alamat, kuota, jam) hanya dari `ruma-dental-video` bagian 4 atau dari Pak Dir di sesi itu. Yang belum pasti ditulis `[hari, tanggal]`, `[jam tutup]`, dan dilarang terbit sebelum diisi. Isi klinis (clue, polling kesehatan, istilah) diberi komentar `[VALIDASI DOKTER]` sampai di-OK dokter.
- **Before-after:** organik saja, izin tertulis, tanpa filter; foto sesudah = benda utama; catatan "Hasil tiap orang bisa berbeda-beda." wajib.
- **Grid profil:** 2 Reels (thumbnail gelap) + 1 feed rubrik per baris; feed bergantian Mint dan sesekali Turquoise (promo/pengumuman). Contoh hidup: kanvas desain "Gaya Feed Ruma" (artifact RnkuRNhw83L8cA5YsS86ze).
- **Dial antislop:** ENERGY 2 / RHYTHM 2 / MOTION 1 (motion video: 2.5D).
- **Cek sebelum kirim:** render tanpa "GAMBAR TIDAK ADA", tidak ada teks tertimpa benda/foto, teks ≥ 26 px hasil, kontras Deep Teal di atas Turquoise/Mint, tanpa tanda pisah panjang, placeholder `[...]` sudah terisi. Riwayat keputusan: `anti-slop/audit-003-2026-12-02.md`.

## 0b. Gaya v2 kartu kertas [DISETUJUI Pak Dir 2 Des 2026] (dasar rubrik; dipakai untuk slide isi carousel)

Dipakai untuk **slide isi carousel** dan info panjang (contoh `carousel-scaling.html`, `feed-info-persiapan.html`). Warna, logo, dan judul mengikuti bagian 0 bila berbeda. Template lama di bagian 3 = **arsip** (hanya untuk merevisi desain yang sudah terbit).

**File:** `templates/v2/ruma-v2.css` (semua aturan + alasan), contoh: `templates/v2/carousel-scaling.html`, `feed-info-persiapan.html`, `beforeafter-bleaching.html`. Proyek baru: `output/desain/<slug>/` berisi HTML yang menautkan `../../../.claude/skills/desain-grafis-ruma/templates/v2/ruma-v2.css`, foto di `<slug>/foto/` (tidak masuk repo, catat sumber di `FOTO.md`), hasil di `<slug>/out/`.

| Unsur | Aturan | Alasan (R-31) |
|---|---|---|
| Ukuran | Feed & carousel **3:4 (1080×1440)**; story 1080×1920 bila diminta | Tampil utuh di grid profil |
| Latar | **Mint #E8F8F6** | Warna resmi Ruma; beda dari latar putih UPG di grid |
| Benda khas | **Kartu kertas** krem #FFFDF8 (kartu klinik) + **foto cetak** berbingkai putih | Kesan dibuat tangan, padanan kalem kertas+selotip UPG |
| Fokus | **Satu benda utama per slide** (`.utama`: bayangan + miring 1–3°); benda lain `.datar` (tanpa bayangan) | Satu titik fokus, tidak "semua melayang" |
| Aksen | **Garis atap Turquoise** di bawah 1 kata/frasa kunci (`.kunci`) | Dari bentuk atap logo; bukan stabilo agar tidak mirip UPG |
| Motif | **Daun mural asli** `motif-daun-mural.png` (jiplak dinding Ruma IMG_19), tipis di tepi, tidak menimpa teks/nomor | Motif milik Ruma, bukan hiasan karangan |
| Logo | **Kiri atas** selalu; di atas foto gelap logo putih | Searah thumbnail Reels yang di-ACC |
| Huruf | Montserrat (pengganti Neue Montreal, keputusan Pak Dir 2 Des 2026) | Pasangan font resmi |
| Teks | Judul 84–104 px maks. ±6 kata; isi ≥34 px; **tidak ada teks < 24 px** | Terbaca di HP |
| Panjang | **Carousel maks. ±4 slide**, satu ide per slide, tanpa slide pengisi | Keputusan Pak Dir 2 Des 2026 |
| Komposisi | Bergantian antar slide: **A** judul + foto cetak utama; **B** judul + kartu utama (+ motif daun); **C** foto rata penuh di atas + kartu utama menimpa | RHYTHM 2: konsisten tapi tidak satu template |
| Dilarang | Lingkaran hiasan, strip foto bergradasi + tombol CTA, ikon/emoji, daftar bernomor generik, tanda pisah panjang | Pola desain AI (audit antislop 002) |
| Ajakan | Kalimat tenang di bawah ("Simpan untuk nanti, atau tanya dulu lewat DM."), bukan tombol | Nada Ruma |
| Isi klinis | Belum di-OK dokter → beri komentar `[VALIDASI DOKTER]` di HTML; jangan tayang sebelum OK | Kejujuran (R-38) |
| Before-after | Organik saja, izin tertulis, tanpa filter; foto **sesudah** = benda utama; lingkaran penanda hanya bila satu gigi dirawat; catatan "Hasil tiap orang bisa berbeda-beda." | Aturan Pak Dir |

**Grid profil (keputusan Pak Dir 2 Des 2026):** pola **2 Reels + 1 feed per baris**, feed di kolom kanan. Reels = thumbnail gelap (template `ruma-dental-video/assets/thumbnail/thumb.html`, judul ≤ y 1590); feed = Mint terang gaya v2. Simulasi: `output/desain/arsip/trial-gaya-baru/profil-ig-v2.html`.
**Motion:** 2.5D (lapisan foto + teks bergerak), bukan 3D.
**Dial antislop:** ENERGY 1 / RHYTHM 2 / MOTION 1.
**Render:** buka HTML di Playwright 1080×1440, `document.fonts.ready`, screenshot tiap `section.k`. Cek: tidak ada gambar rusak, tidak ada teks < 24 px, logo/teks tidak tertimpa motif atau foto.

## 1. Aturan Visual [RESMI]
- Font grafis **dan** video: **Neue Montreal** (judul Bold, subjudul Regular) + **Montserrat** (isi). Berlaku sejak 20 Nov 2026; Poppins + Open Sans **tidak dipakai lagi**.
- File Neue Montreal belum ada (font berbayar). Sampai file berlisensi tersedia: render lokal pakai **Montserrat** untuk judul dan isi; desain yang wajib Neue Montreal dikerjakan di Canva.
- Template `templates/behel/gfx.html` **sudah Montserrat** (20 Nov 2026, font di `templates/behel/fonts/`; ganti src keluarga `P` saja saat Neue Montreal tersedia). Template draf lama `poster-*.html` (Poppins + Open Sans) **dihapus 2 Des 2026**.
- Silver Grey resmi **#54665D** (bukan #B3B3B3) untuk garis/elemen pendukung.
- Warna: teks **Deep Teal #354B49**; **Turquoise #28CDBD** untuk latar momen/blok/chip (teks di atasnya Deep Teal, **jangan** Turquoise sebagai warna teks); latar dominan **Mint White #E8F8F6** (pembagian tugas warna: bagian 0). Tanpa oranye (warna UPG #FA7209). Konten Ruma tidak di-mirror ke akun GrowWith.
- Maks. 2 keluarga font, hindari HURUF KAPITAL SEMUA, hierarki ukuran sesuai panduan (headline 64–90 px pada 1080×1350).
- Logo asli (`../ruma-dental-video/assets` / `card_logo.png`), tanpa ubah proporsi.
- Bingkai foto bentuk **atap** (clip-path) khas Ruma.
- **Desain Ruma tidak memakai gaya baku UPG** (kertas sobek, selotip, stabilo oranye, Courier/Nunito).

## 2. Aturan Isi [DISEPAKATI 18 Nov 2026]
- Foto dari footage asli Ruma; **wajah dokter tidak ditampilkan** (dari belakang/bahu, tangan bekerja, close-up gigi berbehel). MOFU menonjolkan dokter **sedang bekerja/konsul**, bukan wajah pasien saja.
- **Wajah orang tidak boleh terpotong** kartu/teks (cek dahi–dagu utuh).
- Atribut brand lain (seragam UPG) dan data pasien (label rontgen) **wajib di-blur** sebelum dipakai.
- Bahasa tenang & jelas sesuai positioning premium; hindari "tanpa harus lunas", "murah".
- Klaim mengikuti aturan iklan kesehatan (tanpa janji hasil, tanpa before/after, hook bukan pertanyaan pribadi).
- Story 9:16: semua teks penting di **y 270–1620** (zona aman); isi panjang diringkas satu baris. Feed 4:5: tombol & kartu tidak bertumpuk.

## 3. Template lama (behel, scaling) [hanya untuk merevisi desain yang sudah terbit; desain baru pakai bagian 0]
- **`templates/behel/gfx.html` + `shot.js`** (terbukti 18 Nov 2026, dirapikan 2 Des 2026 dari audit antislop 001): varian B (foto admin + label "Pertanyaan yang sering masuk:" tanpa avatar/gelembung komentar + kartu harga), C (foto perawatan + kartu harga), M (MOFU 3 langkah, tanpa harga), format feed & story. Ganti foto/teks per layanan di objek `V`. Judul feed 56 px dan harga 84 px (harga = satu fokus terbesar); blok Turquoise judul hanya kata kunci, satu baris; daftar "Sudah termasuk" ditulis ringkas satu paragraf; teks bantu Silver Grey `--silver` #54665D.
  - **Foto yang harus disalin dari Drive ke `templates/behel/` sebelum render** (tidak ada di repo): `adm_2.2.jpg` (varian B, admin di depan papan logo), `c_4403.jpg` (varian C, foto perawatan), `c_4406_1.5.jpg` (varian M, gigi berbehel/dokter bekerja tanpa wajah). Sumber: folder footage behel Ruma (`references/footage.md` di `ruma-dental-video`). Bila belum ada, template menampilkan placeholder jujur `[FOTO ADMIN]` / `[FOTO PERAWATAN]` / `[FOTO GIGI BERBEHEL]`; jangan diganti foto lain diam-diam (foto pengganti hanya untuk cek tata letak, tidak dikirim).
  - Render: `python3 -m http.server 8766` di folder `templates/behel/`, lalu `node shot.js` (URL `http://localhost:8766/gfx.html`). `card_logo.png` sudah ada di folder ini.
- Template lama `poster-*.html`, `ruma.css` (krem + Outfit) dan `scripts/render.js` **dihapus 2 Des 2026** (tidak sesuai palet/font resmi). **Template Ruma baru (carousel dll.) disusun tim marketing** (keputusan Pak Dir 2 Des 2026): mulai dari template rubrik bagian 0 (keputusan Pak Dir 2 Des 2026: desain Ruma tidak keluar dari skill ini), cek `gerbang-mutu.md` + antislop, kirim sebagai usulan (cabang `usulan/<nama>-template-<jenis>`); masuk `templates/` setelah ACC Pak Dir.

- **`templates/scaling/gfx.html` + `shot.js`** (21 Nov 2026): **ARSIP v1, jangan dipakai** (foto close-up klinis 9740 dikoreksi Pak Dir; pengganti: `promo.html` K2). Isi: hook "Rajin sikat gigi, belum tentu bebas karang.", harga ~~Rp250.000–350.000~~ Rp200.000, kuota terbatas (tanpa batas waktu tertulis; "khusus bulan ini" dihapus 2 Des 2026), 3 tanda perlu scaling, footer WA + IG @rumadentalmks + alamat.
- **`templates/scaling/promo.html` + `shot_promo.js` (poster promo v2, DIPAKAI)**: koreksi Pak Dir atas v1 ("gambarnya kurang cocok, bikin model desain yang menjual dan menarik tapi tidak menghilangkan value desain Ruma"). Pola: **satu fokus = kartu harga besar** menimpa tepi bawah foto berbingkai atap; **foto manusia tersenyum** (resepsionis 9650 depan papan logo) bukan close-up klinis; judul 2 baris + 3 chip nilai (dicek · dijelaskan · dikerjakan dokter gigi); CTA Deep Teal. K1 (pasien menunduk, crop sempit) ditolak sendiri: kurang menarik; **dihapus dari objek `V` 2 Des 2026** supaya tidak terpilih.
- **Pelajaran poster jualan Ruma:** (1) close-up mulut/alat = klinis, tidak menjual untuk poster; (2) pilih foto dengan ekspresi hangat menghadap kamera; (3) satu fokus (harga) yang paling besar; (4) teks maksimal judul 2 baris + chip; (5) wajah tidak tertutup kartu; (6) crop sumber dulu bila wajah dokter masuk frame.
- **Story = susunan feed di zona aman**: komposisi feed 1080×1350 diletakkan di y 285–1635 (isi nyata y 329–1595, di dalam zona aman 270–1620), atas putih, bawah Mint White. Sejak 2 Des 2026 ini **satu-satunya mode story** di template behel dan scaling (mode story lama dengan logo di y 150 dihapus, audit antislop 001 no. 8). Desain baru pakai cara ini.
- **Polesan kecil dan tambahan template oleh tim marketing** (Pak Dir, 2 Des 2026: "sisa edit tambahan-tambahan kecil mungkin akan tim marketing edit tambahkan"): boleh dikerjakan staf sebagai usulan (cabang `usulan/<nama>-<topik>`); aturan gaya (palet, huruf, logo, zona aman, satu fokus) tetap sama.

## 4. Alur
Filter **antislop** (mode during, lihat CLAUDE.md) berlaku untuk setiap desain: kontras WCAG, tanpa klaim/angka karangan, alasan tertulis per keputusan visual, laporan PASS/FAIL saat kirim. Identitas Ruma tetap menang bila bentrok.
Brief + cek Brand/Bukan-AI/Data (`panduan-visual-terpadu/references/gerbang-mutu.md`, aturan `ruma-dental-video/references/aturan-berlaku.md`) → teks/konsep OK pembuat konten → render → audit (zona aman, wajah utuh, blur, kontras, data resmi) → kirim feed + story → simpan ke `proyek/desain-<layanan>-<tanggal>/` (semua proyek Ruma di `proyek/`, perapian 13 Des 2026) dan catat penyebab revisi di `ruma-dental-video/references/catatan-pembelajaran.md`.

## 5. Contoh terbit
Hasil akhir lama sudah diarsipkan di Drive. Poster bleaching FINAL dan tambal v2 di `output/desain/` adalah **arsip, jangan dijadikan acuan gaya** (foto ungu-biru/close-up klinis dan bulatan dekoratif; alasan di `output/README.md`). Polanya: scaling promo v2 feed 4:5 + story 9:16 (dipakai; v1 close-up diganti, 21 Nov 2026).
Behel: spil-harga-admin, spil-harga-klinik, mofu-3-langkah (feed 4:5 + story 9:16), 18 Nov 2026. Dibuat dengan panduan versi 17 Nov (Poppins + Open Sans). **Keputusan Pak Dir 20 Nov 2026: tetap dipakai, tidak dirender ulang.**

## 6. Pelajaran [TERBUKTI 20 Nov 2026]
1. **Panduan Canva bisa berubah tanpa pemberitahuan.** Font grafis berubah dari Poppins + Open Sans ke Neue Montreal + Montserrat dalam 3 hari (17 → 20 Nov). Sebelum mulai desain atau video Ruma, cek tanggal versi di `references/panduan-visual-ruma.md` §15. Kalau Pak Dir mengirim link Canva baru, baca seluruhnya dulu dan catat perbedaannya di tabel versi.
2. **Hasil yang sudah selesai tidak diulang saat panduan berubah.** Aturan baru berlaku untuk produksi berikutnya. Render ulang hanya kalau Pak Dir minta.
3. **Font berbayar:** cek dulu file-nya ada atau tidak (Neue Montreal tidak ada di Google Fonts/npm). Tanpa file berlisensi, pakai font kedua dari pasangan resmi (Montserrat). Jangan ganti diam-diam ke font lain di luar panduan.
4. **Ganti font = cek ulang tata letak.** Montserrat lebih lebar dari Poppins, jadi judul bisa bertambah satu baris (feed C dan M). Render semua varian feed + story, lalu cek luber, wajah terpotong, dan zona aman.
5. **Ubah template langsung di sumbernya** (Edit di file HTML/CSS), bukan lewat script yang mengganti teks massal (antislop R-33). Tulis alasan di komentar template, misalnya "Montserrat = pengganti sementara Neue Montreal".
6. **Kirim desain disertai laporan antislop** (kontras, klaim/angka berasal dari data resmi, tanpa tanda pisah panjang, alasan tiap keputusan visual).

