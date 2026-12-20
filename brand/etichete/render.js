// Generează etichetele: 160 × 60 mm format final + 2 mm rezervă la tăiere pe fiecare latură (164 × 64 mm).
// Usage: node render.js  -> print/<id>.pdf, print/<id>.png (300 dpi), preview/<id>.png (cu linii de tăiere)
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const P = require('./products');
const D = __dirname, F = 'file://' + path.join(D, '../fonts/'), LOGO = 'file://' + path.join(D, '../logo-novensa.png');
const B = 2, TW = 160, TH = 60, W = TW + 2 * B, H = TH + 2 * B; // mm
const PANEL = [55, 50, 55];

const art = {
  rosehip: (c) => `<svg viewBox="0 0 100 100"><g fill="${c.accent}"><ellipse cx="38" cy="62" rx="15" ry="19" transform="rotate(-18 38 62)"/><ellipse cx="66" cy="58" rx="13" ry="17" transform="rotate(16 66 58)"/></g>
    <g fill="#3E7D33"><path d="M38 42c-8-10-2-20 6-22-2 8 0 15-6 22z"/><path d="M66 40c4-11 14-13 20-10-7 4-11 9-20 10z"/><path d="M50 30c-14-6-22 2-24 8 8-3 15-3 24-8z"/></g>
    <g fill="#F7B32B"><circle cx="30" cy="70" r="2"/><circle cx="72" cy="66" r="2"/></g></svg>`,
  lavender: (c) => `<svg viewBox="0 0 100 100"><g stroke="#5E8C4A" stroke-width="2.4" fill="none"><path d="M40 95C40 60 36 40 30 18"/><path d="M52 95c0-35 4-55 12-75"/><path d="M46 95c0-30 0-50 0-70"/></g>
    <g fill="${c.main}">${[18, 25, 32, 39, 46].map((y, i) => `<ellipse cx="${30 + i * 1.6}" cy="${y}" rx="3.4" ry="5"/><ellipse cx="${46}" cy="${y + 6}" rx="3.4" ry="5"/><ellipse cx="${64 - i * 2}" cy="${y + 2}" rx="3.4" ry="5"/>`).join('')}</g></svg>`,
  sun: (c) => `<svg viewBox="0 0 100 100"><g stroke="${c.main}" stroke-width="5" stroke-linecap="round">${Array.from({ length: 12 }, (_, i) => { const a = i * Math.PI / 6; return `<line x1="${50 + 30 * Math.cos(a)}" y1="${50 + 30 * Math.sin(a)}" x2="${50 + 42 * Math.cos(a)}" y2="${50 + 42 * Math.sin(a)}"/>`; }).join('')}</g>
    <circle cx="50" cy="50" r="22" fill="${c.main}"/><circle cx="50" cy="50" r="15" fill="#FFD75A"/></svg>`,
};

const css = (c) => `
@font-face{font-family:M;font-weight:900;src:url(${F}Montserrat-900.ttf)}@font-face{font-family:M;font-weight:800;src:url(${F}Montserrat-800.ttf)}@font-face{font-family:M;font-weight:600;src:url(${F}Montserrat-600.ttf)}
@font-face{font-family:I;font-weight:400;src:url(${F}Inter-400.ttf)}@font-face{font-family:I;font-weight:600;src:url(${F}Inter-600.ttf)}@font-face{font-family:I;font-weight:700;src:url(${F}Inter-700.ttf)}
@page{size:${W}mm ${H}mm;margin:0}*{margin:0;padding:0;box-sizing:border-box}
html,body{width:${W}mm;height:${H}mm;overflow:hidden;background:#fff;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.lab{position:absolute;inset:0;background:#fff;font-family:I;color:#1d1d1f}
.wash{position:absolute;top:0;bottom:0;left:${B + PANEL[0]}mm;width:${PANEL[1]}mm;background:radial-gradient(120% 80% at 50% 35%,#fff 0%,${c.soft} 75%)}
.edge{position:absolute;top:0;bottom:0;width:1.2mm;background:${c.main}}
.band{position:absolute;left:0;right:0;bottom:0;height:${B + 5.2}mm;background:linear-gradient(90deg,#9C7A2E,#D8B565 30%,#B8913A 55%,#E2C27A 80%,#9C7A2E)}
.band .t{position:absolute;left:${B + PANEL[0]}mm;width:${PANEL[1]}mm;bottom:${B + 1.1}mm;text-align:center;font:600 6.4pt M;letter-spacing:.32em;color:#fff}
.band .s{position:absolute;bottom:${B + 1.3}mm;font:600 5pt I;color:#fff;letter-spacing:.04em}
.pan{position:absolute;top:${B + 2.6}mm;bottom:${B + 7}mm}
.front{left:${B + PANEL[0]}mm;width:${PANEL[1]}mm;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:0 3mm}
.logo{height:5.2mm;margin-bottom:1.6mm}
.n1{font:800 9pt/1 M;letter-spacing:.18em;color:${c.deep}}
.n2{font:900 ${'{N2}'}pt/0.95 M;color:${c.deep};margin-top:.6mm;white-space:nowrap}
.big{font:900 ${'{BIG}'}pt/1 M;color:${c.main};margin-top:.4mm;white-space:nowrap}
.sub{font:700 7.2pt/1.25 I;color:#333;margin-top:1.2mm}
.pill{margin-top:1.8mm;background:${c.deep};color:#fff;font:800 6.6pt M;letter-spacing:.12em;padding:1mm 3.2mm;border-radius:10mm}
.art{position:absolute;width:11mm;height:11mm;right:1mm;top:-1.5mm;opacity:.95}
.side{padding:0 3mm;font-size:5.2pt;line-height:1.28}
.left{left:${B}mm;width:${PANEL[0]}mm}.right{left:${B + PANEL[0] + PANEL[1]}mm;width:${PANEL[2]}mm}
h4{font:800 6.2pt M;color:${c.deep};letter-spacing:.06em;text-transform:uppercase;margin:0 0 .8mm}
table{width:100%;border-collapse:collapse;margin-bottom:1.4mm}
th{font:700 5.2pt I;color:#fff;background:${c.deep};padding:.5mm .8mm;text-align:left}th:not(:first-child){text-align:right}
td{padding:.45mm .8mm;border-bottom:.15mm solid ${c.main}55}td:not(:first-child){text-align:right;white-space:nowrap}
tr:nth-child(even) td{background:${c.soft}}
.note{font-size:4.8pt;color:#555;margin-bottom:1.2mm}
p{margin-bottom:.8mm}b{font-weight:700}
.claim{font:600 5.4pt/1.25 I;color:${c.deep};border-left:.6mm solid ${c.main};padding-left:1.4mm;margin-bottom:1.3mm}
.ean{position:absolute;right:3.2mm;bottom:0;width:21mm;height:11mm;border:.25mm dashed #999;display:flex;align-items:center;justify-content:center;font:600 5pt I;color:#888;text-align:center;background:#fff}
.legal{padding-right:23mm}
`;

const html = (p) => {
  const c = p.c;
  const n2 = p.name[1] || '', n2pt = n2.length > 8 ? 17 : 22, bigpt = p.big.length > 4 ? 18 : 30;
  return `<!doctype html><html lang="ro"><head><meta charset="utf-8"><style>${css(c).replace('{N2}', n2pt).replace('{BIG}', bigpt)}</style></head><body><div class="lab">
  <div class="wash"></div><div class="edge" style="left:${B + PANEL[0]}mm"></div><div class="edge" style="left:${B + PANEL[0] + PANEL[1] - 1.2}mm"></div>
  <div class="pan side left">
    <h4>Valori nutriționale</h4>
    <table><tr><th>Per doza zilnică (${p.dose})</th><th>Cantitate</th><th>%VNR*</th></tr>
    ${p.rows.map((r) => `<tr><td>${r[0]}</td><td>${r[1]}</td><td>${r[2]}</td></tr>`).join('')}</table>
    <div class="note">*VNR = valori nutriționale de referință.${p.rows.some((r) => r[2] === '**') ? ' **VNR nestabilită.' : ''}</div>
    <p><b>Ingrediente:</b> ${p.ingredients}</p>
    <p><b>Mod de administrare:</b> ${p.use}</p>
  </div>
  <div class="pan front">
    <div class="art">${art[p.art](c)}</div>
    <img class="logo" src="${LOGO}">
    ${p.name[1] ? `<div class="n1">${p.name[0]}</div><div class="n2">${n2}</div>` : `<div class="n2" style="font-size:20pt;margin-top:2.5mm">${p.name[0]}</div>`}
    ${p.big ? `<div class="big">${p.big}</div>` : ''}
    <div class="sub">${p.sub}</div>
    <div class="pill">60 CAPSULE</div>
  </div>
  <div class="pan side right">
    <div class="claim">${p.claim}.</div>
    <p><b>Atenționări:</b> Nu depășiți doza zilnică recomandată. Suplimentele alimentare nu trebuie utilizate ca substitut pentru un regim alimentar variat și echilibrat și un mod de viață sănătos. A nu se lăsa la îndemâna și vederea copiilor mici. ${p.extraWarn} Produsul nu este un medicament.</p>
    <div class="legal"><p><b>Păstrare:</b> la temperatura camerei, ferit de lumină și umiditate.</p>
    <p><b>Producător/Distribuitor:</b> [completați denumirea și adresa]<br>Notificare MS/IBA nr. [___]</p>
    <p><b>Lot / A se consuma de preferință înainte de:</b> vezi ambalajul. <b>Cantitate netă:</b> 60 capsule</p></div>
    <div class="ean">COD DE BARE<br>EAN-13</div>
  </div>
  <div class="band"><div class="t">SUPLIMENT ALIMENTAR</div></div>
  ${'{GUIDES}'}
</div></body></html>`;
};

const guides = `<div style="position:absolute;left:${B}mm;top:${B}mm;width:${TW}mm;height:${TH}mm;outline:.2mm dashed #e0218a"></div>
  <div style="position:absolute;left:${B + PANEL[0]}mm;top:0;bottom:0;border-left:.2mm dotted #2a7be4"></div><div style="position:absolute;left:${B + PANEL[0] + PANEL[1]}mm;top:0;bottom:0;border-left:.2mm dotted #2a7be4"></div>`;

(async () => {
  for (const d of ['print', 'preview', 'tmp']) fs.mkdirSync(path.join(D, d), { recursive: true });
  const b = await chromium.launch();
  const pxW = W / 25.4 * 96, pxH = H / 25.4 * 96, scale = 300 / 96;
  const page = await b.newPage({ viewport: { width: Math.ceil(pxW), height: Math.ceil(pxH) }, deviceScaleFactor: scale });
  for (const p of P) {
    for (const [mode, g] of [['print', ''], ['preview', guides]]) {
      const f = path.join(D, 'tmp', `${p.id}-${mode}.html`);
      fs.writeFileSync(f, html(p).replace('{GUIDES}', g));
      await page.goto('file://' + f); await page.evaluate(() => document.fonts.ready);
      await page.screenshot({ path: path.join(D, mode, p.id + '.png'), clip: { x: 0, y: 0, width: pxW, height: pxH } });
      if (mode === 'print') await page.pdf({ path: path.join(D, 'print', p.id + '.pdf'), width: W + 'mm', height: H + 'mm', printBackground: true, pageRanges: '1' });
    }
    // overflow check
    const of = await page.evaluate(() => [...document.querySelectorAll('.pan')].map((e) => e.scrollHeight - e.clientHeight));
    console.log(p.id, 'overflow px per panel:', of.join(','));
  }
  await b.close();
})();
