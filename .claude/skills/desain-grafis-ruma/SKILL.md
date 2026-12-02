---
name: desain-grafis-ruma
description: Desain grafis statis Klinik Gigi Ruma Dental (poster/iklan feed 4:5, story 9:16, carousel) mengikuti panduan visual resmi Ruma dari Canva (Neue Montreal + Montserrat, Deep Teal #354B49, Turquoise #28CDBD, putih + Mint White). Gunakan setiap kali Pak Dir minta poster, desain feed/story, materi iklan statis, atau grafis pendamping video untuk Ruma Dental. Pakai bersama skill ruma-dental-video untuk data resmi dan aturan orang di visual.
---

# Desain Grafis Ruma Dental

Sapaan mengikuti **Peran pengguna** di CLAUDE.md (pemilik disapa "Dir"/"Pak Dir", staf disapa dengan namanya; "Pak Dir" di skill ini = pemilik). Panduan resmi: `references/panduan-visual-ruma.md` (**wajib**; sumber Canva `DAHbTZUHi_Q`, versi 20 Nov 2026). Data resmi (harga, alamat, WA, SOP) diambil dari skill `ruma-dental-video` bagian 4.

## 0. GAYA BAKU v2 [DISETUJUI Pak Dir 2 Des 2026: "ikuti saranmu"] (berlaku untuk desain baru)

Semua feed, carousel, before-after, dan info Instagram Ruma memakai gaya ini. Template lama di bagian 3 = **arsip** (hanya untuk merevisi desain yang sudah terbit).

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
| Dilarang | Lingkaran hiasan, strip foto bergradasi + tombol CTA, ikon/emoji, daftar bernomor generik, tanda pisah panjang | Pola desain AI (audit antislop 001) |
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
- Template `templates/behel/gfx.html` **sudah Montserrat** (20 Nov 2026, font di `templates/behel/fonts/`; ganti src keluarga `P` saja saat Neue Montreal tersedia). Template draf `poster-*.html` masih Poppins + Open Sans: jangan dipakai sebelum dimigrasikan.
- Silver Grey resmi **#54665D** (bukan #B3B3B3) untuk garis/elemen pendukung.
- Warna: teks **Deep Teal #354B49**; **Turquoise #28CDBD** hanya untuk blok/chip/ikon (teks di atasnya Deep Teal, **jangan** Turquoise sebagai warna teks); latar putih dominan + **Mint White #E8F8F6**. Tanpa oranye (warna UPG #FA7209). Konten Ruma tidak di-mirror ke akun GrowWith.
- Maks. 2 keluarga font, hindari HURUF KAPITAL SEMUA, hierarki ukuran sesuai panduan (headline 64–90 px pada 1080×1350).
- Logo asli (`../ruma-dental-video/assets` / `card_logo.png`), tanpa ubah proporsi.
- Bingkai foto bentuk **atap** (clip-path) khas Ruma.

## 2. Aturan Isi [DISEPAKATI 18 Nov 2026]
- Foto dari footage asli Ruma; **wajah dokter tidak ditampilkan** (dari belakang/bahu, tangan bekerja, close-up gigi berbehel). MOFU menonjolkan dokter **sedang bekerja/konsul**, bukan wajah pasien saja.
- **Wajah orang tidak boleh terpotong** kartu/teks (cek dahi–dagu utuh).
- Atribut brand lain (seragam UPG) dan data pasien (label rontgen) **wajib di-blur** sebelum dipakai.
- Bahasa tenang & jelas sesuai positioning premium; hindari "tanpa harus lunas", "murah".
- Klaim mengikuti aturan iklan kesehatan (tanpa janji hasil, tanpa before/after, hook bukan pertanyaan pribadi).
- Story 9:16: semua teks penting di **y 270–1620** (zona aman); isi panjang diringkas satu baris. Feed 4:5: tombol & kartu tidak bertumpuk.

## 3. Template lama [ARSIP sejak 2 Des 2026; desain baru pakai bagian 0]
- **`templates/behel/gfx.html` + `shot.js`** (terbukti, 18 Nov 2026): varian B (admin + kotak "Balas komentar" + kartu harga), C (foto perawatan + kartu harga), M (MOFU 3 langkah, tanpa harga), format feed & story. Ganti foto/teks per layanan di objek `V`.
- Template lama `poster-*.html`, `ruma.css` (krem + Outfit) = **draf, jangan dipakai** sebelum disesuaikan ke palet/font resmi.

- **`templates/scaling/gfx.html` + `shot.js`** (21 Nov 2026): poster iklan scaling (varian S, feed + story). Isi sama dengan video iklan scaling v1: hook "Rajin sikat gigi, belum tentu bebas karang.", harga ~~Rp250.000–350.000~~ Rp200.000 khusus bulan ini, kuota terbatas, 3 tanda perlu scaling, foto close-up scaling 9740 (tanpa wajah dokter), footer WA + IG @rumadentalmks + alamat.
- **`templates/scaling/promo.html` + `shot_promo.js` (poster promo v2, DIPAKAI)**: koreksi Pak Dir atas v1 ("gambarnya kurang cocok, bikin model desain yang menjual dan menarik tapi tidak menghilangkan value desain Ruma"). Pola: **satu fokus = kartu harga besar** menimpa tepi bawah foto berbingkai atap; **foto manusia tersenyum** (resepsionis 9650 depan papan logo) bukan close-up klinis; judul 2 baris + 3 chip nilai (dicek · dijelaskan · dikerjakan dokter gigi); CTA Deep Teal. K1 (pasien menunduk, crop sempit) ditolak sendiri: kurang menarik.
- **Pelajaran poster jualan Ruma:** (1) close-up mulut/alat = klinis, tidak menjual untuk poster; (2) pilih foto dengan ekspresi hangat menghadap kamera; (3) satu fokus (harga) yang paling besar; (4) teks maksimal judul 2 baris + chip; (5) wajah tidak tertutup kartu; (6) crop sumber dulu bila wajah dokter masuk frame.
- **Story = susunan feed di zona aman** (opsi `sf:true`): komposisi feed 1080×1350 diletakkan di y 285–1635, atas putih, bawah Mint White. Pelajaran: template behel story menaruh logo di y 150 (di luar zona aman 270–1620) → untuk desain baru pakai cara ini.

## 4. Alur
Filter **antislop** (mode during, lihat CLAUDE.md) berlaku untuk setiap desain: kontras WCAG, tanpa klaim/angka karangan, alasan tertulis per keputusan visual, laporan PASS/FAIL saat kirim. Identitas Ruma tetap menang bila bentrok.
Teks/konsep OK Pak Dir → render → audit (zona aman, wajah utuh, blur, kontras, data resmi) → kirim feed + story → simpan ke `ruma-dental-video/desain-<layanan>/` dan catat revisi di `CATATAN-DRAF.md`.

## 5. Contoh terbit
`desain-scaling/`: **scaling-promo-v2-feed-4x5, scaling-promo-v2-story-9x16** (dipakai); v1 (close-up) diganti (21 Nov 2026).
`desain-behel/`: spil-harga-admin, spil-harga-klinik, mofu-3-langkah (feed 4:5 + story 9:16), 18 Nov 2026. Dibuat dengan panduan versi 17 Nov (Poppins + Open Sans). **Keputusan Pak Dir 20 Nov 2026: tetap dipakai, tidak dirender ulang.**

## 6. Pelajaran [TERBUKTI 20 Nov 2026]
1. **Panduan Canva bisa berubah tanpa pemberitahuan.** Font grafis berubah dari Poppins + Open Sans ke Neue Montreal + Montserrat dalam 3 hari (17 → 20 Nov). Sebelum mulai desain atau video Ruma, cek tanggal versi di `references/panduan-visual-ruma.md` §15. Kalau Pak Dir mengirim link Canva baru, baca seluruhnya dulu dan catat perbedaannya di tabel versi.
2. **Hasil yang sudah selesai tidak diulang saat panduan berubah.** Aturan baru berlaku untuk produksi berikutnya. Render ulang hanya kalau Pak Dir minta.
3. **Font berbayar:** cek dulu file-nya ada atau tidak (Neue Montreal tidak ada di Google Fonts/npm). Tanpa file berlisensi, pakai font kedua dari pasangan resmi (Montserrat). Jangan ganti diam-diam ke font lain di luar panduan.
4. **Ganti font = cek ulang tata letak.** Montserrat lebih lebar dari Poppins, jadi judul bisa bertambah satu baris (feed C dan M). Render semua varian feed + story, lalu cek luber, wajah terpotong, dan zona aman.
5. **Ubah template langsung di sumbernya** (Edit di file HTML/CSS), bukan lewat script yang mengganti teks massal (antislop R-33). Tulis alasan di komentar template, misalnya "Montserrat = pengganti sementara Neue Montreal".
6. **Kirim desain disertai laporan antislop** (kontras, klaim/angka berasal dari data resmi, tanpa tanda pisah panjang, alasan tiap keputusan visual).

