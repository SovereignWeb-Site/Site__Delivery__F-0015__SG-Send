const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage();
 await p.goto('https://sgraph.ai/en-gb/pricing/', {waitUntil:'networkidle'}); await p.waitForTimeout(1000);
 const n = await p.evaluate(() => { let c=0; const walk=(r)=>{ r.querySelectorAll('details').forEach(d=>{d.open=true;c++}); r.querySelectorAll('*').forEach(e=>{ if(e.shadowRoot) walk(e.shadowRoot)}) }; walk(document); return c; });
 // also click FAQ buttons if not details
 const t = await p.evaluate(() => { let t=''; const walk=(e)=>{ if(e.shadowRoot) walk(e.shadowRoot); for (const c of e.childNodes){ if(c.nodeType===3) t+=c.textContent; else if(c.nodeType===1 && !['SCRIPT','STYLE'].includes(c.tagName)) {walk(c); if(/^(P|DIV|LI|H\d|DETAILS|SUMMARY)$/.test(c.tagName)) t+='\n';} } }; walk(document.body); return t; });
 const i = t.indexOf('Common questions'); console.log('details opened:', n, '\nFETCHED', new Date().toISOString()); console.log(t.slice(i, i+4000).replace(/\n\s*\n+/g,'\n'));
 await b.close(); })();
