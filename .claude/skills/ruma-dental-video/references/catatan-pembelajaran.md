# Catatan Pembelajaran Ruma Dental

Riwayat keputusan Pak Dir dan pelajaran yang sudah terbukti untuk Ruma Dental dan @dalamgigi. Aturan yang **sedang berlaku** diringkas di `aturan-berlaku.md`. File ini menyimpan riwayat dan alasannya.
Cara mengisi: satu baris per keputusan/pelajaran, dengan tanggal, sumber (proyek/ucapan Pak Dir), dan isi singkat. **Sesi Dir:** langsung dicatat + commit. **Sesi staf:** sebagai usulan di cabang `usulan/<nama>-<topik>`.
Hasil ukur 7 hari setelah tayang (IG: simpan, bagikan, jangkauan; TikTok: rata-rata durasi tonton, % sampai habis, komentar) juga dicatat di sini.

| No | Tanggal | Isi |
|---|---|---|
| R1 | 17 Nov 2026 | Pak Dir memutuskan Ruma mengikuti panduan visual resmi Canva (Turquoise #28CDBD, Deep Teal #354B49, putih + Mint White). Draf krem + Outfit tidak dipakai. |
| R2 | 17 Nov 2026 | Ilustrasi gigi bentuk kapsul tidak dikenali Pak Dir → pakai potongan geraham gaya buku pelajaran berlabel (iklan tambal v2). |
| R3 | 17 Nov 2026 | Narasi ElevenLabs dibuat dalam satu generasi utuh; memotong per kalimat membuat suara patah-patah. |
| R4 | 18 Nov 2026 | Poster/desain: wajah dokter tidak ditampilkan. Seragam UPG di footage Ruma diblur. Data pasien di footage diblur per frame. |
| R5 | 18 Nov 2026 | @dalamgigi organik saja, tanpa kolaborasi dan tanpa retarget iklan (menggantikan rencana retarget 16 Nov). |
| R6 | 20 Nov 2026 | Huruf resmi berganti ke Neue Montreal + Montserrat (dari Poppins + Open Sans). Hasil lama tidak dirender ulang. @dalamgigi: Claude tidak mengunggah; Pak Dir mengunggah sendiri. |
| R7 | 21 Nov 2026 | Video dari footage wajib **standar natural** (crossfade, punch-in, pop, suara ruangan). Tambal Ulang v1 cut bersih dinilai "kaku, tidak natural". |
| R8 | 21 Nov 2026 | Isi lemah tidak tertolong editing rapi ("kayak asal bikin"): uji isi dulu; hook harus mewakili seluruh isi. |
| R9 | 21 Nov 2026 | Standar semua video Ruma: logo pojok kiri atas tanpa latar putih ("ada latar putihnya, waduh"), penutup seragam 4 dtk dengan WA & alamat, akun @rumadentalmks. |
| R10 | 21 Nov 2026 | Casting: pasien tidak boleh muncul juga sebagai resepsionis di video yang sama ("kesannya konten ala-ala"). Iklan: wajah pasien tidak diblur; close-up tindakan boleh bila diminta. |
| R11 | 21 Nov 2026 | Poster jualan: close-up klinis tidak menjual; pakai foto hangat menghadap kamera + kartu harga sebagai satu fokus (poster scaling v2). |
| R12 | 25 Nov 2026 | Template thumbnail organik Ruma di-ACC ("Keren sekali… saya suka"). Thumbnail dibuat otomatis begitu video final. Pilar Ruma dibedakan dari UPG (§10e). |
| R13 | 26 Nov 2026 | Uji coba bunyi transisi "kertas dibalik" (`sfx_book.mp3`) menggantikan whoosh untuk video berikutnya. Penilaian final belum dicatat. |
| R14 | 28 Nov 2026 | Testimoni: wajah pasien boleh tampil bila pasien izin (dikonfirmasi Pak Dir per pasien); ucapan pasien hanya yang konsisten di ≥2 model transkrip. |
| R15 | 29 Nov 2026 | ACC oleh pembuat konten (Pak Dir atau staf pembuatnya) dengan rancangan berversi + `acc_gate.py --by`. Perubahan aturan dari staf = usulan. |
| R16 | 2 Des 2026 | Bersih-bersih repo (keputusan Pak Dir; 3 prinsip: tidak terasa AI, sedikit revisi, sesuai brief & style guide). Dibuat `aturan-berlaku.md` (satu sumber kebenaran + 10 penyebab revisi) dan catatan ini; gerbang mutu bersama `panduan-visual-terpadu/references/gerbang-mutu.md`. Dihapus: papan gambar PNG lama di references (±40 MB), draf naskah yang sudah diganti, template poster lama (Poppins/krem), draf poster lama di `output/desain`. Palet di SKILL disamakan ke palet resmi. |
| R17 | 2 Des 2026 | Keputusan Pak Dir: template desain Ruma (carousel dll.) disusun tim marketing, lewat usulan + ACC Pak Dir. Pemicu otomatis: hook `UserPromptSubmit` (`.claude/hooks/pengingat-skill.sh`) mengingatkan Claude di setiap pesan untuk memuat peta skill, aturan berlaku, dan gerbang mutu tanpa disebut pengguna. Audit antislop 001 Ruma: `anti-slop/audit-001-2026-12-02.md`. |

## 11 Des 2026 (proyek veneer drg. Meuthia, Dental Spa V8)
- Alat `panduan-visual-terpadu/scripts/cek_area_aman.py` + bingkai CapCut/Canva jadi langkah wajib setelah render (uji Dental Spa V7→V8: subtitle 4 baris keluar area aman, diperbaiki dengan subtitle dipatok dari bawah).
- Privasi: nama pasien terucap boleh terdengar; samarkan wajah hanya bila wajah jelas terlihat (keputusan Dir).
- Audit titik potong suara dengan 2 model Whisper (kata tersisa di awal potongan baru ketahuan di model kedua). Kata bertanda hubung di subtitle diberi `white-space:nowrap`.
- 7 efek baru (glass type, pull-back reveal, zoom-through cut, paper cut, doodle boil, checklist, cover story) disetujui Dir: "semua efek", Claude menyarankan per konten.

## 12 Des 2026 (video contoh 5 efek)
- Dir melihat video contoh 5 efek (digital zoom, checklist, phone mockup, cover story, pull-back reveal) dan minta dimasukkan ke repo: "sudah bagus, update di repo". Ditambahkan efek **P digital zoom** dan **Q phone mockup** (phone mockup sebelumnya tercatat "tidak dipakai"; kini boleh, tanpa WA/harga/ikon palsu di layar HP), plus skrip siap pakai `produksi-video-klinik/scripts/efek/efek_lima.py` untuk P, N, Q, O, J (`--brand upg/ruma`). Masuk lewat pull request, berlaku setelah digabung Dir.
- Teknis: skrip membaca sumber pada resolusi asli untuk zoom (1080p yang di-zoom >1,5× tampak lembut, ada peringatan), footage HDR iPhone diubah ke SDR bt709 otomatis, loudness klip efek masih mentah (loudnorm di tahap akhir).

## 14 Des 2026 (kebebasan staf)
- Keputusan Dir: **kebebasan staf**. Staf boleh langsung (tanpa persetujuan Dir) menambah dan mengubah sound effect, efek/body effect, transisi, style editing, gaya konten, gaya hook, thumbnail, carousel, template, dan gaya baku, termasuk di skill dan `pustaka-tim/`. Syarat: bahan gratis/open source/bebas hak cipta; warna, huruf, logo resmi tidak diubah; wajah/data pasien hanya bila pasien sudah setuju (mis. iklan); setiap perubahan gaya baku dicatat di sini (siapa, tanggal, alasan, sebelum → sesudah). Tetap usulan: data resmi, warna/font/logo, gerbang ACC, pilar, alur kerja, pasang/hapus skill.
- Keputusan Dir: **style video** juga boleh diganti staf langsung; syaratnya setiap konten masuk salah satu pilar. Staf boleh **menambah pilar baru** di `pustaka-tim/pilar-tambahan.md` (setara pilar resmi §7); pilar yang ada tidak dihapus.
- Keputusan Dir: **footage asli dipakai apa adanya**. Aturan "wajib koreksi warna otomatis" dan "wajib HDR→SDR" dicabut. Tidak ada koreksi warna, grading, filter, pertajam, atau konversi HDR otomatis; footage diubah hanya bila aslinya jelek (gelap, buram, warna rusak) dan ada permintaan Dir/staf.

## 1 Jan 2027 (gaya terbaru masuk repo, disetujui Dir)
- Gaya video Ruma mengikuti konten Januari 2027: judul di dada, kartu ilustrasi gigi, penutup buram dengan pertanyaan; alamat di skill dan template dibetulkan jadi Jl. Rusa No. 65A. Before-after dan story pengumuman memakai latar foto klinik buram.
- Skill penunjang video dan desain ditambahkan (daftar di `.claude/skill-bersama.txt`).
- Warna rekaman tetap asli; HDR iPhone diubah dengan alat Apple, bukan FFmpeg biasa (pucat).
- Proyek lama tidak diubah dan tidak dirender ulang.
