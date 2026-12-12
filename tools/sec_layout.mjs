// ページの指定セクションの文字・線・背景の位置を読み取ってJSONに（PSD作成用）
// usage: node sec_layout.mjs <url> <sectionId> <out.json>
import { spawn } from 'node:child_process';
import fs from 'node:fs';
const [url, sid, out] = process.argv.slice(2);
const port = 9333 + Math.floor(Math.random() * 300);
const prof = fs.mkdtempSync('/private/tmp/claude-501/s/351281412776/scratchpad/chrome-');
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', '--hide-scrollbars', `--remote-debugging-port=${port}`, `--user-data-dir=${prof}`, 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let ws;
for (let i = 0; i < 50; i++) { try { const j = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); const p = j.find(t => t.type === 'page'); if (p) { ws = new WebSocket(p.webSocketDebuggerUrl); break; } } catch {} await sleep(200); }
await new Promise(r => ws.onopen = r);
let id = 0; const pend = {};
ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && pend[m.id]) { pend[m.id](m); delete pend[m.id]; } };
const send = (method, params = {}) => new Promise(r => { const i = ++id; pend[i] = r; ws.send(JSON.stringify({ id: i, method, params })); });
await send('Emulation.setDeviceMetricsOverride', { width: 375, height: 800, deviceScaleFactor: 2, mobile: false });
await send('Page.navigate', { url }); await sleep(2500);
const expr = `(() => {
 const sec = document.getElementById(${JSON.stringify(sid)}); const R0 = sec.getBoundingClientRect();
 const rel = r => ({ x: r.left - R0.left, y: r.top - R0.top, w: r.width, h: r.height });
 const res = { w: R0.width, h: R0.height, bg: getComputedStyle(sec).backgroundColor, boxes: [], lines: [], dots: [], texts: [] };
 const all = [sec, ...sec.querySelectorAll('*')];
 for (const el of all) {
  const cs = getComputedStyle(el), r = el.getBoundingClientRect();
  if (el !== sec && cs.backgroundColor !== 'rgba(0, 0, 0, 0)') res.boxes.push({ ...rel(r), c: cs.backgroundColor, rad: parseFloat(cs.borderTopLeftRadius) || 0 });
  for (const side of ['Top', 'Bottom']) { const bw = parseFloat(cs['border' + side + 'Width']); if (bw > 0 && cs['border' + side + 'Style'] !== 'none') res.lines.push({ x: r.left - R0.left, y: (side === 'Top' ? r.top : r.bottom - bw) - R0.top, w: r.width, h: bw, c: cs['border' + side + 'Color'], dash: cs['border' + side + 'Style'] === 'dashed' }); }
  for (const ps of ['::before', '::after']) { const p = getComputedStyle(el, ps); if (p.content === 'none' || p.content === 'normal') continue;
   if (p.backgroundColor !== 'rgba(0, 0, 0, 0)') {
    const w = parseFloat(p.width), h = parseFloat(p.height); let x, y;
    if (p.position === 'absolute') { x = r.left + parseFloat(p.left); y = r.top + parseFloat(p.top); }
    else { x = r.left + (r.width - w) / 2; y = r.bottom - h - parseFloat(p.marginBottom || 0); }
    res.dots.push({ x: x - R0.left, y: y - R0.top, w, h, c: p.backgroundColor, rad: parseFloat(p.borderTopLeftRadius) || 0 }); } }
  { const lines = []; let cur = null; const rg = document.createRange();
   for (const n of el.childNodes) { if (n.nodeType !== 3 || !n.textContent.trim()) continue;
    for (let i = 0; i < n.length; i++) { rg.setStart(n, i); rg.setEnd(n, i + 1); const rr = rg.getClientRects()[0]; const ch = n.textContent[i];
     if (!rr) continue; if (!cur || rr.top > cur.top + 4) { cur = { top: rr.top, s: '', l: rr.left, r: rr.right, h: rr.height }; lines.push(cur); }
     cur.s += ch; cur.r = Math.max(cur.r, rr.right); cur.l = Math.min(cur.l, rr.left); } }
   const ls = lines.map(l => ({ s: l.s.replace(/\\s+$/,'').replace(/^\\s+/,''), x: l.l - R0.left, y: l.top - R0.top, w: l.r - l.l, h: l.h })).filter(l => l.s);
   if (!ls.length) continue;
   res.texts.push({ lines: ls, fs: parseFloat(cs.fontSize), lh: parseFloat(cs.lineHeight) || parseFloat(cs.fontSize) * 1.5, c: cs.color, op: parseFloat(cs.opacity) * (el.parentElement ? parseFloat(getComputedStyle(el.parentElement).opacity) : 1),
     fw: parseInt(cs.fontWeight), ff: cs.fontFamily, ls: parseFloat(cs.letterSpacing) || 0, al: cs.textAlign, cls: el.className || el.tagName }); } }
 return res; })()`;
const v = (await send('Runtime.evaluate', { expression: expr, returnByValue: true })).result.result.value;
fs.writeFileSync(out, JSON.stringify(v, null, 1)); chrome.kill(); process.exit(0);
