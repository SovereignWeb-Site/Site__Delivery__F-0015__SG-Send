// Injected into every page before it loads: blurs secrets on screen only. It never changes the page's
// text or input values (an earlier version did, and the app then copied the masked link).
// window.__SECRETS is set by the recorder from private/redact.txt; patterns catch keys made at run time.
(() => {
  const PATS = [/\b[a-z]{2,12}-[a-z]{2,12}-\d{4}\b/, /sgit_private_read_[0-9a-f]+/, /https?:\/\/\S+#\S{6,}/, /^\s*\d+\s*$/];
  const hit = s => !!s && ((window.__SECRETS || []).some(x => x && s.includes(x)) || PATS.slice(0, 3).some(p => p.test(s)));
  const blur = e => { if (e && e.style && e.style.filter !== 'blur(9px)') e.style.filter = 'blur(9px)'; };
  const walk = (root) => {
    const tw = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    for (let n; (n = tw.nextNode());) {
      const v = n.nodeValue; if (!v || !v.trim()) continue;
      if (hit(v)) blur(n.parentElement);
      // the friendly key is drawn as separate word chips: blur everything in its box but the heading
      if (/Your friendly key/.test(v) && n.parentElement && n.parentElement.parentElement)
        [...n.parentElement.parentElement.children].forEach(c => { if (c !== n.parentElement) blur(c); });
      // the token's remaining-uses count
      if (PATS[3].test(v) && n.parentElement && /uses remaining/.test((n.parentElement.parentElement || {}).textContent || '')) blur(n.parentElement);
    }
    root.querySelectorAll('*').forEach(e => {
      if ((e.tagName === 'INPUT' || e.tagName === 'TEXTAREA') && e.type !== 'password' && hit(e.value)) blur(e);
      if (/^(CANVAS|IMG|svg|TABLE)$/i.test(e.tagName)) { const r = e.getBoundingClientRect();
        if (r.width >= 90 && r.width <= 400 && Math.abs(r.width - r.height) < 12) blur(e); }   // a QR code
      if (e.shadowRoot) { watch(e.shadowRoot); walk(e.shadowRoot); }
    });
  };
  // a MutationObserver runs before the next paint, so a secret is blurred before it is ever drawn
  const seen = new WeakSet();
  const watch = (root) => { if (seen.has(root)) return; seen.add(root);
    new MutationObserver(schedule).observe(root, { childList: true, subtree: true, characterData: true }); };
  // one walk per frame, in requestAnimationFrame: still before the paint, without slowing the app
  let queued = false; function schedule() { if (queued) return; queued = true; requestAnimationFrame(() => { queued = false; tick(); }); }
  // typed or pasted values do not mutate the DOM: blur the field on the input event itself
  document.addEventListener('input', ev => { const t = ev.composedPath()[0]; if (t && t.tagName && hit(t.value)) blur(t); }, true);
  const tick = () => { try { walk(document); } catch (e) {} };
  setInterval(tick, 200); document.addEventListener('DOMContentLoaded', () => { watch(document); tick(); });
})();
