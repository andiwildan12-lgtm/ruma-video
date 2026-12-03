// Render template rubrik Ruma ke PNG ukuran unggah.
// Pakai: node render.js <file.html> [file2.html ...] [--out folder]
// Feed: desain 540x720 -> 1080x1440. Story: 540x960 -> 1080x1920.
const path = require('path'); const fs = require('fs');
const { chromium } = require('playwright');
(async () => {
  const args = process.argv.slice(2); let out = 'out';
  const i = args.indexOf('--out'); if (i >= 0) { out = args[i + 1]; args.splice(i, 2); }
  if (!args.length) { console.log('Pakai: node render.js <file.html> [--out folder]'); process.exit(1); }
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  for (const f of args) {
    const p = await b.newPage({ viewport: { width: 540, height: 960 }, deviceScaleFactor: 2 });
    const rusak = [];
    p.on('requestfailed', r => rusak.push(r.url()));
    // File proyek cukup salinan HTML: rubrik.css, aset/, fonts/ yang tidak ada di folder proyek diambil dari folder template ini.
    const dir = path.dirname(path.resolve(f));
    await p.route('file://**', r => {
      const u = decodeURIComponent(new URL(r.request().url()).pathname);
      if (fs.existsSync(u)) return r.continue();
      const rel = path.relative(dir, u);
      const alt = path.join(__dirname, rel);
      if (!rel.startsWith('..') && fs.existsSync(alt)) return r.fulfill({ path: alt });
      return r.continue();
    });
    await p.goto('file://' + path.resolve(f));
    await p.evaluate(() => document.fonts.ready);
    const el = await p.$('body > div');
    const box = await el.boundingBox();
    const imgRusak = await p.$$eval('img', a => a.filter(x => !x.complete || !x.naturalWidth).map(x => x.getAttribute('src')));
    const file = path.join(out, path.basename(f, '.html') + '.png');
    await el.screenshot({ path: file });
    console.log(`${file}  ${box.width * 2}x${box.height * 2}` + (imgRusak.length ? `  GAMBAR TIDAK ADA: ${imgRusak.join(', ')}` : '') + (rusak.length ? `  GAGAL MUAT: ${rusak.length}` : ''));
    await p.close();
  }
  await b.close();
})();
