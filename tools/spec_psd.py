# 仕様表（サイズ・重さ等）をテキストレイヤー入りPSDに：python3 tools/spec_psd.py → Photoshop で実行
import os, sys, json, math, subprocess
sys.path.insert(0, os.path.dirname(__file__))
from data import KING_ITEMS, MOGU_ITEMS, KING_SETS, MOGU_SET
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'PSD_仕様表'); PREV = sys.argv[1] if len(sys.argv) > 1 else OUT
def hexrgb(h): h = h.lstrip('#'); return [int(h[i:i+2], 16) for i in (0, 2, 4)]
jobs = []
def add(prefix, no, it, theme):
    if not it['spec']: return
    t = dict(king=dict(bg='#FFF6EC', lab='#E60012', val='#1A1110', line='#EAD9C2', fl='HiraginoSans-W7', fv='HiraginoSans-W3'),
             mogu=dict(bg='#FFF1E8', lab='#E8380D', val='#222222', line='#F2D9C8', fl='HiraMaruProN-W4', fv='HiraMaruProN-W4'))[theme]
    rows, y = [], 12
    for a, b in it['spec']:
        lines = max(1, math.ceil(sum(1 if ord(c) < 128 else 2 for c in b) / 34)); h = lines * 46 + 36
        rows.append(dict(a=a, b=b, y=y, h=h)); y += h
    name = f'{prefix}_ITEM{no:02d}_{it["name"]}_仕様'
    jobs.append(dict(name=name, H=y + 12, rows=rows, **{k: (hexrgb(v) if v.startswith('#') else v) for k, v in t.items()}))
for no, k in enumerate(KING_SETS[0]['items'], 1): add('王様_福袋A', no, KING_ITEMS[k], 'king')
for no, k in enumerate(KING_SETS[1]['items'], 1): add('王様_福袋B', no, KING_ITEMS[k], 'king')
for no, k in enumerate(MOGU_SET['items'], 1): add('MOGU', no, MOGU_ITEMS[k], 'mogu')
jsx = '''#target photoshop
app.preferences.rulerUnits = Units.PIXELS; app.preferences.typeUnits = TypeUnits.PIXELS; app.displayDialogs = DialogModes.NO;
var JOBS = %s, OUT = %s, PREV = %s;
function col(a){ var c = new SolidColor(); c.rgb.red=a[0]; c.rgb.green=a[1]; c.rgb.blue=a[2]; return c; }
function rect(doc, x, y, w, h, c, nm){ var l = doc.artLayers.add(); l.name = nm; doc.selection.select([[x,y],[x+w,y],[x+w,y+h],[x,y+h]]); doc.selection.fill(col(c)); doc.selection.deselect(); return l; }
function txt(doc, s, x, y, w, h, font, c, nm){ var l = doc.artLayers.add(); l.kind = LayerKind.TEXT; l.name = nm; var t = l.textItem;
  t.kind = TextType.PARAGRAPHTEXT; t.position = [x, y]; t.width = w; t.height = h; t.contents = s; t.font = font; t.size = 30; t.useAutoLeading = false; t.leading = 46; t.color = col(c); return l; }
for (var i = 0; i < JOBS.length; i++) { var j = JOBS[i];
  var doc = app.documents.add(750, j.H, 72, j.name, NewDocumentMode.RGB, DocumentFill.WHITE);
  doc.selection.selectAll(); doc.selection.fill(col(j.bg)); doc.selection.deselect(); doc.activeLayer.name = "背景";
  for (var r = 0; r < j.rows.length; r++) { var w = j.rows[r];
    if (r > 0) rect(doc, 28, w.y, 694, 2, j.line, "線" + r);
    txt(doc, w.a, 28, w.y + 18, 150, w.h - 10, j.fl, j.lab, w.a);
    txt(doc, w.b, 184, w.y + 18, 540, w.h - 10, j.fv, j.val, w.a + "：内容"); }
  doc.saveAs(new File(OUT + "/" + j.name + ".psd"), new PhotoshopSaveOptions(), true);
  var po = new PNGSaveOptions(); doc.saveAs(new File(PREV + "/" + j.name + ".png"), po, true);
  doc.close(SaveOptions.DONOTSAVECHANGES); }
"ok " + JOBS.length;
''' % (json.dumps(jobs, ensure_ascii=False), json.dumps(OUT, ensure_ascii=False), json.dumps(PREV, ensure_ascii=False))
p = os.path.join(ROOT, 'tools', 'spec_psd.jsx'); open(p, 'w', encoding='utf-8').write(jsx)
print(len(jobs), 'jobs ->', p)
