---
name: desain-grafis-ruma
description: Desain grafis statis Klinik Gigi Ruma Dental (poster/iklan feed 4:5, story 9:16, carousel) mengikuti panduan visual resmi Ruma dari Canva (Neue Montreal + Montserrat, Deep Teal #354B49, Turquoise #28CDBD, putih + Mint White). Gunakan setiap kali Dir atau staf meminta poster, desain feed/story, materi iklan statis, atau grafis pendamping video untuk Ruma Dental. Pakai bersama skill ruma-dental-video untuk data resmi dan aturan orang di visual.
---

# Desain Grafis Ruma Dental

Sapaan mengikuti **Peran pengguna** di CLAUDE.md (pemilik disapa "Dir"/"Pak Dir", staf disapa dengan namanya; "Pak Dir" di skill ini = pemilik). Panduan resmi: `references/panduan-visual-ruma.md` (**wajib**; sumber Canva `DAHbTZUHi_Q`, versi 20 Nov 2026). Data resmi (harga, alamat, WA, SOP) diambil dari skill `ruma-dental-video` bagian 4.

## 1. Aturan Visual [RESMI]
- Font grafis **dan** video: **Neue Montreal** (judul Bold, subjudul Regular) + **Montserrat** (isi). Berlaku sejak 20 Nov 2026; Poppins + Open Sans **tidak dipakai lagi**.
- File Neue Montreal belum ada (font berbayar). Sampai file berlisensi tersedia: render lokal pakai **Montserrat** untuk judul dan isi; desain yang wajib Neue Montreal dikerjakan di Canva.
- Template `templates/behel/gfx.html` **sudah Montserrat** (20 Nov 2026, font di `templates/behel/fonts/`; ganti src keluarga `P` saja saat Neue Montreal tersedia). Template draf lama `poster-*.html` (Poppins + Open Sans) **dihapus 2 Des 2026**.
- Silver Grey resmi **#54665D** (bukan #B3B3B3) untuk garis/elemen pendukung.
- Warna: teks **Deep Teal #354B49**; **Turquoise #28CDBD** hanya untuk blok/chip/ikon (teks di atasnya Deep Teal, **jangan** Turquoise sebagai warna teks); latar putih dominan + **Mint White #E8F8F6**. Tanpa oranye (warna UPG #FA7209). Konten Ruma tidak di-mirror ke akun GrowWith.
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

## 3. Template
- **`templates/behel/gfx.html` + `shot.js`** (terbukti 18 Nov 2026, dirapikan 2 Des 2026 dari audit antislop 001): varian B (foto admin + label "Pertanyaan yang sering masuk:" tanpa avatar/gelembung komentar + kartu harga), C (foto perawatan + kartu harga), M (MOFU 3 langkah, tanpa harga), format feed & story. Ganti foto/teks per layanan di objek `V`. Judul feed 56 px dan harga 84 px (harga = satu fokus terbesar); blok Turquoise judul hanya kata kunci, satu baris; daftar "Sudah termasuk" ditulis ringkas satu paragraf; teks bantu Silver Grey `--silver` #54665D.
  - **Foto yang harus disalin dari Drive ke `templates/behel/` sebelum render** (tidak ada di repo): `adm_2.2.jpg` (varian B, admin di depan papan logo), `c_4403.jpg` (varian C, foto perawatan), `c_4406_1.5.jpg` (varian M, gigi berbehel/dokter bekerja tanpa wajah). Sumber: folder footage behel Ruma (`references/footage.md` di `ruma-dental-video`). Bila belum ada, template menampilkan placeholder jujur `[FOTO ADMIN]` / `[FOTO PERAWATAN]` / `[FOTO GIGI BERBEHEL]`; jangan diganti foto lain diam-diam (foto pengganti hanya untuk cek tata letak, tidak dikirim).
  - Render: `python3 -m http.server 8766` di folder `templates/behel/`, lalu `node shot.js` (URL `http://localhost:8766/gfx.html`). `card_logo.png` sudah ada di folder ini.
- Template lama `poster-*.html`, `ruma.css` (krem + Outfit) dan `scripts/render.js` **dihapus 2 Des 2026** (tidak sesuai palet/font resmi). **Template Ruma baru (carousel dll.) disusun tim marketing** (keputusan Pak Dir 2 Des 2026): mulai dari pola `templates/scaling/promo.html` (palet & font resmi), cek `gerbang-mutu.md` + antislop, kirim sebagai usulan (cabang `usulan/<nama>-template-<jenis>`); masuk `templates/` setelah ACC Pak Dir.

- **`templates/scaling/gfx.html` + `shot.js`** (21 Nov 2026): **ARSIP v1, jangan dipakai** (foto close-up klinis 9740 dikoreksi Pak Dir; pengganti: `promo.html` K2). Isi: hook "Rajin sikat gigi, belum tentu bebas karang.", harga ~~Rp250.000–350.000~~ Rp200.000, kuota terbatas (tanpa batas waktu tertulis; "khusus bulan ini" dihapus 2 Des 2026), 3 tanda perlu scaling, footer WA + IG @rumadentalmks + alamat.
- **`templates/scaling/promo.html` + `shot_promo.js` (poster promo v2, DIPAKAI)**: koreksi Pak Dir atas v1 ("gambarnya kurang cocok, bikin model desain yang menjual dan menarik tapi tidak menghilangkan value desain Ruma"). Pola: **satu fokus = kartu harga besar** menimpa tepi bawah foto berbingkai atap; **foto manusia tersenyum** (resepsionis 9650 depan papan logo) bukan close-up klinis; judul 2 baris + 3 chip nilai (dicek · dijelaskan · dikerjakan dokter gigi); CTA Deep Teal. K1 (pasien menunduk, crop sempit) ditolak sendiri: kurang menarik; **dihapus dari objek `V` 2 Des 2026** supaya tidak terpilih.
- **Pelajaran poster jualan Ruma:** (1) close-up mulut/alat = klinis, tidak menjual untuk poster; (2) pilih foto dengan ekspresi hangat menghadap kamera; (3) satu fokus (harga) yang paling besar; (4) teks maksimal judul 2 baris + chip; (5) wajah tidak tertutup kartu; (6) crop sumber dulu bila wajah dokter masuk frame.
- **Story = susunan feed di zona aman**: komposisi feed 1080×1350 diletakkan di y 285–1635 (isi nyata y 329–1595, di dalam zona aman 270–1620), atas putih, bawah Mint White. Sejak 2 Des 2026 ini **satu-satunya mode story** di template behel dan scaling (mode story lama dengan logo di y 150 dihapus, audit antislop 001 no. 8). Desain baru pakai cara ini.
- **Polesan kecil dan tambahan template oleh tim marketing** (Pak Dir, 2 Des 2026: "sisa edit tambahan-tambahan kecil mungkin akan tim marketing edit tambahkan"): boleh dikerjakan staf sebagai usulan (cabang `usulan/<nama>-<topik>`); aturan gaya (palet, huruf, logo, zona aman, satu fokus) tetap sama.

## 4. Alur
Filter **antislop** (mode during, lihat CLAUDE.md) berlaku untuk setiap desain: kontras WCAG, tanpa klaim/angka karangan, alasan tertulis per keputusan visual, laporan PASS/FAIL saat kirim. Identitas Ruma tetap menang bila bentrok.
Brief + cek Brand/Bukan-AI/Data (`panduan-visual-terpadu/references/gerbang-mutu.md`, aturan `ruma-dental-video/references/aturan-berlaku.md`) → teks/konsep OK pembuat konten → render → audit (zona aman, wajah utuh, blur, kontras, data resmi) → kirim feed + story → simpan ke `ruma-dental-video/desain-<layanan>-<tanggal>/` (folder proyek desain) dan catat penyebab revisi di `ruma-dental-video/references/catatan-pembelajaran.md`.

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

