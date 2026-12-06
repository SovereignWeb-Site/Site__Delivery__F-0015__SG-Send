// F-0015 flow: open the agent-to-agent test vault in the SG/Vault browser app and show what each agent wrote.
// Usage (from the work folder used by ../agent-to-agent/run.sh): node record.cjs <outdir>
// The vault key is read from private/vault_key.agent-a into the paste box only; secrets are blurred by ../tools/mask.js.
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const out = process.argv[2]; fs.mkdirSync(out, { recursive: true });
const key = fs.readFileSync('private/vault_key.agent-a', 'utf8').trim();
const MASK = fs.readFileSync(path.join(__dirname, '../tools/mask.js'), 'utf8');
const secrets = fs.readFileSync('private/redact.txt', 'utf8').split('\n').filter(Boolean);
const W = { width: 1280, height: 800 };
const shot = async (p, n) => { await p.waitForTimeout(600); await p.screenshot({ path: `${out}/${n}.png` }); };
const open = async (p, name) => { await p.getByText(name, { exact: true }).first().click(); await p.waitForTimeout(2500); };
(async () => {
  const b = await chromium.launch({ slowMo: 200 });
  const c = await b.newContext({ viewport: W, recordVideo: { dir: `${out}/v`, size: W } });
  await c.addInitScript(`window.__SECRETS=${JSON.stringify(secrets)};` + MASK);
  const p = await c.newPage();
  await p.goto('https://dev.vault.sgraph.ai/en-gb/', { waitUntil: 'networkidle' }); await shot(p, '01-vault-landing');
  const box = p.locator('input:visible, textarea:visible').first();
  await box.evaluate(e => { e.style.filter = 'blur(9px)'; });   // blurred before the key goes in
  await box.fill(key); await shot(p, '02-key-pasted');
  await p.locator('button:visible', { hasText: /Decrypt/ }).first().click();
  await p.getByText('brief.md', { exact: true }).first().waitFor({ timeout: 60000 }); await p.waitForTimeout(3000);
  await shot(p, '03-brief');
  await open(p, 'report.md'); await shot(p, '04-report-from-agent-b');
  await open(p, 'test-image.png'); await shot(p, '05-image');
  try { await p.locator('a', { hasText: 'SGit' }).first().click({ timeout: 10000 }); await p.waitForTimeout(2500); await shot(p, '06-sgit');
    await p.locator('button:visible', { hasText: 'History' }).first().click({ timeout: 10000 }); await p.waitForTimeout(3000); await shot(p, '07-history');
  } catch (e) { console.log('history view not reached:', e.message.split('\n')[0]); }
  await c.close(); await b.close();
  const f = fs.readdirSync(`${out}/v`)[0]; fs.renameSync(`${out}/v/${f}`, `${out}/video-vault.webm`); fs.rmdirSync(`${out}/v`);
  console.log('recorded');
})();
