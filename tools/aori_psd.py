# セクションを（既定はあおり）、背景（文字なし画像）＋文字レイヤーのPSDに（幅1000px）
import os, sys, json, re, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'PSD_ブロック'); os.makedirs(OUT, exist_ok=True)
TMP = sys.argv[1]; os.makedirs(TMP, exist_ok=True)
HTML, SID, NAME = (sys.argv[2:5] + ['aori.html', 'aori', '王様_あおり'][len(sys.argv[2:5]):])
K = 1000 / 375; url = 'file://' + os.path.join(ROOT, HTML); sid = SID; name = NAME
jf = os.path.join(TMP, sid + '.json'); bg = os.path.join(TMP, sid + '_bg.png')
subprocess.run(['node', os.path.join(ROOT, 'tools', 'sec_layout.mjs'), url, sid, jf], check=True)
subprocess.run(['node', os.path.join(ROOT, 'tools', 'sec_shot.mjs'), url, sid, bg, str(K), '1'], check=True)
def rgba(s):
    v = [float(x) for x in re.findall(r'[\d.]+', s)]; return [int(v[0]), int(v[1]), int(v[2])], (v[3] if len(v) > 3 else 1)
def font(ff, fw):
    if ff.startswith('Num'): return 'Jost-SemiBold', False
    if 'Maru' in ff.split(',')[0]: return 'HiraMaruProN-W4', fw >= 600
    w = {300: 3, 400: 3, 500: 5, 600: 6, 700: 7, 800: 8, 900: 9}.get(fw, 3); return f'HiraginoSans-W{w}', False
d = json.load(open(jf)); items = []
for t in d['texts']:
    c, a = rgba(t['c']); f, fb = font(t['ff'], t['fw']); L = t['lines'][0]
    base = L['y'] + (L['h'] * .76 if L['h'] > t['fs'] * 1.2 else t['fs'] * .88)
    cen = t['al'] == 'center'; x = (L['x'] + L['w'] / 2) if cen else min(l['x'] for l in t['lines'])
    s = '\r'.join(l['s'] for l in t['lines'])
    items.append(dict(s=s, x=x*K, y=base*K, size=t['fs']*K, lead=t['lh']*K, c=c, op=a, font=f, fb=fb, tr=round(t['ls'] / t['fs'] * 1000), cen=cen,
                      mix=bool(re.search(r'[0-9A-Za-z]', s)) and bool(re.search(r'[^\x00-\x7f]', s)), nm=s.replace('\r', '')[:14]))
jsx = r'''#target photoshop
app.preferences.rulerUnits = Units.PIXELS; app.preferences.typeUnits = TypeUnits.PIXELS; app.displayDialogs = DialogModes.NO;
var IT = %s, OUTF = %s, BG = %s;
function col(a){ var c = new SolidColor(); c.rgb.red=a[0]; c.rgb.green=a[1]; c.rgb.blue=a[2]; return c; }
var doc = app.open(new File(BG)); doc.resizeImage(UnitValue(1000, "px"), null, 72, ResampleMethod.BICUBIC);
doc.activeLayer.isBackgroundLayer = false; doc.activeLayer.name = "背景（和柄・枠）";
for (var j = 0; j < IT.length; j++) { var it = IT[j]; var l = doc.artLayers.add(); l.kind = LayerKind.TEXT; l.name = it.nm; var t = l.textItem;
  t.contents = it.s; t.font = it.font; t.size = it.size; t.useAutoLeading = false; t.leading = it.lead; t.color = col(it.c); t.tracking = it.tr; if (it.fb) t.fauxBold = true;
  if (it.cen) t.justification = Justification.CENTER; t.position = [it.x, it.y]; l.opacity = it.op*100;
  if (it.mix) try { var d=new ActionDescriptor(), r=new ActionReference(); r.putProperty(charIDToTypeID("Prpr"), stringIDToTypeID("paragraphStyle")); r.putEnumerated(charIDToTypeID("TxLr"), charIDToTypeID("Ordn"), charIDToTypeID("Trgt"));
    d.putReference(charIDToTypeID("null"), r); var p=new ActionDescriptor(); p.putString(stringIDToTypeID("mojiKumiName"), "Photoshop6MojiKumiNone"); d.putObject(charIDToTypeID("T   "), stringIDToTypeID("paragraphStyle"), p);
    executeAction(charIDToTypeID("setd"), d, DialogModes.NO); } catch (e) {} }
doc.saveAs(new File(OUTF + ".psd"), new PhotoshopSaveOptions(), true);
var jo = new JPEGSaveOptions(); jo.quality = 10; doc.saveAs(new File(OUTF + "_確認.jpg"), jo, true); doc.close(SaveOptions.DONOTSAVECHANGES);
"ok " + IT.length;
''' % (json.dumps(items, ensure_ascii=False), json.dumps(os.path.join(OUT, name), ensure_ascii=False), json.dumps(bg))
jp = os.path.join(TMP, sid + '_psd.jsx'); open(jp, 'w', encoding='utf-8').write(jsx)
r = subprocess.run(['osascript', '-e', f'with timeout of 1500 seconds\ntell application "Adobe Photoshop 2026" to do javascript (read POSIX file "{jp}" as «class utf8»)\nend timeout'], capture_output=True, text=True)
print(r.stdout, r.stderr)
