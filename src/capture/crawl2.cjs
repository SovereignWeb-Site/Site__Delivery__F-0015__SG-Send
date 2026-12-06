// Crawl dev.send.sgraph.ai/en-gb/ and same-site pages it links (depth 2); save text, links, screenshots.
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const out = process.argv[2]; fs.mkdirSync(out + '/text', {recursive:true}); fs.mkdirSync(out + '/shots', {recursive:true});
const start = 'https://dev.send.sgraph.ai/en-gb/';
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({viewport:{width:1280,height:800}, deviceScaleFactor:1});
  const seen = new Set(); const queue = process.argv.slice(3).map(u=>[u,2]); const index = [];
  while (queue.length && seen.size < 80) {
    const [url, d] = queue.shift(); const key = url.split('#')[0]; if (seen.has(key)) continue; seen.add(key);
    const p = await ctx.newPage();
    try {
      const r = await p.goto(key, {waitUntil:'networkidle', timeout:30000});
      await p.waitForTimeout(1500);
      const text = await p.evaluate(() => (function deep(n){let t='';const walk=(e)=>{if(e.shadowRoot)walk(e.shadowRoot);for(const c of e.childNodes){if(c.nodeType===3)t+=c.textContent;else if(c.nodeType===1){const st=getComputedStyle(c);if(st.display==='none'&&c.tagName!=='TEMPLATE')continue;if(['SCRIPT','STYLE','TEMPLATE'].includes(c.tagName))continue;walk(c);if(/^(P|DIV|LI|H[1-6]|SECTION|TR|BR|ARTICLE|HEADER|FOOTER)$/.test(c.tagName))t+='\n';}}};walk(n);return t.replace(/\n\s*\n+/g,'\n\n');})(document.body));
      const title = await p.title();
      const links = await p.evaluate(() => (function(){const r=[];const walk=(e)=>{if(e.shadowRoot)walk(e.shadowRoot);e.querySelectorAll&&e.querySelectorAll('*').forEach(x=>{if(x.tagName==='A'&&x.href)r.push(x);if(x.shadowRoot)walk(x.shadowRoot)});};walk(document);return r;})().map(a => ({href:a.href, text:(a.textContent||'').trim().slice(0,80)})));
      const slug = key.replace(/^https?:\/\//,'').replace(/[^a-z0-9]+/gi,'_').slice(0,100);
      fs.writeFileSync(`${out}/text/${slug}.txt`, `URL: ${key}\nTITLE: ${title}\nSTATUS: ${r && r.status()}\nFETCHED: ${new Date().toISOString()}\n\n${text}`);
      await p.screenshot({path:`${out}/shots/${slug}.png`, fullPage:true});
      index.push({url:key, status:r && r.status(), title, slug, depth:d, links});
      if (d < 2) for (const l of links) { try { const u = new URL(l.href); if ((u.hostname==='sgraph.ai'||u.hostname==='dev.send.sgraph.ai'||u.hostname==='send.sgraph.ai') && !/\.(zip|pdf|png|jpg|svg)$/.test(u.pathname) && u.search==='' && !seen.has(l.href.split('#')[0])) queue.push([l.href, d+1]); } catch(e){} }
    } catch (e) { index.push({url:key, error:String(e).slice(0,200), depth:d}); }
    await p.close();
  }
  fs.writeFileSync(out + '/index2.json', JSON.stringify(index, null, 1)); await b.close();
  console.log(index.map(i => `${i.status||'ERR'} d${i.depth} ${i.url}`).join('\n'));
})();
