// Genera la lámina del sistema (7 dimensiones × 7 palabras) en PNG: node tools/poster/render.cjs [salida.png]
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1520 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'sistema.html'));
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
  await p.screenshot({ path: process.argv[2] || path.join(__dirname, 'sunset-sistema.png') });
  await b.close();
})();
