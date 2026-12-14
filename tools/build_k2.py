# 王様の福袋：MOGUデザイン（mogu2.jpg）と同じ構成の版 → osama2.html
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from data import *
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A, B = KING_SETS; I = KING_ITEMS

EN = {'dakiS': 'BODY PILLOW SLIM', 'kotsuban': 'SEAT CUSHION', 'eye': 'EYE PILLOW', 'yume': 'DREAM PILLOW',
      'dakiM': 'BODY PILLOW M', 'multi': 'MULTI PILLOW', 'neck': 'NECK PILLOW'}
TAG = {'dakiS': 'ムニュムニュの<br>やわらか感触！', 'kotsuban': 'デスクワークや<br>車の運転のおともに！', 'eye': 'アイマスクと枕が<br>ひとつになった！',
       'yume': '王様シリーズの<br>定番まくら', 'dakiM': 'やさしい肌ざわりの<br>パイルカバー付き', 'multi': '福袋でしか<br>手に入らない非売品！',
       'neck': '移動中や<br>デスクでのひと休みに'}
RANDOM = {'multi': 'どの色が届くかはお楽しみ！', 'neck': 'グレーかピンク、<br>どちらかが届きます'}
SIZE = {k: dict(I[k]['spec']).get('サイズ', '') for k in I}

UME = ('<svg viewBox="0 0 100 100" aria-hidden="true">' + ''.join(
    f'<circle cx="{50 + 27 * __import__("math").sin(a * 1.2566):.1f}" cy="{52 - 27 * __import__("math").cos(a * 1.2566):.1f}" r="24" fill="#fff"/>' for a in range(5))
    + '<circle cx="50" cy="52" r="30" fill="#fff"/></svg>')
KASUMI = ('<svg class="ksm {c}" viewBox="0 0 220 70" aria-hidden="true"><defs><linearGradient id="g{c}" x1="0" x2="1"><stop offset="0" stop-color="#C99A35"/><stop offset=".5" stop-color="#F3D27C"/><stop offset="1" stop-color="#C99A35"/></linearGradient></defs>'
          '<rect x="40" y="0" width="150" height="16" rx="8" fill="url(#g{c})"/><rect x="0" y="27" width="200" height="16" rx="8" fill="url(#g{c})"/><rect x="70" y="54" width="150" height="16" rx="8" fill="url(#g{c})"/></svg>')

def head():
    return '''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>王様の福袋 2027｜商品ページ</title>
<link rel="stylesheet" href="k2.css">
</head>
<body>
<div class="wrap">
'''

def price_box(st, en_lab):
    LS = {'dakiS': '（スリムサイズ）', 'dakiM': '（Mサイズ・パイルブルー）'}
    lst = ''.join(f'<li>{I[k]["name"]}{LS.get(k, "")}</li>' for k in st['items'])
    nt = f'<p class="pb__note">※{st["note"]}</p>' if st['note'] else ''
    return (f'<div class="pb"><p class="pb__catch"><small>{en_lab}</small>これ全部届く！</p>'
            f'<div class="pb__card"><span class="pb__off"><b>{st["off"]}<small>%</small></b>OFF</span><ul class="pb__list">{lst}</ul>'
            f'<p class="pb__tot">中身の通常価格の合計<b>{st["total"]}</b>円相当が</p>'
            f'<p class="pb__pr"><i>送料<br>無料</i><b>{st["price"]}</b><span><small>税込</small>円</span></p>{nt}</div></div>')

def item(no, k, short=False):
    it = I[k]
    nm = it["name"].replace("王様の", "<small>王様の</small>", 1)
    badge = f'<div class="ume">{UME}<span><small>ITEM</small>{no}</span></div>'
    if short:
        return (f'<section class="it" id="b-{no}">{badge}<div class="it__hd"><img class="it__cut" src="images/c-{k}.png" alt="{it["name"]}">'
                f'<div class="it__nm"><h3>{nm}</h3><p class="en">{EN[k]}</p><p class="sz">福袋Aと同じアイピローです</p></div></div></section>\n')
    sz = f'<p class="sz">サイズ：{SIZE[k]}</p>' if SIZE[k] else ''
    yen = '福袋だけの非売品' if it['yen'] is None else f'定価 {it["yen"]}円（税込）'
    rnd = (f'<div class="rnd"><p class="rnd__t">{RANDOM[k]}</p><p class="rnd__s">※お色は選べません</p></div>') if k in RANDOM else ''
    sub = f'<p class="sub">{it["sub"]}</p>' if it['sub'] else ''
    sub = sub.replace('（カラーはおまかせ）', '<br>（カラーはおまかせ）')
    sz = sz.replace('サイズ：約 幅27', 'サイズ：<br>約 幅27')
    return (f'<section class="it" id="{no}-{k}">{badge}<div class="it__hd"><div class="it__cw"><span class="it__tag">{TAG[k]}</span><img class="it__cut" src="images/c-{k}.png" alt="{it["name"]}"></div>'
            f'<div class="it__nm"><h3>{nm}</h3><p class="en">{EN[k]}</p>{sub}{sz}<p class="yen">{yen}</p></div></div>'
            f'<img class="it__ph" src="images/{it["img"]}.jpg" alt=""><p class="it__desc">{it["desc"]}</p>{rnd}</section>\n')

def build():
    h = head()
    h += '<section class="top" id="top"><p class="top__lim">数量限定販売</p><p class="top__date"><b>1</b>月<b>1</b>日<span class="dw">（金・祝）<br><b class="t">0:00</b></span>販売開始！</p></section>\n'
    h += (f'<section class="fv" id="fv">{KASUMI.format(c="k1")}{KASUMI.format(c="k2")}<img class="fv__pile" src="images/pile_osama.png" alt="王様の福袋に入る抱き枕・骨盤クッション・マルチ枕・アイピロー・ネックピロー">'
          '<div class="bag"><svg class="bag__h" viewBox="0 0 200 90" aria-hidden="true"><path d="M40 90 V36 Q40 10 70 10 H130 Q160 10 160 36 V90" fill="none" stroke="#E60012" stroke-width="20"/></svg>'
          '<div class="bag__b"><p class="bag__s">王様シリーズ</p><p class="bag__t">王様の<br><span>福袋</span></p><p class="bag__en">HAPPY BAG 2027</p></div>'
          '<div class="bag__cnt"><span><b>3</b>点</span>or<span><b>5</b>点</span></div></div>'
          '<p class="fv__cap">※写真は中身の一部です（夢枕は福袋Bに入ります）</p>'
          f'{price_box(A, "福袋A　王様シリーズ3点")}{price_box(B, "福袋B　王様シリーズ5点")}</section>\n')
    h += '<section class="ph" id="photo"><img src="images/o-b-yume.jpg" alt=""><img src="images/o-a-kotsuban.jpg" alt=""><img src="images/o-eye.jpg" alt=""><img src="images/o-b-neck.jpg" alt=""><img src="images/o-b-multi.jpg" alt=""></section>\n'
    h += ('<section class="ab wg" id="about"><p class="ab__en">ABOUT OSAMA SERIES</p><h2>王様シリーズとは？</h2>'
          '<div class="ab__card"><div class="ab__ph"><img class="ab__main" src="images/o-a-daki.jpg" alt=""><figure class="ab__bd"><img src="images/beads.png" alt="パウダー状の超極小ビーズとわた"><figcaption>超極小ビーズ<br>＋わた</figcaption></figure></div>'
          '<ol class="ab__pt">'
          '<li><b>1</b><div><h3>ほかにない、独特の感触</h3><p>流動性・柔軟性に優れたパウダー状の超極小ビーズと、わたをミックス。王様シリーズならではの感触です。</p></div></li>'
          '<li><b>2</b><div><h3>お店でも人気</h3><p>ネット通販だけでなく、有名雑貨店や量販店でも人気のシリーズです。</p></div></li>'
          '<li><b>3</b><div><h3>長く愛される日本製</h3><p>販売開始からずっと、何十年も愛されている日本製のブランドです。</p></div></li>'
          '</ol></div></section>\n')
    h += '<section class="sh" id="set"><h2>セット内容はこちら</h2><span class="sh__v"></span></section>\n'
    h += '<section class="set" id="set-A"><p class="set__lab"><b>福袋A</b>3点セット　6,666円</p></section>\n'
    for n, k in enumerate(A['items'], 1): h += item(n, k)
    h += '<section class="set" id="set-B"><p class="set__lab"><b>福袋B</b>5点セット　11,111円</p></section>\n'
    for n, k in enumerate(B['items'], 1): h += item(n, k, short=(k == 'eye'))
    rows = ''.join(f'<div><dt>{a}</dt><dd>{b}{f"<small>{c}</small>" if c else ""}</dd></div>' for a, b, c in INFO)
    h += f'<section class="last" id="recap"><img class="fv__pile" src="images/pile_osama.png" alt="">{price_box(A, "福袋A　王様シリーズ3点")}{price_box(B, "福袋B　王様シリーズ5点")}</section>\n'
    h += f'<section class="info" id="info"><h2>期間限定販売</h2><dl>{rows}</dl></section>\n'
    h += f'<section class="cau" id="notice"><h2>ご購入前に<br>ご確認ください</h2><ul>{"".join(f"<li>{x}</li>" for x in KING_CAUTION)}</ul></section>\n'
    h += ('<section class="end" id="greeting"><p class="end__v">二〇二七年も、<br>ぐっすり眠れる<br>一年を。</p>'
          '<div class="end__r"><img src="images/pile_osama.png" alt=""><div class="bag bag--s"><svg class="bag__h" viewBox="0 0 200 90" aria-hidden="true"><path d="M40 90 V36 Q40 10 70 10 H130 Q160 10 160 36 V90" fill="none" stroke="#E60012" stroke-width="20"/></svg>'
          '<div class="bag__b"><p class="bag__t">王様の<br><span>福袋</span></p><p class="bag__en">HAPPY BAG 2027</p></div></div></div></section>\n')
    h += f'<section class="lk" id="link"><a href="{TOKUSHU}"><small>HAPPY BAG 2027</small>新春福袋2027 全7種を見る ›</a><p>{OFF_NOTE}</p></section>\n'
    h += '</div>\n</body>\n</html>\n'
    open(os.path.join(ROOT, 'osama2.html'), 'w').write(h)

build(); print('K2 ok')
