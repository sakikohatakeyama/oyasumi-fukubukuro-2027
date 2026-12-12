# ページのセクションを、文字を直せるPSDに：python3 tools/sec_psd.py <プレビュー出力先>
# sec_layout.mjs でブラウザの実際の位置・改行を読み取り、Photoshop 2026 で組み立てる（2倍＝幅750px）
import os, sys, json, re, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'PSD_ブロック'); os.makedirs(OUT, exist_ok=True)
PREV = sys.argv[1]; TMP = os.path.join(PREV, 'lay'); os.makedirs(TMP, exist_ok=True)
JOBS = [('osama.html', 'info', '王様_販売のご案内'), ('osama.html', 'notice', '王様_ご購入前にご確認ください'),
        ('mogu.html', 'info', 'MOGU_販売のご案内'), ('mogu.html', 'notice', 'MOGU_ご購入前にご確認ください')]
K = 2
def rgba(s):
    v = [float(x) for x in re.findall(r'[\d.]+', s)]; return [int(v[0]), int(v[1]), int(v[2])], (v[3] if len(v) > 3 else 1)
def font(ff, fw):
    if ff.startswith('Num'): return ('Jost-SemiBold' if fw >= 600 else 'Jost-Medium'), False
    if 'Maru' in ff.split(',')[0]: return 'HiraMaruProN-W4', fw >= 600
    w = {300: 3, 400: 3, 500: 5, 600: 6, 700: 7, 800: 8, 900: 9}.get(fw, 3); return f'HiraginoSans-W{w}', False
docs = []
for page, sid, name in JOBS:
    jf = os.path.join(TMP, name + '.json')
    subprocess.run(['node', os.path.join(ROOT, 'tools', 'sec_layout.mjs'), 'file://' + os.path.join(ROOT, page), sid, jf], check=True)
    d = json.load(open(jf)); c, _ = rgba(d['bg'])
    doc = dict(name=name, W=round(d['w'] * K), H=round(d['h'] * K), bg=c, items=[])
    for b in d['boxes']:
        c, a = rgba(b['c']); doc['items'].append(dict(t='box', x=b['x']*K, y=b['y']*K, w=b['w']*K, h=b['h']*K, r=b['rad']*K, c=c, op=a, nm='ボックス'))
    for b in d['dots']:
        c, a = rgba(b['c']); doc['items'].append(dict(t='ell' if b['rad'] >= b['w'] / 2 - .1 else 'box', x=b['x']*K, y=b['y']*K, w=b['w']*K, h=b['h']*K, r=b['rad']*K, c=c, op=a, nm='飾り'))
    for i, l in enumerate(d['lines']):
        c, a = rgba(l['c']); doc['items'].append(dict(t='line', x=l['x']*K, y=l['y']*K, w=l['w']*K, h=max(2, l['h']*K), c=c, op=a, dash=l['dash'], nm=f'線{i+1}'))
    for t in d['texts']:
        c, a = rgba(t['c']); f, fb = font(t['ff'], t['fw']); L = t['lines'][0]
        base = L['y'] + (L['h'] * .76 if L['h'] > t['fs'] * 1.2 else t['fs'] * .88)
        cen = t['al'] == 'center'
        x = (L['x'] + L['w'] / 2) if cen else min(l['x'] for l in t['lines'])
        doc['items'].append(dict(t='txt', s='\r'.join(l['s'] for l in t['lines']), x=x*K, y=base*K, size=t['fs']*K, lead=t['lh']*K,
                                 c=c, op=a * t['op'], font=f, fb=fb, tr=round(t['ls'] / t['fs'] * 1000), cen=cen, mix=bool(re.search(r'[0-9A-Za-z]', ''.join(l['s'] for l in t['lines']))) and bool(re.search(r'[^\x00-\x7f]', ''.join(l['s'] for l in t['lines']))), nm=t['lines'][0]['s'][:14]))
    docs.append(doc)
jsx = r'''#target photoshop
app.preferences.rulerUnits = Units.PIXELS; app.preferences.typeUnits = TypeUnits.PIXELS; app.displayDialogs = DialogModes.NO;
var DOCS = %s, OUT = %s, PREV = %s;
function col(a){ var c = new SolidColor(); c.rgb.red=a[0]; c.rgb.green=a[1]; c.rgb.blue=a[2]; return c; }
function shape(it, kind){ var d=new ActionDescriptor(), r=new ActionReference(); r.putClass(stringIDToTypeID("contentLayer")); d.putReference(charIDToTypeID("null"), r);
  var d2=new ActionDescriptor(), cc=new ActionDescriptor(), d3=new ActionDescriptor(); cc.putDouble(charIDToTypeID("Rd  "), it.c[0]); cc.putDouble(charIDToTypeID("Grn "), it.c[1]); cc.putDouble(charIDToTypeID("Bl  "), it.c[2]);
  d3.putObject(charIDToTypeID("Clr "), charIDToTypeID("RGBC"), cc); d2.putObject(charIDToTypeID("Type"), stringIDToTypeID("solidColorLayer"), d3);
  var s=new ActionDescriptor(), P=charIDToTypeID("#Pxl"); s.putUnitDouble(charIDToTypeID("Top "),P,it.y); s.putUnitDouble(charIDToTypeID("Left"),P,it.x); s.putUnitDouble(charIDToTypeID("Btom"),P,it.y+it.h); s.putUnitDouble(charIDToTypeID("Rght"),P,it.x+it.w);
  if (kind == "rectangle") { s.putUnitDouble(charIDToTypeID("Rds "),P,it.r||0); d2.putObject(charIDToTypeID("Shp "), charIDToTypeID("Rctn"), s); }
  else d2.putObject(charIDToTypeID("Shp "), charIDToTypeID("Elps"), s); d.putObject(charIDToTypeID("Usng"), stringIDToTypeID("contentLayer"), d2);
  executeAction(charIDToTypeID("Mk  "), d, DialogModes.NO); var l = app.activeDocument.activeLayer; l.name = it.nm; l.opacity = it.op*100; return l; }
function line(doc, it){ var l = doc.artLayers.add(); l.name = it.nm; var segs = [];
  if (it.dash) { for (var x = it.x; x < it.x + it.w; x += 8) segs.push([x, Math.min(x + 4, it.x + it.w)]); } else segs.push([it.x, it.x + it.w]);
  for (var i = 0; i < segs.length; i++) doc.selection.select([[segs[i][0],it.y],[segs[i][1],it.y],[segs[i][1],it.y+it.h],[segs[i][0],it.y+it.h]], i ? SelectionType.EXTEND : SelectionType.REPLACE);
  doc.selection.fill(col(it.c)); doc.selection.deselect(); l.opacity = it.op*100; }
function txt(doc, it){ var l = doc.artLayers.add(); l.kind = LayerKind.TEXT; l.name = it.nm; var t = l.textItem;
  t.contents = it.s; t.font = it.font; t.size = it.size; t.useAutoLeading = false; t.leading = it.lead; t.color = col(it.c); t.tracking = it.tr; if (it.fb) t.fauxBold = true;
  if (it.cen) t.justification = Justification.CENTER; t.position = [it.x, it.y]; l.opacity = it.op*100;
  if (it.mix) try { var d=new ActionDescriptor(), r=new ActionReference(); r.putProperty(charIDToTypeID("Prpr"), stringIDToTypeID("paragraphStyle")); r.putEnumerated(charIDToTypeID("TxLr"), charIDToTypeID("Ordn"), charIDToTypeID("Trgt"));
    d.putReference(charIDToTypeID("null"), r); var p=new ActionDescriptor(); p.putString(stringIDToTypeID("mojiKumiName"), "Photoshop6MojiKumiNone"); d.putObject(charIDToTypeID("T   "), stringIDToTypeID("paragraphStyle"), p);
    executeAction(charIDToTypeID("setd"), d, DialogModes.NO); } catch (e) {} }
for (var i = 0; i < DOCS.length; i++) { var D = DOCS[i];
  var doc = app.documents.add(D.W, D.H, 72, D.name, NewDocumentMode.RGB, DocumentFill.WHITE);
  doc.selection.selectAll(); doc.selection.fill(col(D.bg)); doc.selection.deselect(); doc.activeLayer.name = "背景";
  for (var j = 0; j < D.items.length; j++) { var it = D.items[j];
    if (it.t == "box") shape(it, "rectangle"); else if (it.t == "ell") shape(it, "ellipse"); else if (it.t == "line") line(doc, it); else txt(doc, it); }
  doc.saveAs(new File(OUT + "/" + D.name + ".psd"), new PhotoshopSaveOptions(), true);
  doc.saveAs(new File(PREV + "/" + D.name + ".png"), new PNGSaveOptions(), true); doc.close(SaveOptions.DONOTSAVECHANGES); }
"ok " + DOCS.length;
''' % (json.dumps(docs, ensure_ascii=False), json.dumps(OUT, ensure_ascii=False), json.dumps(PREV, ensure_ascii=False))
jp = os.path.join(ROOT, 'tools', 'sec_psd.jsx'); open(jp, 'w', encoding='utf-8').write(jsx)
r = subprocess.run(['osascript', '-e', f'tell application "Adobe Photoshop 2026" to do javascript (read POSIX file "{jp}" as «class utf8»)'], capture_output=True, text=True)
print(r.stdout, r.stderr)
