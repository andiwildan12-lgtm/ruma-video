# ID card karyawan Ruma Dental

**Keputusan Dir 13 Des 2026, diusulkan Tika (Sri Sartika Dewi, Creative Officer).** Template resmi ID card karyawan.
Tanggal: 9 Desember 2026. Pasangannya untuk UPG ada di repo `upg-video`, folder `upg-video-projects/idcard-karyawan/`, cabang yang sama.

## Alasan
Karyawan belum punya ID card yang seragam. Tika meminta satu desain per brand, dengan konsep yang berbeda dari UPG, yang bisa dipakai semua karyawan Ruma. Pratinjau desain ada di kanvas Design "Usulan ID Card UPG dan Ruma", halaman "2 desain per brand".

## Desain: "Menyambut"
- Kartu tegak 54 x 85,6 mm (ukuran kartu ID standar).
- Depan: logo Ruma (Deep Teal) di kiri atas. Orangnya berdiri di jendela Turquoise bersudut lembut, dengan kepala keluar dari bingkai seolah menyambut pasien. Nama dan jabatan ditulis di bawah dengan banyak ruang putih.
- Belakang: logo Ruma di atas latar Mint, sama untuk semua karyawan.
- Mengikuti `aturan-berlaku.md` Ruma:
  - Montserrat.
  - Teks Deep Teal #354B49, teks bantu Silver #54665D.
  - Turquoise #28CDBD hanya sebagai bidang, tidak untuk teks.
  - Tanpa huruf kapital semua: nama di daftar boleh diketik kapital, skrip mengubahnya menjadi "Sri Sartika Dewi". Gelar "drg."/"dr." tetap huruf kecil.
- Foto: foto asli, yang dihapus hanya latarnya (BiRefNet_lite, lisensi MIT). Wajah tidak diubah dengan AI.

## Cara pakai
1. Simpan foto setiap karyawan di folder `foto/`. Fotonya harus tegak, setengah badan (kepala sampai pinggang), latar polos terang, dan tidak dipotong di atas kepala. Satu sesi foto bisa dipakai untuk kartu UPG dan Ruma.
2. Isi `karyawan.csv` dengan kolom `nama,jabatan,foto`, satu baris per orang.
3. Jalankan `python3 buat.py`. Untuk daftar lain: `python3 buat.py daftar.csv`.
4. Hasilnya ada di `hasil/`:
   - `<nama>-depan.png` (1080 x 1712 piksel) dan `<nama>-depan.pdf` (ukuran kartu), untuk tiap karyawan.
   - `belakang.png` dan `belakang.pdf`.
   Folder `hasil/` dan `foto/potong/` tidak ikut disimpan di git.

Kebutuhan:
- Python 3 dengan `onnxruntime`, `numpy`, `pillow`.
- Node dengan `playwright` (sudah tersedia di sesi cloud).
- Saat pertama dijalankan, model potong latar (~220 MB) diunduh sekali dari huggingface.co.

## Yang perlu diputuskan Dir
- Desain ini boleh dipakai sebagai ID card resmi Ruma atau tidak.
- Perlu tambahan data di kartu atau tidak (misalnya nomor karyawan). Saat ini kartu hanya berisi logo, foto, nama, dan jabatan, sesuai brief.
