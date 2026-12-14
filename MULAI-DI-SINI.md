# Mulai di Sini (tim marketing)

Repo ini dipakai Dir dan staf marketing untuk membuat konten UPG Dental Care / Ruma Dental bersama Claude.

## Cara mulai
1. Terima undangan **collaborator** GitHub dari Dir (untuk repo `upg-video` dan `ruma-video`).
2. Buka **Claude Code** (claude.ai/code atau aplikasi Claude) dengan akun Anda sendiri, pilih repo ini.
3. Di pesan pertama, sebutkan **nama Anda** (contoh: "Saya Rina, staf marketing"). Claude menyapa Anda dengan nama.
4. Kirim permintaan seperti biasa, misalnya: *"Ini link Drive footage drg. Ainun, UPG Hertasning, pasien sudah izin. Bisa jadi konten apa?"* Tidak perlu menyebut nama skill; Claude memilih sendiri.

## Supaya sedikit revisi: sebutkan di permintaan pertama
Brand & cabang · organik atau iklan · platform (IG/TikTok/feed/carousel) · pesan inti 1 kalimat · dokter yang tampil (ejaan nama) · izin pasien · data promo bila ada · link footage. Yang tidak disebut akan diasumsikan Claude dan ditulis di rancangan; cek asumsinya sebelum ACC. Detail: `.claude/skills/panduan-visual-terpadu/references/gerbang-mutu.md`.

## Alur satu konten
Footage → Claude menawarkan paket (TikTok, IG Reels, carousel, before-after bila ada izin) → pilih → rancangan + papan gambar → Anda balas **acc / gas / ok / setuju** → video dibuat & dicek 2× → video dikirim di chat → thumbnail → **Anda unggah manual**. Setelah 7 hari, kirim angkanya ke Claude untuk dicatat.

## Yang tidak bisa diubah staf
Harga, promo, nomor WA, alamat, klaim klinis; warna/font/logo/gaya brand; aturan privasi pasien; pilar & gaya hook; aturan ACC; skill. Kalau perlu perubahan, minta Claude menulisnya sebagai **usulan** (cabang `usulan/<nama>-<topik>`), lalu klik **Create PR** agar Dir meninjau. Nama dokter baru boleh langsung dipakai di konten.

## Mau menambah sound effect, efek, gaya konten, atau gaya carousel?
**Langsung saja, tidak perlu menunggu Dir** (keputusan Dir 14 Des 2026). Ketik ke Claude:

> Saya **[nama]**, staf. Tambahkan ke **pustaka tim [UPG / Ruma]**: **[sound effect / efek / gaya konten / gaya carousel]** berupa **[jelaskan singkat]**. Sumber/lisensinya **[tautan atau "buatan sendiri"]**. Contoh pemakaiannya di proyek **[nama proyek]**.

Claude menyimpannya di folder `pustaka-tim/` dan langsung masuk `main`, jadi teman satu tim bisa langsung memakainya.

Syaratnya cuma empat:
1. **Menambah, bukan mengganti** gaya atau efek yang sudah ada.
2. Sound effect/musik/gambar **berlisensi bebas pakai**, sebut sumbernya.
3. Tetap pakai **warna, huruf, dan logo resmi** brand.
4. Tidak ada wajah/data pasien tanpa izin.

Yang **tetap perlu usulan ke Dir** (cabang `usulan/[nama]-[topik]` lalu Create PR): mengubah harga, promo, nomor WA, alamat, klaim klinis; mengubah warna/font/logo; mengubah aturan privasi, ACC, atau gaya baku; menghapus/mengganti skill.

## Penting
- Sebut **brand dan cabang** dengan jelas; UPG dan Ruma, Antang dan Hertasning tidak boleh tertukar.
- Wajah/data pasien hanya dengan izin; Claude menyamarkan otomatis.
- Claude tidak mengunggah apa pun ke media sosial.

## Hasil kerja langsung tersimpan untuk tim (13 Des 2026)
Rancangan, caption, thumbnail, dan desain yang Anda buat langsung disimpan Claude ke `main`, jadi teman satu tim dan Dir bisa melihat dan melanjutkannya. Tidak perlu membuat cabang atau pull request untuk hasil kerja. Yang tetap lewat usulan ke Dir hanya perubahan aturan, data resmi, dan skill. Video final tetap disimpan di Google Drive.
