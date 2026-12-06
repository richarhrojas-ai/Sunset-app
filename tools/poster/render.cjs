// Genera la lámina del sistema (7 dimensiones × 7 palabras) en PNG, con las palabras de la app:
//   node tools/poster/render.cjs [salida.png]   (fondo: SUNSET_BG=limpio por defecto, o SUNSET_BG=sol)
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const data = (await import(path.join(__dirname, '../../netlify/content/data.mjs'))).default;
  const y = data.years[0];
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1520 }, deviceScaleFactor: 2 });
  await p.addInitScript((v) => { window.SUNSET_BOARD = v; window.SUNSET_BG = v.bg; }, { dimensions: y.dimensions, board: y.board, bg: process.env.SUNSET_BG || 'limpio' });
  await p.goto('file://' + path.join(__dirname, 'sistema.html'));
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
  await p.screenshot({ path: process.argv[2] || path.join(__dirname, 'sunset-sistema.png') });
  await b.close();
})();
