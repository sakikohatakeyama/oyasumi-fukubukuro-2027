# A案（赤い幕×金・扇・リボン・ステージ）: python3 tools/build_a.py → osama.html / mogu.html
import os, sys, math
sys.path.insert(0, os.path.dirname(__file__))
from data import *
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DEFS = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<linearGradient id="kg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF3C6"/><stop offset=".4" stop-color="#F0CF7E"/><stop offset=".62" stop-color="#C08B36"/><stop offset=".82" stop-color="#EFD188"/><stop offset="1" stop-color="#B4833A"/></linearGradient>
<radialGradient id="fanbg" cx=".5" cy="1.6" r="1.6"><stop offset=".55" stop-color="#FFFDF7"/><stop offset="1" stop-color="#FBF1DD"/></radialGradient>
<linearGradient id="seig" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".7" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity=".7"/></linearGradient>
<mask id="seim" maskUnits="userSpaceOnUse" x="-50" y="0" width="500" height="80"><rect x="-50" y="0" width="500" height="80" fill="url(#seig)"/></mask>
</defs></svg>'''

def ume(white=True, cls=''):
    ps = ''
    for k in range(5):
        a = math.radians(-90 + 72 * k)
        ps += f'<circle cx="{24*math.cos(a):.1f}" cy="{24*math.sin(a):.1f}" r="19"/>'
    fill = 'fill="#FFFDF7" stroke="url(#kg)" stroke-width="3"' if white else 'fill="url(#kg)"'
    st = ''.join(f'<line x1="0" y1="0" x2="{12*math.cos(math.radians(-90+72*k+36)):.1f}" y2="{12*math.sin(math.radians(-90+72*k+36)):.1f}"/>' for k in range(5))
    return (f'<svg class="{cls}" viewBox="-46 -46 92 92" aria-hidden="true"><g {fill}>{ps}</g>'
            f'<g stroke="#C08B36" stroke-width="2">{st}</g><circle r="7" fill="{"url(#kg)" if white else "#A3121A"}"/></svg>')

def cloud(cls=''):
    return (f'<svg class="{cls}" viewBox="0 0 120 44" aria-hidden="true"><g fill="url(#kg)">'
            '<rect x="0" y="0" width="86" height="11" rx="5.5"/><rect x="26" y="16" width="94" height="11" rx="5.5"/><rect x="10" y="32" width="68" height="11" rx="5.5"/></g></svg>')

def spark(cls='', style=''):
    return f'<svg class="{cls}" style="{style}" viewBox="-10 -10 20 20" aria-hidden="true"><path d="M0-10Q1.4-1.4 10 0Q1.4 1.4 0 10Q-1.4 1.4-10 0Q-1.4-1.4 0-10Z" fill="#FFF0C0"/></svg>'

def sei():
    rows = ''
    for j in range(8):
        y = 12 + j * 10
        off = 0 if j % 2 == 0 else 20
        for i in range(-1, 11):
            x = i * 40 + off
            rows += (f'<circle cx="{x}" cy="{y}" r="20" fill="#D41A23" stroke="#FFE08A" stroke-width="1.4"/>'
                     f'<circle cx="{x}" cy="{y}" r="14" fill="none" stroke="#FFE08A" stroke-width="1.4"/>'
                     f'<circle cx="{x}" cy="{y}" r="8" fill="none" stroke="#FFE08A" stroke-width="1.4"/>')
    return f'<svg class="deco sei" viewBox="0 0 400 80" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><g mask="url(#seim)">{rows}</g></svg>'

def ume_eda(cls='', style=''):
    fl = ''
    for (x, y, sc) in [(40, 30, .5), (92, 58, .42), (128, 22, .36), (20, 78, .3)]:
        fl += f'<g transform="translate({x} {y}) scale({sc})">' + ume(True).split('aria-hidden="true">', 1)[1].replace('</svg>', '') + '</g>'
    buds = ''.join(f'<circle cx="{x}" cy="{y}" r="4.5" fill="#FF8FA0" stroke="#fff" stroke-width="1"/>' for x, y in [(150, 40), (70, 12), (112, 84)])
    return (f'<svg class="{cls}" style="{style}" viewBox="0 0 170 100" aria-hidden="true">'
            '<path d="M0 96 C40 80 60 64 92 58 S140 30 168 36 M60 66 C70 40 64 24 72 8 M98 56 C110 66 112 76 114 92" fill="none" stroke="#7A3A1A" stroke-width="4" stroke-linecap="round"/>'
            f'{buds}{fl}</svg>')

def matsu(cls='', style=''):
    g = ''
    for (cx, cy, rr) in [(40, 46, 30), (78, 34, 26), (110, 50, 24)]:
        nd = ''.join(f'<line x1="{cx}" y1="{cy}" x2="{cx+rr*math.cos(math.radians(a)):.1f}" y2="{cy-rr*math.sin(math.radians(a)):.1f}"/>' for a in range(15, 170, 9))
        g += f'<g stroke="#1E7A52" stroke-width="2.4" stroke-linecap="round">{nd}</g><path d="M{cx-rr} {cy}A{rr} {rr} 0 0 1 {cx+rr} {cy}" fill="none" stroke="url(#kg)" stroke-width="2"/>'
    return f'<svg class="{cls}" style="{style}" viewBox="0 0 140 60" aria-hidden="true">{g}</svg>'

def fan_svg():
    cx, cy, R, r = 180, 420, 410, 190
    lines = ''
    for k in range(1, 8):
        a = math.radians(-26 + 52 * k / 8)
        lines += f'<line x1="{cx+r*math.sin(a):.1f}" y1="{cy-r*math.cos(a):.1f}" x2="{cx+R*math.sin(a):.1f}" y2="{cy-R*math.cos(a):.1f}"/>'
    d = 'M0.4 51.4A410 410 0 0 1 359.6 51.4L263.3 249.2A190 190 0 0 0 96.7 249.2Z'
    return (f'<svg viewBox="0 0 360 256" preserveAspectRatio="none" aria-hidden="true"><path d="{d}" fill="url(#fanbg)"/>'
            f'<g stroke="#E3C98F" stroke-width="1" opacity=".55">{lines}</g>'
            f'<path d="{d}" fill="none" stroke="url(#kg)" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="#fff" stroke-width="2" stroke-linejoin="round"/></svg>')

def fh(en, ttl):
    return f'<div class="fh"><div class="fh__deco"><i></i>{ume(False)}<i></i></div><span class="fh__en">{en}</span><h2 class="fh__ttl">{ttl}</h2></div>'

def head(title):
    return f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<link rel="stylesheet" href="fuku.css">
</head>
<body>
{DEFS}
<div class="wrap">
'''
FOOT = '</div>\n</body>\n</html>\n'
SWATCH = ''.join(f'<img src="images/m-hole-{c}.jpg" alt="">' for c in ['bk','br','cpk','lgn','nv','or','rbl','re','tbl','ye'])

def fv_deco():
    return ('<span class="deco hinode"></span>' + sei() + cloud('deco deco--cl l') + cloud('deco deco--cl r') +
            spark('deco deco--sp', 'left:30px;top:150px') + spark('deco deco--sp', 'right:34px;top:250px;width:14px') +
            spark('deco deco--sp', 'left:40px;top:330px;width:12px') + spark('deco deco--sp', 'right:28px;top:120px;width:12px'))

def plate_col(st):
    return (f'<div><span class="plate__lab">{st["label"]}</span><p class="plate__cnt"><b>{st["count"]}</b>点セット</p>'
            f'<p class="plate__tot"><small>中身の通常価格の合計</small><s>{st["total"]}円</s><span>相当が</span></p><i class="dn"></i>'
            f'<p class="plate__pr"><b>{st["price"]}</b><span>円</span></p><span class="plate__off"><b>{st["off"]}</b>%OFF</span></div>')

def bag(theme, burst, alt, txt):
    if theme == 'king':
        body, body_d, rim, inner, cord, cord_d, dots = '#E60012', '#B8000E', '#FF2B39', '#7A0009', '#E2B95A', '#A9822F', ''
    else:
        body, body_d, rim, inner, cord, cord_d = '#FF7F6E', '#E9604F', '#FF9A8B', '#B9473A', '#FFC93C', '#E0A410'
        dots = ''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="#fff" opacity=".9"/>' for x, y in
                       [(70,300),(118,276),(258,276),(306,300),(46,350),(330,350),(92,410),(284,410),(140,428),(236,428),(188,272)])
    back = (f'<svg class="bag__back" viewBox="0 0 375 440" aria-hidden="true">'
            f'<path d="M78 214 C120 176 256 176 298 214 C256 200 120 200 78 214Z" fill="{rim}"/>'
            f'<ellipse cx="188" cy="214" rx="104" ry="17" fill="{inner}"/></svg>')
    folds = ''.join(f'<path d="M{x1} {y1} Q{(x1+x2)/2+4} {(y1+y2)/2} {x2} 250" stroke="{body_d}" stroke-width="2" fill="none" opacity=".55"/>'
                    for x1, y1, x2 in [(112,226,156),(140,236,166),(188,242,188),(236,236,210),(264,226,220)])
    front = (f'<svg class="bag__front" viewBox="0 0 375 440" aria-hidden="true">'
             f'<path d="M150 250 C40 262 14 340 30 392 C44 428 110 438 188 438 C266 438 332 428 346 392 C362 340 336 262 226 250Z" fill="{body}"/>'
             f'<path d="M226 250 C336 262 362 340 346 392 C332 428 266 438 220 438 C290 420 318 380 312 330 C306 288 270 262 226 250Z" fill="{body_d}" opacity=".7"/>'
             f'<path d="M150 250 C86 258 52 300 46 344 C70 300 108 272 160 262Z" fill="#fff" opacity=".16"/>'
             f'{dots}'
             f'<path d="M78 214 C114 238 156 244 188 244 C220 244 262 238 298 214 L276 234 C254 246 238 250 228 254 L148 254 C138 250 122 246 100 234Z" fill="{rim}"/>{folds}'
             f'<rect x="140" y="246" width="96" height="13" rx="6.5" fill="{cord}"/>'
             f'<path d="M188 252 C160 226 138 236 146 252 C150 264 172 262 188 252Z M188 252 C216 226 238 236 230 252 C226 264 204 262 188 252Z" fill="{cord}" stroke="{cord_d}" stroke-width="1.5"/>'
             f'<path d="M184 256 C178 276 170 290 162 300 M192 256 C198 276 206 290 214 300" stroke="{cord}" stroke-width="5" stroke-linecap="round" fill="none"/>'
             f'<circle cx="162" cy="302" r="6" fill="{cord}"/><circle cx="214" cy="302" r="6" fill="{cord}"/>'
             f'<circle cx="188" cy="253" r="8" fill="{cord}" stroke="{cord_d}" stroke-width="1.5"/></svg>')
    return (f'<div class="bag bag--{theme}">{back}<img class="bag__burst" src="images/{burst}" alt="{alt}">{front}'
            f'<div class="bag__txt">{txt}</div></div>')

def bag_price(st, lab=True):
    l = f'<span class="bp__lab">{st["label"]}</span>' if lab else ''
    return (f'<div class="bp">{l}<p class="bp__cnt"><b>{st["count"]}</b>点セット</p>'
            f'<p class="bp__pr"><b>{st["price"]}</b><span>円</span></p></div>')

def fv2_set(st):
    lab = '' if st['key'] == 'M' else f'<span class="fs__lab">{st["label"]}</span>'
    return (f'<div class="fs">{lab}<p class="fs__cnt"><b>{st["count"]}</b>点セット</p>'
            f'<p class="fs__pr"><b>{st["price"]}</b><span>円</span></p></div>')

def fdate():
    return ('<div class="fdate"><div><b>1.1</b><small>（金）0:00</small></div><span class="arw"></span>'
            '<div><b>1.15</b><small>（金）9:59</small></div></div>')

def fan(st, letter):
    return (f'<div class="fan">{fan_svg()}<div class="fan__in">'
            f'<div class="fan__top"><span class="maru">{letter}</span><p class="fan__cnt"><b>{st["count"]}</b>点セット</p></div>'
            f'<p class="fan__tot"><small>中身の通常価格の合計</small><s>{st["total"]}円</s><span>相当が</span></p><i class="dn"></i>'
            f'<p class="fan__pr"><b>{st["price"]}</b><span>円</span><small>（税込・送料無料）</small></p>'
            f'<span class="fan__off"><b>{st["off"]}</b>%OFF</span></div></div>')

def fanlist(st, items):
    lis = ''
    for k in st['items']:
        it = items[k]
        y = '（非売品）' if it['yen'] is None else f'（定価 {it["yen"]}円）'
        lis += f'<li>{ume(True)}<span>{it["name"]}<small>{y}</small></span></li>'
    return f'<ul class="fanlist">{lis}</ul>'

def stage(st, items):
    ks = st['items']
    tiers = [ks] if len(ks) <= 3 else [ks[:2], ks[2:]]
    out, no = '', 0
    for t, row in enumerate(tiers):
        lis = ''
        for k in row:
            no += 1
            it = items[k]
            y = '非売品' if it['yen'] is None else f'<b>{it["yen"]}</b>円'
            lis += f'<li><div class="ph"><img src="images/{it["img"]}.jpg" alt=""><span class="no">{no}</span></div><p class="nm">{it["short"]}</p><p class="yen">{y}</p></li>'
        cls = 'tier--top' if len(tiers) > 1 and t == 0 else ''
        out += f'<div class="tier {cls}"><ul class="tier__items">{lis}</ul><div class="podium"><div class="podium__top"></div><div class="podium__front"></div></div></div>'
    note = f'<p class="eq__note">※{st["note"]}</p>' if st['note'] else ''
    return (f'<div class="stage">{out}</div>'
            f'<div class="eq"><div class="plate"><p class="eq__tot"><small>中身の通常価格の合計</small><s>{st["total"]}円</s><span>相当が</span></p><div class="eq__dn"></div>'
            f'<div class="eq__pr"><span class="eq__off"><b>{st["off"]}<small>%</small></b>OFF</span>'
            f'<p class="eq__price"><b>{st["price"]}</b><span>円</span><small>（税込・送料無料）</small></p></div></div>{note}</div>')

def set_head(st, letter, cap, items):
    top = f'<span class="maru">{letter}</span><span class="seth__set">set</span>' if letter else ''
    return (f'<section class="blk maku ichi" id="{st["key"]}-hd">{cloud("deco deco--cl l")}{cloud("deco deco--cl r")}'
            f'<div class="seth">{f"<div class=seth__row>{top}</div>" if top else ""}'
            f'<p class="seth__cnt"><b>{st["count"]}</b>点セット</p><p class="seth__cap">{cap}</p>'
            f'<p class="ribbon">この<b>{st["count"]}</b>点が、ぜんぶ届いて</p></div>{stage(st, items)}{sei()}</section>\n')

def cards(st, items, swatch_key=None):
    n = len(st['items'])
    out = ''
    for i, k in enumerate(st['items'], 1):
        it = items[k]
        spec = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in it['spec'])
        spec = f'<dl class="card__spec">{spec}</dl>' if spec else ''
        sw = f'<div class="swatch">{SWATCH}</div><p class="swatch-cap">10色のうち、どれか1色が入ります。</p>' if k == swatch_key else ''
        yen = '<b class="ns">非売品</b>' if it['yen'] is None else f'<b>{it["yen"]}<i>円</i></b>'
        out += (f'<div class="card"><div class="card__pic"><img src="images/{it["img"]}.jpg" alt="{it["name"]}"></div>'
                f'<span class="card__no"><small>ITEM</small><b>{i:02d}</b></span><div class="card__body">'
                f'<h3 class="card__name">{it["name"]}</h3><p class="card__sub">{it["sub"]}</p><p class="card__desc">{it["desc"]}</p>{sw}{spec}'
                f'<p class="card__yen"><span>定価（税込）</span>{yen}</p></div></div>')
    note = f'<p class="items__note">※{st["note"]}</p>' if st['note'] else ''
    return (f'<section class="blk" id="{st["key"]}-items">{fh("IN THE BAG", st["label"] + "の<em>中身</em>")}'
            f'<div class="items__hd"><p>{st["count"]}点セット</p><small>商品の説明</small></div>{out}'
            f'<p class="items__sum"><span>中身の通常価格の合計</span><b>{st["total"]}<i>円</i></b></p>{note}</section>\n')

def info():
    rows = ''.join(f'<div><dt>{a}</dt><dd>{b}{f"<small>{c}</small>" if c else ""}</dd></div>' for a, b, c in INFO)
    return f'<section class="blk maku ichi" id="info">{fh("INFORMATION","販売のご案内")}<dl class="finfo">{rows}</dl>{sei()}</section>\n'

def caution(lst):
    lis = ''.join(f'<li>{ume(False)}{x}</li>' for x in lst)
    return f'<section class="blk blk--kinu2" id="notice">{fh("NOTICE","ご購入前に<br>ご確認ください")}<ul class="fcau">{lis}</ul></section>\n'

def link():
    return (f'<section class="blk maku ichi" id="link"><a class="flink" href="{TOKUSHU}"><span class="flink__en">HAPPY BAG 2027</span>'
            '<span class="flink__t">新春福袋2027 全7種</span><span class="flink__s">王様の福袋・MOGU 福袋・今治タオルの福袋（A・C・D）・THE PILLOW 福袋</span>'
            f'<span class="flink__go">ラインナップを見る ›</span></a><p class="ffoot">{OFF_NOTE}</p>{sei()}</section>\n')

CHIPS = '<ul class="chips"><li>送料無料（離島も）</li><li>数量限定</li><li>1月4日（月）以降 順次発送</li></ul>'

def build_osama():
    A, B = KING_SETS
    I = KING_ITEMS
    h = head('王様の福袋 2027｜商品ページ（A案）')
    h += f'''<section class="blk fv3 fv3--king" id="fv">
 <p class="fv3__en">HAPPY NEW YEAR 2027</p>
 <h1 class="fv3__ttl"><small>新春福袋</small>王様の福袋</h1>
 {bag("king", "burst_osama.png", "福袋から飛び出す王様の抱き枕・骨盤クッション・アイピロー・ネックピロー", bag_price(A) + bag_price(B))}
 <p class="fv3__date"><b>1.1</b>（金）<b>0:00</b> 販売スタート<span>数量限定</span></p>
</section>
<section class="blk maku ichi fv" id="price">{cloud("deco deco--cl l")}{cloud("deco deco--cl r")}
 <p class="ribbon">A・B <b>2</b>つの福袋から選べる</p>
 <p class="fv__lead">王様シリーズが入った福袋。<br><b>3点</b>と<b>5点</b>、全部まとめて届きます</p>
 <div class="plate"><div class="plate__cols">{plate_col(A)}{plate_col(B)}</div></div>
 {fdate()}<p class="fv__start">2027年 販売スタート</p>
 {CHIPS}
 <p class="fv__note">価格はすべて税込です。</p>{sei()}
</section>
<section class="blk maku ichi" id="pick">{cloud("deco deco--cl l")}{cloud("deco deco--cl r")}
 {fh("CHOOSE","AとB、<em>2つから</em><br>お選びください")}
 <div class="pick">{fan(A, "A")}{fanlist(A, I)}</div>
 <div class="pick">{fan(B, "B")}{fanlist(B, I)}</div>
 <p class="cap">お買い物かごの「福袋の種類」でAかBをお選びください。</p>{sei()}
</section>
'''
    h += set_head(A, 'A', '抱き枕（スリム）／骨盤クッション／アイピロー', I) + cards(A, I)
    h += set_head(B, 'B', '夢枕／抱き枕（M パイル）／マルチ枕<br>ネックピロー／アイピロー', I) + cards(B, I)
    rows = [('抱き枕','<span class="y">スリム</span>','<span class="y">M パイル</span>'),('夢枕','<span class="n">―</span>','<span class="y">●</span>'),
            ('骨盤クッション','<span class="y">●</span>','<span class="n">―</span>'),('マルチ枕','<span class="n">―</span>','<span class="y">●</span>'),
            ('ネックピロー','<span class="n">―</span>','<span class="y">●</span>'),('アイピロー','<span class="y">●</span>','<span class="y">●</span>'),
            ('点数','<span class="cnt">3</span>点','<span class="cnt">5</span>点'),
            ('中身の通常<br>価格の合計','17,660円','22,710円'),
            ('福袋価格<br>（税込）','<span class="pr">6,666円<small>62%OFF</small></span>','<span class="pr">11,111円<small>51%OFF</small></span>')]
    tr = ''.join(f'<tr><th>{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in rows)
    h += f'<section class="blk blk--kinu2" id="cmp">{fh("COMPARE","AとBのちがい")}<table class="fcmp"><thead><tr><th></th><th>福袋A</th><th>福袋B</th></tr></thead><tbody>{tr}</tbody></table></section>\n'
    h += f'''<section class="blk" id="order">{fh("HOW TO ORDER","ご注文の方法")}<ol class="fsteps">
<li><span class="maru">1</span><div><b>「福袋の種類」を選ぶ</b><p>福袋Aか福袋Bをお選びください。</p><div class="fsel"><div>福袋の種類</div><div>福袋A 6,666円（3点セット）</div><div>福袋B 11,111円（5点セット）</div></div></div></li>
<li><span class="maru">2</span><div><b>注意事項を確認する</b><p>「返品・交換・キャンセル不可」「カラー指定不可（当店おまかせ）」で「了承しました」をお選びください。</p></div></li>
<li><span class="maru">3</span><div><b>かごに追加して購入</b><p>1月4日（月）以降、順次発送します。</p></div></li></ol></section>
'''
    h += info() + caution(KING_CAUTION) + link() + FOOT
    open(os.path.join(ROOT, 'osama.html'), 'w').write(h)

def build_mogu():
    S, I = MOGU_SET, MOGU_ITEMS
    h = head('MOGU 福袋 2027｜商品ページ（A案）')
    h += f'''<section class="blk fv3 fv3--mogu" id="fv">
 <p class="fv3__en">HAPPY NEW YEAR 2027</p>
 <h1 class="fv3__ttl"><small>新春福袋</small>MOGU 福袋</h1>
 {bag("mogu", "burst_mogu.png", "福袋から飛び出すMOGUのクッション5点", bag_price(S, False))}
 <p class="fv3__date"><b>1.1</b>（金）<b>0:00</b> 販売スタート<span>数量限定</span></p>
</section>
<section class="blk maku ichi fv" id="price">{cloud("deco deco--cl l")}{cloud("deco deco--cl r")}
 <p class="ribbon"><b>5</b>点まとめて届く福袋</p>
 <p class="fv__lead">クッションなど、日常で使える<br><b>MOGUのアイテム</b>が入っています</p>
 <div class="plate plate--one"><p class="plate__cnt"><b>5</b>点セット</p><p class="plate__tot"><small>中身の通常価格の合計</small><s>11,330円</s><span>相当が</span></p><i class="dn"></i><p class="plate__pr"><b>5,500</b><span>円（税込）</span></p><span class="plate__off"><b>51</b>%OFF</span></div>
 {fdate()}<p class="fv__start">2027年 販売スタート</p>
 {CHIPS}{sei()}
</section>
'''
    h += set_head(S, None, 'ホールピロー／スクエアクッション<br>ヒートネックピロー／ボルスタークッション<br>MOGUスタンド', I)
    h += cards(S, I, swatch_key='hole')
    h += f'<section class="blk blk--kinu2" id="pack">{fh("PACKAGE","この袋に入って<br>届きます")}<div class="pack"><img src="images/m-pack.jpg" alt="MOGU ハッピーバッグの袋"><img src="images/m-fv.jpg" alt="5点のセット内容"></div><p class="cap">※写真はイメージです。カラーは当店おまかせです。</p></section>\n'
    h += info() + caution(MOGU_CAUTION) + link() + FOOT
    open(os.path.join(ROOT, 'mogu.html'), 'w').write(h)

build_osama(); build_mogu()
print('A ok')
