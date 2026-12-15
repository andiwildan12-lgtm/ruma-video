import docx
from docx.shared import Pt, Cm
from docx.enum.section import WD_ORIENT
d = docx.Document()
s = d.sections[0]
s.orientation = WD_ORIENT.LANDSCAPE
s.page_width, s.page_height = s.page_height, s.page_width
for m in ('left_margin','right_margin','top_margin','bottom_margin'): setattr(s, m, Cm(1.8))
st = d.styles['Normal']; st.font.name = 'Arial'; st.font.size = Pt(10.5)
H1 = lambda t: d.add_heading(t, 1)
H2 = lambda t: d.add_heading(t, 2)
P = lambda t: d.add_paragraph(t)
B = lambda t: d.add_paragraph(t, style='List Bullet')
def L(t): d.add_paragraph().add_run(t).bold = True
def T(head, rows, w=None):
    t = d.add_table(rows=1, cols=len(head)); t.style = 'Table Grid'
    for c, h in zip(t.rows[0].cells, head):
        c.text = ''; c.paragraphs[0].add_run(h).bold = True
    for r in rows:
        for c, v in zip(t.add_row().cells, r): c.text = v
    if w:
        t.autofit = False
        for gc, x in zip(t._tbl.tblGrid.findall('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}gridCol'), w):
            gc.set('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}w', str(int(x*567)))
        for row in t.rows:
            for c, x in zip(row.cells, w): c.width = Cm(x)
    d.add_paragraph()

H1('Naskah Detail: Gigi ditambal, sebenarnya diapakan? (drg. Ainun)')
P('15 Des 2026 · Instagram @rumadentalmks · pilar Ruma Menjelaskan (TOFU) · 9:16 · ±49 detik (45 detik isi + 4 detik penutup) · turunan dari brief “Tambal Gigi drg. Ainun (pola FDC)”.')
P('Status: draf naskah. Ucapan dokter di bawah adalah usulan kalimat: drg. Ainun boleh mengucapkannya dengan bahasanya sendiri asal isinya sama. Kalimat bertanda ⚠ dicek drg. Ainun dulu (fakta medis). Tidak ada render sebelum rancangan berversi di-ACC.')

H2('Ringkasan ucapan dokter (±95 kata, ±38 detik bicara)')
for t in [
 'Video tadi itu tahapan menambal gigi.',
 'Gigi yang berlubang, selama lubangnya masih kecil dan belum sampai ke saraf, bisa ditambal. ⚠',
 'Pertama, bagian yang berlubang dan kotor dibersihkan dulu sampai bersih.',
 'Setelah itu giginya dikeringkan, lalu bahan tambal yang warnanya sama dengan gigi dimasukkan. ⚠',
 'Bahannya disinar supaya mengeras. ⚠',
 'Terakhir, tambalannya dibentuk mengikuti bentuk gigi, lalu gigitannya dicek supaya nyaman waktu mengunyah.',
 'Jadi kalau lubangnya masih kecil, cukup ditambal. Jangan ditunggu sampai besar, ya.']: B(t)

H2('Naskah per adegan')
P('Kolom “Teks layar”: kata dalam [kurung siku] = blok Turquoise, sisanya teks Deep Teal di kotak putih. Semua teks huruf biasa (tanpa kapital semua), Montserrat, di bawah logo (y ≥ 360) dan di atas y 1520.')
W = [2.3, 1.9, 6.6, 5.8, 4.8, 4.4]
T(['Adegan', 'Detik', 'Gambar (visual)', 'Ucapan dokter', 'Teks layar', 'Suara'], [
 ['1 · Hook', '0,0–3,0',
  'Extreme close-up gigi geraham bawah, ujung lampu sinar menempel dan menyala biru. Tangan drg. Ainun bersarung tangan masuk frame. Tanpa wajah pasien. Gerak pelan maju (zoom digital 100→108%).',
  '(tidak ada, hanya suara asli)',
  'Gigi ditambal, / sebenarnya [diapakan?] (muncul di 0,2 dtk, tetap sampai adegan 2 selesai)',
  'Bunyi “bip” lampu sinar asli + suara ruangan. Pop kecil saat teks muncul.'],
 ['2 · Montase', '3,0–5,5',
  'Tiga klip cepat ±0,8 dtk: (a) bur kecil membersihkan lubang, (b) semprotan udara ke gigi, (c) alat kecil merapikan permukaan tambalan. Close-up, sudut dari belakang bahu dokter.',
  '(tidak ada)',
  '(teks hook tetap)',
  'Suara asli bur dan semprotan, dikecilkan ke −6 dB supaya tidak bikin ngilu.'],
 ['3 · Kartu kecil', '5,5–9,0',
  'Klip terakhir mengecil jadi kartu kecil (sudut membulat, bayangan tipis) bergerak ke pojok kanan atas, membuka drg. Ainun yang duduk di kursi dokter, menghadap kamera, kursi pasien di latar. Framing setengah badan.',
  '“Video tadi itu tahapan menambal gigi.”',
  'Label nama: drg. Ainun (muncul 0,3 dtk setelah dokter terlihat, 2,5 dtk). Subtitle: tahapan [menambal gigi]',
  'Bunyi kertas dibalik saat kartu mengecil (−12 dB). Pop saat label.'],
 ['4 · Lubang kecil', '9,0–15,0',
  'Dokter bicara (wide) 2 dtk → ilustrasi 1 penuh layar: potongan gigi berlabel (email, dentin, saraf), lubang kecil di email/dentin, panah ke saraf dengan tanda “belum sampai”. Ilustrasi muncul bertahap: gigi → label → lubang.',
  '“Gigi yang berlubang, selama lubangnya masih kecil dan belum sampai ke saraf, bisa ditambal.” ⚠',
  'lubang kecil, / [belum sampai saraf]',
  'Kertas dibalik saat pindah ke ilustrasi. Suara ruangan tetap.'],
 ['5 · Langkah 1/4', '15,0–20,0',
  'Punch-in dokter (dada ke atas) 1,5 dtk → klip tindakan: bur kecil membersihkan lubang → ilustrasi 2a: lubang dibersihkan (bagian gelap hilang).',
  '“Pertama, bagian yang berlubang dan kotor dibersihkan dulu sampai bersih.”',
  'Chip pojok: 1/4 · Subtitle: bagian berlubang / [dibersihkan]',
  'Suara bur asli −8 dB. Punch-in: kertas dibalik −19 dB.'],
 ['6 · Langkah 2/4', '20,0–26,0',
  'Klip semprotan udara mengeringkan gigi → klip bahan tambal diambil dari tube/alat dan dimasukkan ke lubang → ilustrasi 2b: lubang terisi bahan sewarna gigi.',
  '“Setelah itu giginya dikeringkan, lalu bahan tambal yang warnanya sama dengan gigi dimasukkan.” ⚠',
  'Chip: 2/4 · Subtitle: dikeringkan, / bahan [sewarna gigi]',
  'Suara semprotan asli. Kertas dibalik ke ilustrasi.'],
 ['7 · Langkah 3/4', '26,0–31,0',
  'Klip lampu sinar menyala biru di gigi (take berbeda dari hook, sudut lebih lebar, terlihat tangan asisten memegang pelindung oranye bila ada) → ilustrasi 2c: sinar di atas tambalan.',
  '“Bahannya disinar supaya mengeras.” ⚠',
  'Chip: 3/4 · Subtitle: bahannya [disinar]',
  'Bunyi bip lampu sinar asli.'],
 ['8 · Langkah 4/4', '31,0–37,0',
  'Klip alat kecil membentuk permukaan tambalan → klip kertas artikulasi digigit pasien (crop ke mulut dan dagu saja, mata tidak masuk; bila masuk, blur halus) → ilustrasi 2d: tambalan rata dengan permukaan gigi.',
  '“Terakhir, tambalannya dibentuk mengikuti bentuk gigi, lalu gigitannya dicek supaya nyaman waktu mengunyah.”',
  'Chip: 4/4 · Subtitle: dibentuk, / [cek gigitan]',
  'Suara ruangan. Kertas dibalik ke ilustrasi.'],
 ['9 · Pesan', '37,0–43,0',
  'Punch-in ke wajah dokter (dada ke atas), dokter menatap kamera, tenang. Di tengah kalimat kedua, ilustrasi 3 muncul di bawah wajah (setengah layar bawah): lubang kecil vs lubang besar mendekati saraf, berdampingan.',
  '“Jadi kalau lubangnya masih kecil, cukup ditambal. Jangan ditunggu sampai besar, ya.”',
  'masih kecil, / [cukup ditambal]',
  'Pop saat ilustrasi muncul. Suara ruangan.'],
 ['10 · Simpan', '43,0–45,0',
  'Wide dokter tersenyum kecil / mengangguk (take diam setelah selesai bicara). Kartu putih kecil di tengah bawah.',
  '(tidak ada)',
  'Kartu: [Simpan] untuk nanti',
  'Pop saat kartu muncul.'],
 ['11 · Penutup', '45,0–49,0',
  'Penutup seragam Ruma (template resmi): logo → tagline → @rumadentalmks · WA 0898-7735-463 · Jl. Rusa No. 65, Maricaya, Makassar.',
  '(tidak ada)',
  '(sesuai template)',
  'Shimmer penutup sesuai template.'],
], W)
P('Sepanjang video: logo Ruma di pojok kiri atas tanpa latar putih; crossfade ±0,24 dtk di setiap potongan; suara ruangan terus-menerus; tanpa musik; audio akhir −14 LUFS.')

H2('Daftar shot untuk hari rekaman')
P('Rekam dengan HP vertikal 9:16, 4K/30 fps, lampu ruang praktik menyala semua. Dokter memakai mic clip-on. Rekam 2–3 detik diam sebelum dan sesudah setiap take.')
T(['No', 'Shot', 'Untuk adegan', 'Catatan'], [
 ['S1', 'Close-up lampu sinar menyala di gigi, 2 take: sangat dekat (hook) dan agak lebar (langkah 3)', '1, 7', 'Tripod/asisten di belakang bahu dokter. Fokus manual ke gigi.'],
 ['S2', 'Bur kecil membersihkan lubang, 6–8 dtk', '2, 5', 'Tanpa wajah pasien.'],
 ['S3', 'Semprotan udara ke gigi, 4 dtk', '2, 6', ''],
 ['S4', 'Bahan tambal diambil dan dimasukkan ke lubang, 6 dtk', '6', 'Kalau bahannya dari tube/kapsul, tampilkan sekilas tanpa merek terbaca.'],
 ['S5', 'Alat kecil merapikan/membentuk tambalan, 6 dtk', '2, 8', ''],
 ['S6', 'Kertas artikulasi digigit, 4 dtk', '8', 'Crop mulut dan dagu saja.'],
 ['S7', 'drg. Ainun bicara, setengah badan (wide), seluruh ucapan 2–3 kali', '3, 4, 10', 'Kursi pasien terlihat di latar, monitor tanpa data pasien.'],
 ['S8', 'drg. Ainun bicara, dada ke atas (dekat), seluruh ucapan 2 kali', '5–9', 'Bila hanya 1 kamera, rekam ulang sesudah S7 dengan HP dimajukan.'],
 ['S9', 'drg. Ainun diam tersenyum/mengangguk ke kamera, 5 dtk', '10', ''],
 ['S10', 'Cadangan: dokter menyiapkan alat, memakai sarung tangan, ruang praktik rapi (masing-masing 3–4 dtk)', 'Cadangan', 'Pengganti bila klip tindakan kurang bagus.'],
], [1.2, 9, 3, 10])

H2('Arahan untuk drg. Ainun')
for t in [
 'Bicara santai seperti menjelaskan ke pasien di kursi, bukan membaca. Satu kalimat, jeda sebentar, kalimat berikutnya (memudahkan potong).',
 'Kalau ada kalimat yang kurang pas secara medis, ubah dengan kata-kata dokter sendiri. Yang penting urutannya: dibersihkan → dikeringkan, bahan dimasukkan → disinar → dibentuk dan cek gigitan.',
 'Hindari menyebut: “tidak sakit”, “cepat”, “awet seumur hidup”, harga, garansi, lama tindakan dalam menit.',
 'Ucapan “Video tadi itu tahapan menambal gigi” diucapkan sambil melirik ke arah pojok kanan atas (tempat kartu kecil nanti muncul), lalu kembali ke kamera.']: B(t)

H2('Versi tanpa klip tindakan (bila tidak ada pasien yang bersedia)')
for t in [
 'Adegan 1: ganti dengan close-up dokter mengambil alat lampu sinar dan menyalakannya ke arah tangan sendiri (tanpa pasien). Teks hook sama.',
 'Adegan 2: ganti dengan tiga cutaway S10.',
 'Adegan 3: kalimat dokter menjadi “Gigi ditambal itu ada tahapannya.”',
 'Adegan 5–8: ilustrasi penuh layar untuk tiap langkah, diselingi punch-in dokter.']: B(t)

H2('Teks pendukung')
L('Caption IG')
P('Gigi ditambal, sebenarnya diapakan? drg. Ainun jelaskan langkahnya dari dibersihkan sampai dicek gigitannya. Lubang masih kecil? Cukup ditambal, jangan ditunggu sampai besar. Simpan dulu, siapa tahu nanti perlu.')
P('#rumadental #tambalgigi #doktergigimakassar #makassar')
L('Cover')
P('Template thumbnail Ruma. Frame dari S1 (lampu sinar menyala) atau drg. Ainun ber-loupe. Judul 2 baris: “Gigi ditambal,” / “sebenarnya diapakan?”.')

H2('Dicek sebelum rekam')
for t in [
 '⚠ drg. Ainun: kalimat adegan 4, 6, 7 (fakta “belum sampai saraf”, “dikeringkan”, “disinar supaya mengeras”), dan apakah perlu menyebut bahan dimasukkan berlapis.',
 'Izin tertulis pasien untuk direkam.',
 '⚠ Pak Dir: garansi dan lama tindakan tidak disebut (bawaan organik).']: B(t)
d.save('Naskah Detail - Tambal Gigi drg. Ainun.docx')
