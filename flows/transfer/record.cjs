// F-0015 flow: one encrypted transfer in the SG/Send web app, sender then recipient, recorded.
// Usage (from a work folder with private/): node record.cjs <outdir> <test-file>
// The access token is read from the environment by name and typed into the password field only.
// Secrets are masked on screen by ../tools/mask.js; the share link is read from the clipboard into memory only.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const TOK = process.env.SG_SEND_ACCESS_TOKEN; if (!TOK) throw new Error('SG_SEND_ACCESS_TOKEN not set');
const [out, file] = process.argv.slice(2); fs.mkdirSync(out, { recursive: true });
const MASK = fs.readFileSync(path.join(__dirname, '../tools/mask.js'), 'utf8');
const secrets = fs.existsSync('private/redact.txt') ? fs.readFileSync('private/redact.txt', 'utf8').split('\n').filter(Boolean) : [];
const W = { width: 1280, height: 800 };
const BASE = process.env.SEND_BASE || 'https://send.sgraph.ai';   // production is today's baseline (cl-8.decisions 2e15d44)
const shot = async (p, n) => { await p.waitForTimeout(400); await p.screenshot({ path: `${out}/${n}.png` }); };
(async () => {
  const b = await chromium.launch({ slowMo: 250 });
  const mk = async (dir) => { const c = await b.newContext({ viewport: W, recordVideo: { dir, size: W } });
    await c.grantPermissions(['clipboard-read', 'clipboard-write'], { origin: BASE });
    await c.addInitScript(`window.__SECRETS=${JSON.stringify(secrets)};` + MASK); return c; };
  // Sender
  const s = await mk(`${out}/video-sender`); const p = await s.newPage();
  await p.goto(BASE + '/en-gb/', { waitUntil: 'networkidle' }); await shot(p, '01-landing');
  await p.fill('#access-token-input', TOK); await p.click('#access-token-submit'); await p.waitForTimeout(2500); await shot(p, '02-ready');
  await p.setInputFiles('input[type=file]:not([webkitdirectory])', file); await p.waitForTimeout(1500); await shot(p, '03-options');
  await p.click('#upload-next-btn'); await p.waitForTimeout(1500); await shot(p, '04-confirm');
  await p.click('#upload-next-btn'); await p.waitForTimeout(6000); await shot(p, '05-done');
  const said = await p.evaluate(() => { let t=''; const w=e=>{ if(e.shadowRoot) w(e.shadowRoot); for(const c of e.childNodes){ if(c.nodeType===3) t+=c.textContent+' '; else if(c.nodeType===1 && !/SCRIPT|STYLE/.test(c.tagName)) w(c);} }; w(document.body); return t.replace(/\s+/g,' '); });
  fs.writeFileSync(`${out}/done-page-words.txt`, said);   // checked for secrets before it is kept
  await p.locator('button:visible', { hasText: 'Copy' }).nth(1).click(); await p.waitForTimeout(500);
  const link = await p.evaluate(() => navigator.clipboard.readText());   // in memory only, never written
  if (!(link.startsWith(BASE + '/') && link.includes('#'))) throw new Error('no share link on the clipboard');
  await p.waitForTimeout(1500); await s.close();
  // Recipient: a fresh browser context, no token, no account
  const r = await mk(`${out}/video-recipient`); const q = await r.newPage();
  await q.goto(link, { waitUntil: 'networkidle' }); await q.waitForTimeout(5000); await shot(q, '06-recipient');
  await q.mouse.wheel(0, 400); await q.waitForTimeout(1500); await shot(q, '07-recipient-scrolled');
  await r.close(); await b.close();
  for (const d of ['video-sender', 'video-recipient']) { const f = fs.readdirSync(`${out}/${d}`)[0]; fs.renameSync(`${out}/${d}/${f}`, `${out}/${d}.webm`); fs.rmdirSync(`${out}/${d}`); }
  console.log('recorded');
})();
