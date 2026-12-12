# 商品ページ（王様＝赤×白×金／MOGU＝可愛い版）: python3 tools/build_c.py → osama.html / mogu.html
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from data import *
from _bag import bag_price
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# キャッチ（効果・No.1表現なし）と「お楽しみ」吹き出し
CATCH = {
  'dakiS': ['ムニュムニュ感触の', '細身で扱いやすいスリム'], 'kotsuban': ['座るときに', 'おしりの下に敷いて使う'],
  'eye': ['アイマスクと枕が', 'ひとつになった'], 'yume': ['王様シリーズの', '定番の枕'],
  'dakiM': ['パイル生地のカバー付き', 'Mサイズの抱き枕'], 'multi': ['福袋だけの', '非売品'],
  'neck': ['移動中や', 'デスクでのひと休みに'],
  'hole': ['真ん中に穴のあいた', 'パウダービーズのクッション'], 'square': ['ソファにもいすにも', '置きやすい30cm角'],
  'heat': ['首にかけて使う', 'ネックピロー'], 'bolster': ['ひざや背中に', '筒形のクッション'], 'stand': ['スマホを立てて置ける', 'ころんと丸いスタンド'],
}
FUKI = {'multi': 'どのカラーが<br>入るかは<br>お楽しみ！', 'neck': 'グレーか<br>ピンク、<br>お楽しみ！', 'hole': '10色の<br>どれかが<br>届きます', 'square': 'どのカラーが<br>入るかは<br>お楽しみ！',
        'bolster': 'どのカラーが<br>入るかは<br>お楽しみ！', 'stand': 'どの柄が<br>入るかは<br>お楽しみ！'}
SWATCH = ''.join(f'<img src="images/m-hole-{c}.jpg" alt="">' for c in ['bk','br','cpk','lgn','nv','or','rbl','re','tbl','ye'])

def head(title, theme):
    return f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<link rel="stylesheet" href="ky.css">
</head>
<body class="{theme}">
<div class="wrap">
'''
FOOT = '</div>\n</body>\n</html>\n'

def h2(en, ttl):
    return f'<div class="h2"><span class="h2__en">{en}</span><h2 class="h2__ttl">{ttl}</h2></div>'

def pc(st, items, hd=None, note=True):
    names = '・'.join(items[k]['name'].replace('王様の', '') for k in st['items'])
    nt = f'<p class="pc__note">※{st["note"]}</p>' if (note and st['note']) else ''
    hd = hd or f'{st["label"]}　<b>{st["count"]}</b>点セット'
    return (f'<div class="pc"><p class="pc__hd">{hd}</p><div class="pc__body">'
            f'<p class="pc__items">{names}</p>'
            f'<p class="pc__tot"><small>中身の通常価格の合計</small><s>{st["total"]}</s>円 相当が</p><div class="pc__dn"></div>'
            f'<p class="pc__pr"><span class="pc__off"><b>{st["off"]}<small>%</small></b>OFF</span><b>{st["price"]}</b><span>円</span></p>'
            f'<p class="pc__tax">（税込・送料無料）</p>{nt}</div></div>')

def set_sec(st, items, cap):
    n = len(st['items'])
    lis = ''
    for i, k in enumerate(st['items'], 1):
        it = items[k]
        y = '非売品' if it['yen'] is None else f'定価 {it["yen"]}円'
        lis += f'<li><span class="all__no">{i}</span><img src="images/c-{k}.png" alt=""><p class="all__nm">{it["short"]}</p><p class="all__yen">{y}</p></li>'
    lab = '' if st['key'] == 'M' else f'<span class="seth__lab">{st["label"]}</span>'
    return (f'<section class="blk blk--main" id="set-{st["key"]}"><div class="seth">{lab}'
            f'<p class="seth__cnt"><b>{st["count"]}</b>点セット</p><p class="seth__cap">{cap}</p></div>'
            f'<ul class="all all--{n if n in (2,4) else 3}">{lis}</ul>{pc(st, items, hd="この" + str(n) + "点がぜんぶ届いて")}</section>\n')

def items_sec(st, items, photos, swatch_key=None):
    out = ''
    for i, k in enumerate(st['items'], 1):
        it = items[k]
        catch = ''.join(f'<span>{c}</span>' for c in CATCH[k])
        sub = f'<small>{it["sub"]}</small>' if it['sub'] else ''
        fuki = f'<span class="itm__fuki">{FUKI[k]}</span>' if k in FUKI else ''
        yen = '<b class="ns">福袋だけの非売品</b>' if it['yen'] is None else f'<b>{it["yen"]}<i>円</i></b>'
        spec = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in it['spec'])
        spec = f'<dl class="itm__spec">{spec}</dl>' if spec else ''
        sw = f'<div class="swatch">{SWATCH}</div>' if k == swatch_key else ''
        out += (f'<section class="itm" id="{st["key"]}-{i:02d}"><div class="itm__hd"><span class="itm__no"><small>ITEM</small><b>{i:02d}</b></span>'
                f'<p class="itm__catch">{catch}</p></div><h3 class="itm__name">{it["name"]}{sub}</h3>'
                f'<div class="itm__cut"><img src="images/c-{k}.png" alt="{it["name"]}">{fuki}</div>'
                f'<p class="itm__yen"><span>定価（税込）</span>{yen}</p>'
                f'<img class="itm__photo" src="images/{photos.get(k, it["img"])}.jpg" alt="">'
                f'<p class="itm__desc">{it["desc"]}</p>{sw}{spec}</section>\n')
    nt = f'<small>※{st["note"]}</small>' if st['note'] else ''
    out += f'<div class="sum"><p>{st["label"]}　中身の通常価格の合計 <b>{st["total"]}</b>円</p>{nt}</div>\n'
    return out

def info():
    rows = ''.join(f'<div><dt>{a}</dt><dd>{b}{f"<small>{c}</small>" if c else ""}</dd></div>' for a, b, c in INFO)
    return f'<section class="blk blk--main" id="info">{h2("INFORMATION","販売のご案内")}<dl class="info">{rows}</dl></section>\n'

def caution(lst):
    return f'<section class="blk blk--bg2" id="notice">{h2("NOTICE","ご購入前に<br>ご確認ください")}<ul class="cau">{"".join(f"<li>{x}</li>" for x in lst)}</ul></section>\n'

def recap(img, cards, cap=''):
    capx = f'<p class="fv__cap rc__cap">{cap}</p>' if cap else ''
    return (f'<section class="blk" id="recap">{h2("HAPPY BAG 2027","<em>1月1日（金）0:00</em><br>販売スタート")}'
            f'<p class="rc__lim">数量限定・なくなり次第終了</p><img class="rc__img" src="images/{img}" alt="">{capx}{cards}</section>\n')

def bye(ttl='2027年も、<br>ぐっすり眠れる<br>一年を。'):
    return ('<section class="bye" id="greeting"><p class="bye__en">HAPPY NEW YEAR 2027</p>'
            f'<p class="bye__ttl">{ttl}</p>'
            '<p class="bye__txt">本年も「枕と眠りのおやすみショップ！」を<br>どうぞよろしくお願いいたします。</p>'
            '<img class="bye__logo" src="images/logo.png" alt="枕と眠りのおやすみショップ！"></section>\n')

def link():
    return (f'<section class="blk blk--bg2" id="link"><a class="lk" href="{TOKUSHU}"><span class="lk__en">HAPPY BAG 2027</span>'
            '<span class="lk__t">新春福袋2027 全7種</span><span class="lk__s">王様の福袋・MOGU 福袋・今治タオルの福袋（A・C・D）・THE PILLOW 福袋</span>'
            f'<span class="lk__go">ラインナップを見る ›</span></a><p class="foot">{OFF_NOTE}</p></section>\n')

def fv(theme, ttl, img, alt, prices, cap=''):
    cap = f'<p class="fv__cap">{cap}</p>' if cap else ''
    return (f'<section class="fv" id="fv"><p class="fv__en">HAPPY NEW YEAR 2027</p>'
            f'<h1 class="fv__ttl"><small>新春福袋</small><br>{ttl}</h1><img class="fv__line" src="images/{img}" alt="{alt}">'
            f'{cap}<div class="fv__pr">{prices}</div>'
            f'<p class="fv__date"><b>1.1</b>（金）<b>0:00</b> 販売スタート<span>数量限定</span></p></section>\n')

def build_osama():
    A, B = KING_SETS; I = KING_ITEMS
    photos = {}
    h = head('王様の福袋 2027｜商品ページ', '')
    h += fv('king', '王様の福袋', 'line_osama.png', '王様の福袋に入る抱き枕・骨盤クッション・マルチ枕・アイピロー・ネックピロー', bag_price(A) + bag_price(B), '※写真は中身の一部です（夢枕は福袋Bに入ります）')
    h += f'<section class="blk blk--bg2" id="price">{h2("2 TYPES","3点と5点、<br><em>2つの福袋</em>から選べる")}{pc(A, I)}{pc(B, I)}<p class="cap">お買い物かごの「福袋の種類」でAかBをお選びください。</p></section>\n'
    h += set_sec(A, I, '抱き枕・骨盤クッション<br>アイピロー') + items_sec(A, I, photos)
    h += set_sec(B, I, '夢枕・抱き枕・マルチ枕<br>ネックピロー・アイピロー') + items_sec(B, I, photos)
    rows = [('抱き枕','<span class="y">スリム</span>','<span class="y">M パイル</span>'),('夢枕','<span class="n">―</span>','<span class="y">●</span>'),
            ('骨盤クッション','<span class="y">●</span>','<span class="n">―</span>'),('マルチ枕','<span class="n">―</span>','<span class="y">●</span>'),
            ('ネックピロー','<span class="n">―</span>','<span class="y">●</span>'),('アイピロー','<span class="y">●</span>','<span class="y">●</span>'),
            ('点数','<b>3点</b>','<b>5点</b>'),('中身の通常<br>価格の合計','17,660円','22,710円'),
            ('福袋価格<br>（税込）','<span class="pr">6,666円<small>62%OFF</small></span>','<span class="pr">11,111円<small>51%OFF</small></span>')]
    tr = ''.join(f'<tr><th>{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in rows)
    h += f'<section class="blk blk--bg2" id="cmp">{h2("COMPARE","AとBのちがい")}<table class="cmp"><thead><tr><th></th><th>福袋A</th><th>福袋B</th></tr></thead><tbody>{tr}</tbody></table></section>\n'
    h += f'''<section class="blk" id="order">{h2("HOW TO ORDER","ご注文の方法")}<ol class="steps">
<li><span class="n">1</span><div><b>「福袋の種類」を選ぶ</b><p>福袋Aか福袋Bをお選びください。</p><div class="sel"><div>福袋の種類</div><div>福袋A 6,666円（3点セット）</div><div>福袋B 11,111円（5点セット）</div></div></div></li>
<li><span class="n">2</span><div><b>注意事項を確認する</b><p>「返品・交換・キャンセル不可」「カラー指定不可（当店おまかせ）」で「了承しました」をお選びください。</p></div></li>
<li><span class="n">3</span><div><b>かごに追加して購入</b><p>1月4日（月）以降、順次発送します。</p></div></li></ol></section>
'''
    h += info() + caution(KING_CAUTION) + recap('line_osama.png', pc(A, I) + pc(B, I), '※写真は中身の一部です（夢枕は福袋Bに入ります）') + bye() + link() + FOOT
    open(os.path.join(ROOT, 'osama.html'), 'w').write(h)

def build_mogu():
    S, I = MOGU_SET, MOGU_ITEMS
    h = head('MOGU 福袋 2027｜商品ページ', 't-mogu')
    lst = ''.join(f'<li>{I[k]["name"]}</li>' for k in S['items'])
    h += f'''<section class="mfv" id="fv">
<p class="mfv__date"><b>1.1</b>（金）<b>0:00</b> 販売スタート</p>
<h1 class="mfv__ttl"><span class="en">MOGU</span><span class="jp">福袋</span></h1>
<img class="mfv__pile" src="images/pile_mogu.png" alt="MOGU 福袋に入るホールピロー・スクエアクッション・ネックピロー・ボルスタークッション・スタンド">
<div class="mbox">
 <p class="mbox__catch"><small>MOGU人気アイテム</small>これ全部届く！</p>
 <img class="mbox__pack" src="images/c-pack.png" alt="MOGU 福袋の袋">
 <div class="mbox__card">
  <ul class="mbox__list">{lst}</ul>
  <p class="mbox__tot">中身の通常価格の合計 <b>{S["total"]}</b>円相当が</p>
  <span class="mbox__off"><b>{S["off"]}<small>%</small></b>OFF</span>
  <p class="mbox__pr"><b>{S["price"]}</b><span class="u"><i>送料無料</i>円<small>税込</small></span></p>
 </div>
</div>
</section>
<section class="mph" id="photo"><img src="images/m-hole.jpg" alt=""><img src="images/m-square.jpg" alt=""><img src="images/m-neck.jpg" alt=""><img src="images/m-stand.jpg" alt=""><img src="images/m-bolster.jpg" alt=""></section>
'''
    h += items_sec(S, I, {}, swatch_key='hole')
    h += info() + caution(MOGU_CAUTION) + recap('pile_mogu.png', pc(S, I, hd='MOGU 福袋　<b>5</b>点セット')) + bye('2027年も、<br>むにゅっと<br>ごきげんな一年を。') + link() + FOOT
    open(os.path.join(ROOT, 'mogu.html'), 'w').write(h)

build_osama(); build_mogu()
print('C ok')
