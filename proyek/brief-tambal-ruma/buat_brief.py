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

H1('Brief Konten Ruma Dental: Gigi ditambal, sebenarnya diapakan?')
P('15 Des 2026 · disusun untuk Dwi (tim marketing) · Instagram @rumadentalmks')
P('Satu Reels edukasi dengan pola video referensi FDC Dental Clinic (“Ternyata, ini proses PSA”), topiknya diganti ke tambal gigi: tindakan tambal asli diputar dulu tanpa suara dokter, lalu drg. Ainun menjelaskan apa yang barusan ditonton, dibantu ilustrasi. Pilar Ruma Menjelaskan (TOFU): tujuannya orang paham proses tambal gigi dan mau menyimpan videonya, bukan jualan.')
P('Status: draf. Fakta medis di bawah wajib dicek drg. Ainun sebelum rekam. Bagian bertanda ⚠ perlu dicek Pak Dir.')

H2('Ringkasan')
T(['No', 'Judul', 'Format', 'Durasi'],
  [['1', 'Gigi ditambal, sebenarnya diapakan?', 'Tindakan asli → dokter menjelaskan + ilustrasi', '45–50 detik (termasuk penutup 4 detik)']])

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

H2('Konten 1: Gigi ditambal, sebenarnya diapakan?')
P('Penonton tahu langkah tambal gigi dari awal sampai selesai, jadi tidak takut menebak-nebak, dan paham kenapa lubang kecil sebaiknya ditambal sebelum membesar. Durasi 45–50 detik.')
P('Pemain: drg. Ainun. Pasien hanya tampak di klip tindakan, tanpa wajah jelas.')
P('Izin: pasien yang ditambal memberi izin tertulis bahwa tindakannya direkam untuk konten (wajah tetap diblur).')
P('Beda dengan konten drg. Ainun sebelumnya: “Dijelaskan dulu, baru ditambal” membahas konsultasi tambal ulang, “Di balik loupe” membahas alat. Konten ini membahas langkah tambal gigi baru, jadi jangan memakai ulang ucapan atau footage dua konten itu.')
L('Bahan yang direkam (rekaman baru)')
for t in [
 'A. Tindakan tambal asli (8–12 klip pendek, 3–6 detik), satu klip per langkah: bagian gigi yang berlubang dibersihkan, gigi dikeringkan, bahan tambal sewarna gigi dimasukkan, disinar, dibentuk dan dirapikan, cek gigitan dengan kertas artikulasi. Close-up ke gigi dan tangan, bukan ke wajah pasien. Kamera di tripod atau dipegang asisten di belakang bahu dokter.',
 'B. drg. Ainun bicara ke kamera: duduk di kursi dokter di ruang praktik, kursi pasien terlihat di latar, framing setengah badan (wide) lalu satu take dada ke atas (dekat) untuk punch-in.',
 'C. Cutaway pendek: dokter menyiapkan alat, tangan memakai sarung tangan, lampu sinar dinyalakan, ruang praktik Ruma yang rapi.']: B(t)
L('Ilustrasi (dibuat saat edit)')
for t in [
 'Potongan gigi gaya buku pelajaran berlabel (email, dentin, saraf), memakai template ilustrasi gigi Ruma yang sudah ada. Tanpa mata atau wajah.',
 'Ilustrasi 1: lubang kecil di email/dentin, belum sampai saraf.',
 'Ilustrasi 2: langkah tambal berurutan, satu gambar per langkah (lubang dibersihkan → bahan diisi → disinar → rata dengan permukaan gigi).',
 'Ilustrasi 3 (untuk pesan): lubang kecil vs lubang yang membesar mendekati saraf.',
 'Kalau ada pasien yang tidak bersedia direkam, video tetap bisa jalan dengan ilustrasi menggantikan klip tindakan; pembuka diganti close-up dokter menyiapkan bahan tambal.']: B(t)
L('Poin bicara dokter (dengan bahasa drg. Ainun sendiri, bukan dihafal)')
Q('“Video tadi itu tahapan menambal gigi.”')
for t in [
 'Pertama, bagian gigi yang berlubang dan kotor dibersihkan dulu sampai bersih.',
 'Gigi dikeringkan, lalu bahan tambal sewarna gigi dimasukkan dan disinar supaya mengeras (dokter yang menentukan detail langkahnya, mis. berlapis atau tidak ⚠).',
 'Terakhir, tambalan dibentuk mengikuti bentuk gigi dan gigitannya dicek supaya nyaman.',
 'Pesan penutup: “Kalau lubangnya masih kecil, cukup ditambal. Jangan ditunggu sampai besar, ya.” (Kalimat “kalau masih kecil, cukup ditambal” sudah pernah disetujui Pak Dir di iklan tambal.)']: B(t)
P('Yang tidak diucapkan: “tidak sakit”, “cepat”, “awet seumur hidup”, harga, garansi (organik), lama tindakan dalam menit (kecuali dokter memastikan dan Pak Dir setuju ⚠).')
L('Susunan video')
T(['Detik', 'Isi'], [
 ['0–3', 'Close-up tindakan tambal (lampu sinar menyala biru di gigi), suara asli alat, tanpa suara dokter. Teks hook: “Gigi ditambal, / sebenarnya diapakan?” (kata kunci “diapakan?” berblok Turquoise).'],
 ['3–7', 'Klip tindakan mengecil menjadi kartu kecil di pojok, terbuka ke drg. Ainun yang duduk di ruang praktik. Dokter: “Video tadi itu tahapan menambal gigi.” Label: “drg. Ainun”.'],
 ['7–14', 'Ilustrasi 1: lubang kecil di gigi. Dokter menjelaskan lubang yang masih kecil bisa ditambal.'],
 ['14–32', 'Langkah tambal, bergantian klip tindakan asli dan ilustrasi 2 untuk langkah yang sama, dengan label langkah 1/4 sampai 4/4: dibersihkan → bahan diisi → disinar → dibentuk dan dicek gigitan.'],
 ['32–41', 'Pesan dokter + ilustrasi 3: jangan ditunggu sampai lubangnya besar. Punch-in ke wajah dokter.'],
 ['41–45', 'Kartu kecil: “Simpan untuk nanti”.'],
 ['45–49', 'Penutup seragam Ruma 4 detik.']])
P('Saat edit: pakai hanya ucapan dokter yang terdengar jelas; jangan menambah kata atau fakta yang tidak diucapkan. Klip yang memperlihatkan wajah pasien yang tidak bisa diblur rapi dibuang.')
L('Caption IG')
Q('Gigi ditambal, sebenarnya diapakan? drg. Ainun jelaskan langkahnya dari dibersihkan sampai dicek gigitannya. Lubang masih kecil? Cukup ditambal, jangan ditunggu sampai besar. Simpan dulu, siapa tahu nanti perlu.\n#rumadental #tambalgigi #doktergigimakassar #makassar')
L('Cover')
P('Template thumbnail Ruma. Frame: drg. Ainun ber-loupe dengan lampu sinar menyala di gigi. Judul 2 baris: “Gigi ditambal,” / “sebenarnya diapakan?”.')

H2('Referensi dan catatan')
P('Video referensi: FDC Dental Clinic, “Ternyata, ini proses PSA” (61 detik, dari folder referensi Drive). Polanya dipakai, topiknya diganti ke tambal gigi.')
L('Yang ditiru')
for t in [
 'Pembuka tanpa basa-basi: tindakan asli langsung diputar, penonton penasaran “ini apa?”.',
 'Peralihan kartu kecil dari tindakan ke dokter (“video tadi adalah…”): menyambungkan rasa penasaran ke penjelasan.',
 'Satu topik, satu dokter, penjelasan yang runtut, ditutup satu pesan sederhana.',
 'Dokter bergantian wide dan dekat supaya tidak monoton.']: B(t)
L('Yang diubah untuk Ruma')
for t in [
 'Musik latar dan logo outro FDC → tanpa musik (suara ruangan) dan penutup seragam Ruma 4 detik.',
 'Judul huruf kapital besar → judul huruf biasa dengan blok Turquoise.',
 'Animasi 3D gigi bergaya realistis → ilustrasi potongan gigi berlabel gaya buku pelajaran (template ilustrasi gigi Ruma yang sudah ada).',
 '“Pelayanan yang terbaik” → tidak dipakai (klaim tanpa bukti). Ajakan cukup simpan video.',
 'Logo di akhir saja → logo Ruma di pojok kiri atas sepanjang video.']: B(t)

H2('Yang perlu dipastikan sebelum rekam')
for t in [
 'Jadwal drg. Ainun dengan pasien tambal yang bersedia direkam.',
 'Izin tertulis pasien untuk direkam (tindakan, wajah diblur).',
 'drg. Ainun membaca poin bicara dan membenarkan urutan langkahnya.',
 '⚠ Perlu dicek Pak Dir: lama tindakan atau garansi disebut atau tidak (bawaan brief: tidak disebut di organik).']: B(t)
d.save('Brief Konten Ruma Dental - Tambal Gigi drg. Ainun (pola FDC).docx')
