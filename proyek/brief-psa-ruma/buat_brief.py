import docx
from docx.shared import Pt
d = docx.Document()
st = d.styles['Normal']; st.font.name = 'Arial'; st.font.size = Pt(11)
H1 = lambda t: d.add_heading(t, 1)
H2 = lambda t: d.add_heading(t, 2)
P = lambda t: d.add_paragraph(t)
def B(t): return d.add_paragraph(t, style='List Bullet')
def L(t):
    p = d.add_paragraph(); r = p.add_run(t); r.bold = True
def Q(t): return d.add_paragraph(t, style='Quote')
def T(head, rows):
    t = d.add_table(rows=1, cols=len(head)); t.style = 'Table Grid'
    for c, h in zip(t.rows[0].cells, head):
        c.text = ''; c.paragraphs[0].add_run(h).bold = True
    for r in rows:
        cs = t.add_row().cells
        for c, v in zip(cs, r): c.text = v
    d.add_paragraph()

H1('Brief Konten Ruma Dental: Gigi bolong besar, harus dicabut?')
P('15 Des 2026 · disusun untuk Dwi (tim marketing) · Instagram @rumadentalmks')
P('Satu Reels edukasi dengan pola video referensi FDC Dental Clinic (“Ternyata, ini proses PSA”): tindakan asli diputar dulu tanpa suara dokter, lalu dokter menjelaskan apa yang barusan ditonton. Pilar Ruma Menjelaskan (TOFU): tujuannya orang paham kapan gigi masih bisa dipertahankan dan mau menyimpan videonya, bukan jualan.')
P('Status: draf. Fakta medis di bawah wajib dicek dokter yang tampil sebelum rekam. Bagian bertanda ⚠ perlu dicek Pak Dir.')

H2('Ringkasan')
T(['No', 'Judul', 'Format', 'Durasi'],
  [['1', 'Gigi bolong besar, harus dicabut?', 'Tindakan asli → dokter menjelaskan', '45–50 detik (termasuk penutup 4 detik)']])

H2('Standar teknis')
P('Satu rasa: tenang, bersih, menjelaskan. Lebih banyak putih, teks secukupnya.')
L('Rekam')
for t in [
 'HP vertikal 9:16, kamera belakang, 4K atau 1080p, 30 fps. Lap lensa dulu.',
 'Dokter memakai mic clip-on. Tanpa mic, jarak HP ke mulut paling jauh 1 meter.',
 'Lampu ruang praktik menyala semua. AC tetap jalan (suara ruangan dipakai), tapi tidak ada musik atau TV di latar.',
 'Rekam 2–3 detik diam sebelum dan sesudah dokter bicara, untuk ruang potong.',
 'Jangan sampai masuk frame: wajah pasien yang jelas, monitor berisi nama/data pasien, layar rontgen dengan label pasien, nominal tagihan, seragam bertulisan UPG.',
 'Kirim semua take utuh (jangan dipotong di HP) ke folder Drive footage.']: B(t)
L('Tampilan (aturan berlaku Ruma)')
for t in [
 'Logo Ruma di pojok kiri atas sepanjang video, tanpa latar/kapsul putih. Teks judul dan label mulai di bawah logo.',
 'Warna: Turquoise #28CDBD untuk blok kata kunci, Deep Teal #354B49 untuk teks, putih/Mint White #E8F8F6 dominan. Tanpa oranye, tanpa gaya UPG.',
 'Huruf: Neue Montreal untuk judul, Montserrat untuk isi (selama Neue Montreal belum ada, Montserrat semua). Tanpa huruf kapital semua (referensi FDC memakai kapital, tidak ditiru).',
 'Subtitle gaya label: kotak putih, teks Deep Teal, 1 kata kunci berblok Turquoise, potongan 2–4 kata, maksimal 2 baris.',
 'Label nama saat dokter pertama muncul: “drg. [nama]”.',
 'Editing natural: crossfade ±0,24 detik, punch-in bergantian antar-kalimat, bunyi “kertas dibalik” saat pindah adegan.',
 'Area aman: teks penting di y 250–1520 (1080×1920).',
 'Wajah pasien di klip tindakan: blur halus (bukan mosaik). Wajah dokter boleh.',
 'Penutup seragam 4 detik Ruma: logo → tagline → @rumadentalmks · WA 0898-7735-463 · Jl. Rusa No. 65, Maricaya, Makassar. Ini satu-satunya tempat WA dan alamat muncul.']: B(t)
L('Suara')
for t in ['Suara asli dokter dan alat, dinormalisasi ke −14 LUFS. Tanpa musik (diganti suara ruangan yang terus-menerus).',
          'Pop kecil saat teks muncul.']: B(t)
L('Caption')
for t in ['Pendek, 2–3 kalimat, nada kalem menjelaskan. Baris pertama mengulang pertanyaan hook.',
          'Ajakan: simpan video. Tanpa harga, promo, WA, kata “murah/gratis”, dan tanpa klaim “tidak sakit” atau “cepat”.',
          'Cover: template thumbnail Ruma, judul maksimal 6 kata.']: B(t)

H2('Konten 1: Gigi bolong besar, harus dicabut?')
P('Penonton paham bahwa gigi yang bolong besar sampai saraf belum tentu harus dicabut, dan tahu apa itu perawatan saluran akar (PSA). Durasi 45–50 detik.')
P('Pemain: 1 dokter Ruma (drg. Ainun atau drg. Akbar, sesuai jadwal PSA). Pasien hanya tampak di klip tindakan, tanpa wajah jelas.')
P('Izin: pasien yang dirawat PSA memberi izin tertulis bahwa tindakannya direkam untuk konten (wajah tetap diblur).')
L('Bahan yang direkam')
for t in [
 'A. Tindakan PSA asli (8–12 klip pendek, 3–6 detik): alat file masuk ke saluran akar, dokter bekerja dengan loupe, irigasi, pengisian saluran, penutupan/tambalan akhir. Close-up ke gigi dan tangan, bukan ke wajah pasien. Kamera di tripod atau dipegang asisten di belakang bahu dokter.',
 'B. Dokter bicara ke kamera: duduk di kursi dokter di ruang praktik, kursi pasien terlihat di latar, framing setengah badan (wide) lalu satu take dada ke atas (dekat) untuk punch-in.',
 'C. Cutaway pendek: dokter menyiapkan alat, tangan memakai sarung tangan, ruang praktik Ruma yang rapi.']: B(t)
L('Poin bicara dokter (dengan bahasa dokter sendiri, bukan dihafal)')
Q('“Video tadi itu tahapan perawatan saluran akar, atau PSA.”')
for t in [
 'Kapan PSA jadi pilihan: gigi bolong besar, kerusakannya sudah sampai saraf, tapi sisa gigi yang sehat masih cukup untuk dipertahankan.',
 'Apa yang dikerjakan: bagian saraf yang meradang/terinfeksi dibersihkan, salurannya diisi, lalu gigi ditutup dengan tambalan akhir (atau crown, kalau dokter menilai perlu ⚠).',
 'Pesan penutup: “Jadi kalau gigimu bolong besar, jangan buru-buru minta dicabut. Periksa dulu, masih bisa dipertahankan atau tidak.”']: B(t)
P('Yang tidak diucapkan: “tidak sakit”, “cepat”, “pasti berhasil”, harga, jumlah kunjungan dan garansi (kecuali dokter memastikan dan Pak Dir setuju ⚠).')
L('Susunan video')
T(['Detik', 'Isi'], [
 ['0–3', 'Close-up tindakan PSA, suara asli alat, tanpa suara dokter. Teks hook: “Gigi bolong besar, / harus dicabut?” (kata kunci “dicabut?” berblok Turquoise).'],
 ['3–7', 'Klip tindakan mengecil menjadi kartu kecil di pojok, terbuka ke dokter yang duduk di ruang praktik. Dokter: “Video tadi itu tahapan perawatan saluran akar.” Judul muncul: “perawatan saluran akar (PSA)”.'],
 ['7–18', 'Dokter menjelaskan kapan PSA dipilih. Sisipan ilustrasi potongan gigi gaya buku pelajaran berlabel (email, dentin, saraf), lubang sampai saraf. Ilustrasi tanpa mata/wajah.'],
 ['18–32', 'Dokter menjelaskan langkahnya. Sisipan bergantian: klip tindakan asli sesuai langkah (dibersihkan → diisi → ditutup) dan ilustrasi 3 langkah yang sama.'],
 ['32–41', 'Pesan dokter: jangan buru-buru minta dicabut, periksa dulu. Punch-in ke wajah dokter.'],
 ['41–45', 'Kartu kecil: “Simpan untuk nanti”.'],
 ['45–49', 'Penutup seragam Ruma 4 detik.']])
P('Saat edit: pakai hanya ucapan dokter yang terdengar jelas; jangan menambah kata atau fakta yang tidak diucapkan. Klip yang memperlihatkan darah berlebihan atau wajah pasien yang tidak bisa diblur rapi dibuang.')
L('Caption IG')
Q('Gigi bolong besar, harus dicabut? Belum tentu. drg. [nama] jelaskan kapan perawatan saluran akar (PSA) jadi pilihan untuk mempertahankan gigi asli. Simpan dulu, siapa tahu nanti perlu.\n#rumadental #perawatansaluranakar #doktergigimakassar #makassar')
L('Cover')
P('Template thumbnail Ruma. Frame: dokter ber-loupe sedang menangani gigi atau dokter menunjuk ilustrasi. Judul 2 baris: “Gigi bolong besar,” / “harus dicabut?”.')

H2('Referensi dan catatan')
P('Video referensi: FDC Dental Clinic, “Ternyata, ini proses PSA” (61 detik, dari folder referensi Drive).')
L('Yang ditiru')
for t in [
 'Pembuka tanpa basa-basi: tindakan asli langsung diputar, penonton penasaran “ini apa?”.',
 'Peralihan kartu kecil dari tindakan ke dokter (“video tadi adalah…”): menyambungkan rasa penasaran ke penjelasan.',
 'Satu topik, satu dokter, penjelasan sebab-akibat yang runtut, ditutup ajakan “jangan langsung cabut, periksa dulu”.',
 'Dokter bergantian wide dan dekat supaya tidak monoton.']: B(t)
L('Yang diubah untuk Ruma')
for t in [
 'Musik latar dan logo outro FDC → tanpa musik (suara ruangan) dan penutup seragam Ruma 4 detik.',
 'Judul huruf kapital besar → judul huruf biasa dengan blok Turquoise.',
 'Animasi 3D gigi bergaya realistis → ilustrasi potongan gigi berlabel gaya buku pelajaran (template ilustrasi gigi Ruma yang sudah ada).',
 '“Pelayanan yang terbaik” → tidak dipakai (klaim tanpa bukti). Ajakan cukup simpan video dan periksa dulu.',
 'Logo di akhir saja → logo Ruma di pojok kiri atas sepanjang video.']: B(t)

H2('Yang perlu dipastikan sebelum rekam')
for t in [
 'Dokter yang tampil dan jadwal pasien PSA (drg. Ainun atau drg. Akbar).',
 'Izin tertulis pasien untuk direkam (tindakan, wajah diblur).',
 'Dokter membaca poin bicara dan membenarkan faktanya.',
 '⚠ Perlu dicek Pak Dir: crown setelah PSA disebut atau cukup “tambalan akhir”; jumlah kunjungan dan garansi PSA disebut atau tidak (bawaan brief: tidak disebut).']: B(t)
d.save('Brief Konten Ruma Dental - PSA (pola FDC).docx')
