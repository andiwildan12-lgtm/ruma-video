# Aturan Berlaku Ruma Dental: satu sumber kebenaran (diperbarui 1 Jan 2027)

Ringkasan aturan Ruma yang **sedang berlaku**, diambil dari keputusan Pak Dir terbaru. **Kalau bagian lain di `ruma-dental-video`, `desain-grafis-ruma`, `produksi-video-klinik`, atau Panduan Visual Terpadu bertentangan dengan file ini, file ini yang menang.** Ada keputusan baru → perbarui file ini dulu (sesi Dir), lalu `catatan-pembelajaran.md`.
Baca bersama `panduan-visual-terpadu/references/gerbang-mutu.md` (brief → cek sebelum draf → revisi jadi aturan). Data resmi (harga, WA, alamat): `SKILL.md` §4, disalin persis.

## 1. Identitas
| Hal | Aturan berlaku | Menggantikan |
|---|---|---|
| Palet | **Turquoise #28CDBD** (blok, chip, ikon, wipe) · **Deep Teal #354B49** (judul & teks) · **putih** dominan + **Mint White #E8F8F6** · Silver Grey #54665D (garis, teks bantu). Turquoise bukan warna teks. Tanpa oranye. **Kecuali @dalamgigi** (dunia 3D krem, lihat §5) | krem #F4EFE6/#FBF8F3, #2CCDBD, teal tua #0F4F4B/#06332F, Outfit (nilai lama 3D/iklan 16–18 Nov; untuk akun Ruma) |
| Huruf | **Neue Montreal** (judul) + **Montserrat** (isi). Selama file Neue Montreal belum ada: **Montserrat** untuk semua render lokal. Tanpa huruf kapital semua | Poppins + Open Sans, Outfit |
| Logo video | **Logo pojok kiri atas sepanjang video** (`assets/penutup/logo-pojok.html`, 72 px, x 72 · y 262), **tanpa latar/kapsul putih**. Judul/label mulai y ≥ 360. Logo yang muncul alami di adegan (papan logo, mug 3D) boleh sebagai tambahan | "logo hanya alami di adegan, tidak ditempel" |
| Rasa | Tenang, bersih, premium, terpercaya. Lebih banyak putih, teks lebih sedikit. Hindari "murah", "promo gila", "tanpa harus lunas", "free/gratis scaling" | Tetap |

## 2. Video Ruma (organik & iklan)
| Hal | Aturan berlaku |
|---|---|
| Editing video footage/rekaman | **Standar natural (21 Nov 2026)**: crossfade ±0,24 dtk di semua potongan, zoom bergantian/punch-in antar-kalimat, pop saat teks muncul, **suara ruangan terus-menerus** (pengganti musik). Menang atas tulisan Canva "cut bersih, SFX sangat minim" |
| Bunyi perpindahan | **"Kertas dibalik"** (`sfx_book.mp3`, −12 dB, punch-in −19 dB) untuk video baru sejak 26 Nov 2026. Masih **uji coba**: catat penilaian Pak Dir di catatan pembelajaran. Video lama tetap whoosh |
| Judul hook | Kalimat dokter di **detik 0**, di dada/meja (x 72, y ±1130): baris 1 kotak putih, baris 2 kotak Turquoise, Montserrat 700 70 px, teks Deep Teal. Boleh muncul lagi di akhir sebagai rangkuman pesan |
| Subtitle | **2–4 kata** mengikuti ucapan, kotak putih ±96%, kata kunci berblok Turquoise, Montserrat 600 46 px, y ±1418 |
| Kartu ilustrasi | Kartu putih di kiri atas (y ±356) berisi ilustrasi gigi bernomor atau daftar rangkuman yang berubah mengikuti ucapan dokter |
| Label | Label tahap putih (y ±372) dan label nama kecil "drg. Nama / Ruma Dental". Semua lapisan siap salin: `assets/gaya-terbaru/lapisan.html` |
| Warna rekaman | **Warna rekaman tetap asli**: tanpa koreksi warna, filter, saturasi, atau pertajam. Rekaman iPhone HDR harus jadi warna standar sebelum ditempel teks dan logo, dengan alat Apple, bukan FFmpeg biasa (hasilnya pucat): di Mac `avconvert --preset Preset1920x1080 --source A.MOV --output A-sdr.mov` (pakai `Preset3840x2160` bila akan di-zoom). Di sesi cloud yang tidak punya `avconvert`, minta rekaman versi standar: iPhone, Pengaturan, Kamera, Rekam Video, matikan Video HDR |
| Durasi dan isi | Organik **±50 dtk sampai 1 menit lebih sedikit**. Satu video, satu pesan, satu dokter. Tonjolkan keramahan, obrolan dengan pasien, edukasi, dan saat gigi dikerjakan. Ucapan dokter tidak boleh terpotong |
| Musik | **Tanpa musik** (organik maupun iklan), kecuali Pak Dir meminta untuk video tertentu |
| Suara ruangan | Jangan **mengulang** potongan suara ruangan pendek (terdengar seperti mendesah). Bila potongannya lebih pendek dari adegan, biarkan hening |
| Penutup | **4 dtk, seragam** (`assets/penutup/penutup.html`): gambar terakhir buram di bawah lapisan Mint, logo, tagline, **pertanyaan untuk penonton**, tombol "Tulis di komentar", lalu Instagram, TikTok, WA 0898-7735-463, Jl. Rusa No. 65A, Maricaya, Makassar. Satu-satunya tempat WA dan alamat di video organik; **harga tidak disebut di organik** kecuali diminta |
| Tujuan bawaan | **Organik** (Reels/TikTok Ruma). Diperlakukan sebagai iklan Meta hanya bila disebut iklan |
| Area aman | Video 1080×1920: teks penting y 250–1520 (logo pojok pengecualian). Story desain: y 270–1620. Thumbnail: zona grid 3:4 y 240–1680 |
| Thumbnail | Template `assets/thumbnail/thumb.html` (ACC 25 Nov): frame bersih → gradasi Deep Teal bawah → judul 2 baris ≤ 6 kata (putih + blok Turquoise) → logo kiri atas tanpa latar putih, dengan gradasi Deep Teal tipis di atas agar logo terbaca di frame terang (2 Des 2026). Dibuat otomatis begitu video final |
| Gaya akun | Ruma IG kalem menjelaskan; Ruma TikTok pertanyaan relatable tingkat 1–2 (`alur-kerja-konten.md`). Pilar wajib dari `SKILL.md` §10e. Tidak memakai format/gaya UPG (kertas sobek, stabilo oranye, pill emoji, caption per kata oranye, mosaik) |

## 3. Desain grafis Ruma
Skill `desain-grafis-ruma`: feed/carousel **4:5 (1080×1350)**, story 9:16, palet & huruf di atas, bingkai foto bentuk **atap**, satu fokus terbesar (harga untuk promo), foto manusia hangat menghadap kamera (bukan close-up klinis untuk poster jualan), **wajah dokter tidak ditampilkan di poster/desain**.

## 4. Orang, privasi, klaim
| Hal | Aturan berlaku |
|---|---|
| Wajah pasien | Organik: **blur halus** (bukan mosaik) **hanya bila wajah pasien jelas terlihat** (cek tiap 0,5 dtk); dari belakang/tertutup tangan dokter = tanpa blur. Nama pasien yang terucap boleh tetap terdengar, tidak ditulis di teks layar (keputusan Dir 11 Des 2026, berlaku UPG dan Ruma). Pasien di bawah umur: izin tertulis orang tua. Testimoni: wajah boleh bila pasien izin (dikonfirmasi Pak Dir per pasien); klip tindakan tetap blur. Iklan: tidak di-blur (21 Nov) |
| Wajah dokter | Video: boleh. Poster/desain: tidak ditampilkan |
| Close-up tindakan | Organik: boleh. Iklan: hanya bila Pak Dir meminta; risiko penolakan Meta disampaikan sekali |
| Casting | Orang yang tampil sebagai pasien tidak boleh muncul juga sebagai admin/resepsionis di video yang sama |
| Data pasien | Label rontgen, monitor, rekam medis → blur per frame. Seragam bertulisan UPG → blur lokal logo |
| Klaim | Tanpa keunggulan karangan (cepat, tanpa antre, tidak sakit). Iklan Meta: tidak menyiratkan tahu kondisi penonton, tidak memancing malu, tanpa before-after, tanpa janji tingkat putih. Fakta medis: dari ucapan dokter; bila ragu → tandai "**perlu dicek Pak Dir**" (berlaku juga untuk konten yang di-ACC staf) |
| Karakter ilustrasi | Tanpa mata dalam bentuk apa pun |

## 5. @dalamgigi (akun TOFU)
- Identitas sendiri yang disepakati (skill `dalamgigi`): cover **Outfit** + baris 2 huruf besar mint adalah **pengecualian resmi untuk @dalamgigi saja**, bukan untuk akun Ruma.
- **Palet dunia 3D krem** (#F4EFE6, aksen #2CCDBD, teks #0F4F4B, gusi #E3A49B; skill `dalamgigi` §4) juga **pengecualian resmi untuk @dalamgigi saja** (keputusan Pak Dir 2 Des 2026, audit antislop 001 no. 5), dipertahankan agar grid @dalamgigi konsisten. Akun utama Ruma tetap palet resmi §1.
- **Organik saja**: tanpa promo, harga, ajakan ke klinik; tanpa kolaborasi dan tanpa retarget iklan (18 Nov; menggantikan rencana retarget 16 Nov).
- **Claude tidak mengunggah.** Video dikirim di chat, Pak Dir mengunggah sendiri (20 Nov). Bagian unggah otomatis di skill `dalamgigi` adalah arsip.

## 6. ACC
Render final hanya setelah **rancangan berversi** (`rancangan-V{n}.md`, berisi *Naskah narasi* + *Storyboard*) dan ACC dari **pembuat konten** (Pak Dir untuk kontennya, staf untuk konten staf), dicatat `acc_gate.py --by`. Kata sah: **acc / gas / ok / setuju** sebagai jawaban "ACC produksi Rancangan V{n}?". Pujian bukan ACC. Setelah render: **audit 4 lapis + QC otomatis** (`produksi-video-klinik`).

## 7. Penyebab revisi tersering (cegah dari draf pertama)
1. **Isi lemah / "kayak asal bikin"**: ucapan dokter hanya laporan kasus, tidak ada nilai. Uji isi dulu (§10d SKILL), usulkan rekam tambahan bila bahan kurang.
2. **Hook tidak mewakili seluruh isi** (mis. hook satu alat, isi lima alat).
3. **Editing kaku**: cut bersih tanpa bunyi dan tanpa suara ruangan.
4. **Logo diberi latar/kapsul putih**.
5. **Casting tumpang tindih**: pasien = resepsionis di video yang sama ("kesannya konten ala-ala").
6. **Poster terasa klinis**: close-up mulut/alat untuk poster jualan. Pakai foto hangat + satu fokus besar.
7. **Ilustrasi tidak dikenali** (mis. gigi bentuk kapsul). Pakai potongan gigi gaya buku pelajaran berlabel.
8. **Narasi AI patah-patah**: narasi dipotong per kalimat. Buat satu generasi utuh.
9. **Kata terlarang/positioning murah**: "murah", "tanpa harus lunas", "free", "included".
10. **Palet/huruf lama** (krem, Outfit, Poppins) atau unsur gaya UPG terbawa ke Ruma.

## 8. Menunggu keputusan Pak Dir
- Bunyi transisi "kertas dibalik": final atau ganti opsi lain.
- File Neue Montreal berlisensi (sampai ada: Montserrat).
- Template desain Ruma (carousel dll.) **disusun tim marketing** (keputusan Pak Dir 2 Des 2026): staf membuat di proyeknya dengan palet/huruf resmi + cek gerbang mutu, lalu dikirim sebagai usulan; jadi resmi setelah ACC Pak Dir.
