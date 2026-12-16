# もちもちコンセプト用「ふにゃっとした丸」素材：SVG（1形ずつ）＋一覧PNG＋PSD用JSON
import os, math, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, '素材_もちもち'); os.makedirs(os.path.join(OUT, 'svg'), exist_ok=True)

def polar(f, n=64):
    return [(f(2 * math.pi * i / n) * math.cos(2 * math.pi * i / n), f(2 * math.pi * i / n) * math.sin(2 * math.pi * i / n)) for i in range(n)]
def bez(pts, t=1 / 6):
    """閉じた点列 → Catmull-Rom を3次ベジェ（各アンカーの左右ハンドル）に"""
    n = len(pts); out = []
    for i in range(n):
        p0, p1, p2 = pts[i - 1], pts[i], pts[(i + 1) % n]
        dx, dy = (p2[0] - p0[0]) * t, (p2[1] - p0[1]) * t
        out.append(dict(a=p1, l=(p1[0] - dx, p1[1] - dy), r=(p1[0] + dx, p1[1] + dy)))
    return out
def fit(pts, size=400, pad=0):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]; w, h = max(xs) - min(xs), max(ys) - min(ys); s = (size - 2 * pad) / max(w, h)
    ox, oy = (size - w * s) / 2 - min(xs) * s, (size - h * s) / 2 - min(ys) * s
    return [(x * s + ox, y * s + oy) for x, y in pts]

C, S = math.cos, math.sin
def P(f):  # 極座標 r(θ)
    return lambda n: polar(f, n)
def Q(fx, fy):  # パラメータ式 (x(t), y(t))
    return lambda n: [(fx(2 * math.pi * i / n), fy(2 * math.pi * i / n)) for i in range(n)]
def sq(v, e): return math.copysign(abs(v) ** e, v)
SHAPES = [
    ('01_まんまる', P(lambda a: 1 + .04 * C(2 * a) + .03 * C(3 * a + 1))),
    ('02_おもち', Q(lambda t: 1.3 * sq(C(t), .7), lambda t: .8 * sq(S(t), .7) * (1 - .18 * (1 + S(t)) / 2))),
    ('03_ぺたん', P(lambda a: 1 + .3 * C(2 * a) - .05 * C(4 * a) + .04 * S(a))),
    ('04_たまご', P(lambda a: 1 + .12 * S(a) + .1 * C(2 * a + math.pi / 2))),
    ('05_ころっと', P(lambda a: 1 + .12 * C(3 * a + math.pi / 2) + .06 * C(2 * a))),
    ('06_ひょうたん', P(lambda a: 1 + .27 * C(2 * a - math.pi) + .07 * S(a))),
    ('07_くも', P(lambda a: 1 + .055 * C(5 * a + .3) + .08 * C(2 * a))),
    ('08_しずく', Q(lambda t: .85 * S(t) * abs(S(t / 2)) ** .7, lambda t: -C(t))),
    ('09_ゆらゆら', P(lambda a: 1 + .08 * C(3 * a + .6) + .05 * C(4 * a + 1.4) + .12 * C(2 * a))),
    ('10_ぷにっ', P(lambda a: 1 + .14 * C(2 * a + math.pi / 2) + .08 * C(3 * a - math.pi / 2) - .03 * C(4 * a))),
    ('11_とろーん', Q(lambda t: 1.35 * sq(C(t), .75) * (1 + .1 * (1 + S(t)) / 2), lambda t: .72 * sq(S(t), .8) * (1 - .25 * (1 + S(t)) / 2))),
    ('12_ころん', P(lambda a: 1 + .07 * C(3 * a + 2) + .05 * C(2 * a + .5))),
]
COLORS = [('黄', '#FFDD00'), ('オレンジ', '#F39800'), ('きみどり', '#B5D334'), ('ピンク', '#F7A8C4'), ('あお', '#2E6FD8'), ('しろ', '#FFFFFF')]
data = []
for k, (nm, g) in enumerate(SHAPES):
    pts = fit(g(40), 400, 6); anchors = bez(pts)
    col = COLORS[k % len(COLORS)][1]
    d = 'M%.1f,%.1f ' % anchors[0]['a'] + ' '.join('C%.1f,%.1f %.1f,%.1f %.1f,%.1f' % (*anchors[i]['r'], *anchors[(i + 1) % len(anchors)]['l'], *anchors[(i + 1) % len(anchors)]['a']) for i in range(len(anchors))) + ' Z'
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400"><path d="{d}" fill="{col}"/></svg>\n'
    open(os.path.join(OUT, 'svg', nm + '.svg'), 'w').write(svg)
    data.append(dict(nm=nm, col=col, d=d, anchors=anchors))
json.dump(data, open(os.path.join(OUT, '_blobs.json'), 'w'), ensure_ascii=False)
# 一覧（オレンジ地・白地の2段）
cells = ''.join(f'<g transform="translate({(i % 4) * 430 + 30},{(i // 4) * 470 + 30})"><path d="{b["d"]}" fill="{b["col"]}" stroke="{"#e6e0d8" if b["col"] == "#FFFFFF" else "none"}" stroke-width="2"/>'
                f'<text x="200" y="440" font-family="Hiragino Sans" font-size="26" text-anchor="middle" fill="#fff">{b["nm"]}</text></g>' for i, b in enumerate(data))
sheet = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1750 1440" width="1750" height="1440"><rect width="1750" height="1440" fill="#E8380D"/>{cells}</svg>'
open(os.path.join(OUT, '一覧.svg'), 'w').write(sheet)
print(len(data))
