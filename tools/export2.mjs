// usage: node export.mjs <url> <outdir> <prefix>
import { spawn } from 'node:child_process';
import fs from 'node:fs';
const [url, outdir, prefix] = process.argv.slice(2);
fs.mkdirSync(outdir, { recursive: true });
const port = 9333 + Math.floor(Math.random()*200);
const prof = fs.mkdtempSync('/private/tmp/claude-501/s/351281412776/scratchpad/chrome-');
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${prof}`, '--hide-scrollbars', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let ws;
for (let i = 0; i < 50; i++) { try { const j = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); const p = j.find(t => t.type === 'page'); if (p) { ws = new WebSocket(p.webSocketDebuggerUrl); break; } } catch {} await sleep(200); }
await new Promise(r => ws.onopen = r);
let id = 0; const pend = {};
ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && pend[m.id]) { pend[m.id](m); delete pend[m.id]; } };
const send = (method, params = {}) => new Promise(r => { const i = ++id; pend[i] = r; ws.send(JSON.stringify({ id: i, method, params })); });
await send('Emulation.setDeviceMetricsOverride', { width: 375, height: 800, deviceScaleFactor: 2, mobile: false });
await send('Page.enable');
await send('Page.navigate', { url });
await sleep(2500);
const ev = async ex => (await send('Runtime.evaluate', { expression: ex, returnByValue: true, awaitPromise: true })).result.result.value;
await ev('document.fonts.ready.then(()=>1)');
const rects = await ev(`[...document.querySelectorAll('.wrap > section, .wrap > div.sum')].map(s=>{const r=s.getBoundingClientRect();return {id:s.id,x:r.left,y:r.top+scrollY,w:r.width,h:r.height}})`);
const H = await ev('document.documentElement.scrollHeight');
await send('Emulation.setDeviceMetricsOverride', { width: 375, height: Math.ceil(H), deviceScaleFactor: 2, mobile: false });
await sleep(800);
let n = 1;
for (const r of rects) {
  const res = await send('Page.captureScreenshot', { format: 'jpeg', quality: 92, clip: { x: r.x, y: r.y, width: r.w, height: r.h, scale: 1 }, captureBeyondViewport: true });
  const f = `${outdir}/${prefix}_${String(n++).padStart(2, '0')}.jpg`; fs.writeFileSync(f, Buffer.from(res.result.data, 'base64')); console.log(f, Math.round(r.h*2));
}
const full = await send('Page.captureScreenshot', { format: 'jpeg', quality: 85, captureBeyondViewport: true, clip: { x: 0, y: 0, width: 375, height: H, scale: 1 } });
fs.writeFileSync(`${outdir}/${prefix}_全体.jpg`, Buffer.from(full.result.data, 'base64'));
const pdf = await send('Page.printToPDF', { paperWidth: 375/96, paperHeight: H/96 + 0.1, printBackground: true, marginTop: 0, marginBottom: 0, marginLeft: 0, marginRight: 0 });
fs.writeFileSync(`${outdir}/${prefix}.pdf`, Buffer.from(pdf.result.data, 'base64'));
ws.close(); chrome.kill(); await sleep(800); try { fs.rmSync(prof, { recursive: true, force: true }); } catch {}
