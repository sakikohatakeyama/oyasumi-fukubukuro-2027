# 素材_もちもち/_blobs.json → 1形ずつシェイプレイヤーのPSD（色を変えられる）
import json, os, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, '素材_もちもち')
data = json.load(open(os.path.join(D, '_blobs.json'))); items = []
for i, b in enumerate(data):
    ox, oy = (i % 4) * 430 + 30, (i // 4) * 470 + 30; h = b['col'].lstrip('#')
    items.append(dict(nm=b['nm'], rgb=[int(h[k:k + 2], 16) for k in (0, 2, 4)],
                      pts=[[[a['a'][0] + ox, a['a'][1] + oy], [a['l'][0] + ox, a['l'][1] + oy], [a['r'][0] + ox, a['r'][1] + oy]] for a in b['anchors']]))
jsx = r'''#target photoshop
app.preferences.rulerUnits = Units.PIXELS; app.displayDialogs = DialogModes.NO;
var IT = %s, OUTF = %s, PREV = %s;
function cid(s){ return charIDToTypeID(s); } function sid(s){ return stringIDToTypeID(s); }
var doc = app.documents.add(1750, 1440, 72, "mochi", NewDocumentMode.RGB, DocumentFill.WHITE);
function fill(rgb, nm){ var d = new ActionDescriptor(), r = new ActionReference(); r.putClass(sid("contentLayer")); d.putReference(cid("null"), r);
  var d2 = new ActionDescriptor(), t = new ActionDescriptor(), c = new ActionDescriptor(); c.putDouble(cid("Rd  "), rgb[0]); c.putDouble(cid("Grn "), rgb[1]); c.putDouble(cid("Bl  "), rgb[2]);
  t.putObject(cid("Clr "), cid("RGBC"), c); d2.putObject(cid("Type"), sid("solidColorLayer"), t); d.putObject(cid("Usng"), sid("contentLayer"), d2);
  executeAction(cid("Mk  "), d, DialogModes.NO); doc.activeLayer.name = nm; return doc.activeLayer; }
fill([232, 56, 13], "背景（色を変えられます）"); var log = [];
for (var i = 0; i < IT.length; i++) { var it = IT[i];
  try { var spi = new SubPathInfo(); spi.closed = true; spi.operation = ShapeOperation.SHAPEXOR; var arr = [];
    for (var k = 0; k < it.pts.length; k++) { var p = new PathPointInfo(); p.kind = PointKind.SMOOTHPOINT; p.anchor = it.pts[k][0]; p.leftDirection = it.pts[k][2]; p.rightDirection = it.pts[k][1]; arr.push(p); }
    spi.entireSubPath = arr; var path = doc.pathItems.add("p" + i, [spi]);
    var rr = new ActionReference(); rr.putName(cid("Path"), "p" + i); var dd = new ActionDescriptor(); dd.putReference(cid("null"), rr); executeAction(cid("slct"), dd, DialogModes.NO);
    fill(it.rgb, it.nm); path.remove();
  } catch (e) { log.push("ERR " + it.nm + " " + e); } }
doc.layers[doc.layers.length - 1].remove();
doc.saveAs(new File(OUTF), new PhotoshopSaveOptions(), true);
var jo = new JPEGSaveOptions(); jo.quality = 9; doc.saveAs(new File(PREV), jo, true); doc.close(SaveOptions.DONOTSAVECHANGES);
log.push("ok " + IT.length); log.join("\n");
''' % (json.dumps(items, ensure_ascii=False), json.dumps(os.path.join(D, 'もちもち素材.psd'), ensure_ascii=False), json.dumps(os.path.join(D, '一覧_PSD確認.jpg'), ensure_ascii=False))
jp = '/private/tmp/claude-501/s/351281412776/scratchpad/rv/blobs.jsx'; open(jp, 'w').write(jsx)
r = subprocess.run(['osascript', '-e', 'with timeout of 900 seconds', '-e', f'tell application "Adobe Photoshop 2026" to do javascript (read POSIX file "{jp}" as «class utf8»)', '-e', 'end timeout'], capture_output=True, text=True)
print(r.stdout, r.stderr)
