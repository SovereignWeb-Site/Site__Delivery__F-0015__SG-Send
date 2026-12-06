// F-0015: one masked screenshot of the production upload zone after sign-in (evidence for the demo's closing quote).
// Usage (from a work folder): node upload-zone.cjs <out.png>. Token from the environment by name; secrets blurred by ../tools/mask.js.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const TOK = process.env.SG_SEND_ACCESS_TOKEN; if (!TOK) throw new Error('SG_SEND_ACCESS_TOKEN not set');
const MASK = fs.readFileSync(path.join(__dirname, '../tools/mask.js'), 'utf8');
(async () => {
  const b = await chromium.launch(); const c = await b.newContext({ viewport: { width: 1280, height: 800 } });
  await c.addInitScript('window.__SECRETS=[];' + MASK); const p = await c.newPage();
  await p.goto('https://send.sgraph.ai/en-gb/', { waitUntil: 'networkidle' });
  await p.fill('#access-token-input', TOK); await p.click('#access-token-submit');
  await p.getByText('Your files are encrypted in your browser before upload').first().waitFor({ timeout: 30000 });
  await p.waitForTimeout(1500); await p.screenshot({ path: process.argv[2] });
  const ver = await p.evaluate(() => (document.body.innerText.match(/v\d+\.\d+\.\d+/) || [''])[0]);
  console.log('shown on', ver, new Date().toISOString()); await b.close();
})();
