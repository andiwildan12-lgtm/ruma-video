# ruma-video

Konten Klinik Gigi Ruma Dental dan akun TOFU **@dalamgigi**: Reels, TikTok, iklan Meta, desain feed/story. Dikerjakan bersama Claude Code; skill dipilih otomatis oleh Claude.

## Cara memakai
1. Buka Claude → **Code** → repo **ruma-video**. Sebut nama Anda (Dir atau nama staf).
2. Ketik apa yang mau dibuat, mis. *"Ini footage drg. Ainun, bisa jadi konten apa?"*, *"Bikin poster promo scaling Ruma"*, *"Buat konten Dalam Gigi berikutnya"*.
3. Brief → rancangan / papan gambar → **ACC** → video/desain jadi → thumbnail. Tidak ada render sebelum ACC. Tidak ada unggah otomatis.

## Tiga prinsip kerja (keputusan Dir 2 Des 2026)
Tidak terasa buatan AI · sedikit revisi · sesuai brief & style guide. Caranya ada di `.claude/skills/panduan-visual-terpadu/references/gerbang-mutu.md`.

## File penting
| File | Isi |
|---|---|
| `.claude/skills/ruma-dental-video/references/aturan-berlaku.md` | **Satu sumber kebenaran Ruma** (palet, huruf, logo, editing, penutup, privasi, ACC, 10 penyebab revisi). Menang bila ada file lain yang bertentangan |
| `.claude/skills/ruma-dental-video/` | Identitas & data resmi Ruma (§4), pilar konten, contoh acuan, catatan pembelajaran |
| `.claude/skills/desain-grafis-ruma/` | Desain grafis statis Ruma (feed 4:5, story) |
| `.claude/skills/dalamgigi/` | Akun @dalamgigi (format 3D sendiri, bagian 00 = alur berlaku) |
| `.claude/skills/panduan-visual-terpadu/` | Panduan visual terkunci UPG · Ruma · GrowWith, peta skill, alur kerja tim, gerbang mutu |
| `proyek/<slug>/` | **Semua proyek Ruma**: video, iklan, desain grafis (rancangan, papan, acc.json, caption). Desain untuk proyek yang juga punya video ada di `proyek/<slug>/desain/` |
| `output/` | Paket @dalamgigi (sampul, caption) dan arsip poster Ruma lama (bukan acuan gaya, lihat `output/README.md`) |
| `MULAI-DI-SINI.md`, `PANDUAN-KOLABORATOR.md` | Panduan staf baru dan panduan Dir untuk tim |

Repo dipisah: Ruma + @dalamgigi di sini; UPG + GrowWith di `upg-video`. Skill bersama (daftar `.claude/skill-bersama.txt`) identik di kedua repo, disamakan dengan `bash .claude/scripts/skill-bersama.sh kirim`. Unduh semua skill: `bash .claude/scripts/skill-bersama.sh zip`.

**Simpan hasil kerja (13 Des 2026):** hasil kerja Dir dan staf langsung disimpan ke `main` supaya seluruh tim bisa melihatnya; perubahan aturan, data resmi, dan skill tetap lewat usulan ke Dir. Video final (.mp4) disimpan di Google Drive, bukan di repo.
